#!/usr/bin/env python3
"""The column past a gatehouse that stands on a map's edge.

A side gate stands against the edge of its map, and the player on its stair cell sees one column past that
edge. The engine fills that column with the map's 2x2 border block, which is forest: half trees jammed
against the gate, on their own rows, and (on the routes, where the gate art G02 is cut flat at its far
end) no far wing or far stairs. This gives each such edge a one-column picture of its own instead:

  - lawn, on the map's own lawn cells;
  - the gate's far end drawn whole (the art's stair column mirrored about the building's middle), where
    the art is cut at the edge;
  - only the trees whose rows the map's own forest carries to that edge, whole, in painter's order
    (trees behind, gate, trees in front). No tree beside the gate.

Nothing inside the map changes. The column lives in a strip map (8 x map height, solid) joined to the
map as a connection, so the engine draws it where the border block was. Rows the player cannot see from
the stair cells keep the border block's cells. Cells are existing metatiles where one draws the same
pixels; the rest are new metatiles (appended to the secondary set) made only of tiles already in the
tileset, flipped or layered over the lawn. No tile is added or changed.

Usage: build.py ENGINE [--check] [--out DIR]
"""
from __future__ import annotations
import argparse, json, struct, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
G02 = ROOT / 'gba/art/route31-catalog/source/shared-art/G02.png'
TREE = HERE / 'tree.png'                              # the Johto tree cut-out, 32x48
ROWS_SEEN = 6                                         # rows above and below the gate's cells that a stair cell can show
STRIP_W = 8

# map, its tileset folders, the side of the gate's far end, the gate's top-left cell, whether the art is cut there
EDGES = [
    dict(map='JohtoRoute36', primary='johto_route36', secondary='johto_route36', side='east', gate=(75, 15), cut=True),
    dict(map='JohtoRoute31', primary='cherrygrove_route31', secondary='route31_hgss', side='west', gate=(0, 9), cut=True, like=7),
    dict(map='VioletCity', primary='violet_city', secondary='violet_city', side='west', gate=(0, 25), cut=False),
    dict(map='VioletCity', primary='violet_city', secondary='violet_city', side='east', gate=(73, 53), cut=False),
]

def pal(path):
    return [tuple(map(int, l.split())) for l in path.read_text().splitlines()[3:19]]

class Set:
    """Both tilesets of a map: tiles, banks, metatiles, attributes."""
    def __init__(self, engine, primary, secondary):
        self.dirs = [engine / 'data/tilesets/primary' / primary, engine / 'data/tilesets/secondary' / secondary]
        self.tiles, self.blocks, self.attrs = [], [], []
        self.pals = []
        for d in self.dirs:
            im = Image.open(d / 'tiles.png')
            a = np.array(im, np.uint8) % 16
            self.tiles.append(a.reshape(im.height // 8, 8, im.width // 8, 8).swapaxes(1, 2).reshape(-1, 8, 8))
            self.blocks.append(np.frombuffer((d / 'metatiles.bin').read_bytes(), '<u2').reshape(-1, 8).copy())
            self.attrs.append(np.frombuffer((d / 'metatile_attributes.bin').read_bytes(), '<u2').copy())
            self.pals.append([pal(d / f'palettes/{n:02}.pal') for n in range(16)])
        self.backdrop = self.pals[0][0][0]
        self._q = {}

    def tile(self, tid):
        part = tid >= 512
        t = self.tiles[part]
        return t[tid - 512 * part] if tid - 512 * part < len(t) else None

    def quad(self, e):
        """An entry's 8x8 as (rgb, opaque)."""
        e = int(e)
        if e not in self._q:
            t = self.tile(e & 1023)
            if t is None:
                t = np.zeros((8, 8), np.uint8)
            if e & 0x400:
                t = t[:, ::-1]
            if e & 0x800:
                t = t[::-1]
            bank = e >> 12
            colours = np.array(self.pals[bank >= 6][bank], np.uint8)
            self._q[e] = (colours[t], t > 0)
        return self._q[e]

    def entries(self, mid):
        part = mid >= 512
        return self.blocks[part][mid - 512 * part]

    def count(self):
        return 512 + len(self.blocks[1])

    def render(self, ents):
        out = np.empty((16, 16, 3), np.uint8)
        out[:] = self.backdrop
        for layer in range(2):
            for q in range(4):
                rgb, op = self.quad(ents[layer * 4 + q])
                sl = np.s_[(q // 2) * 8:(q // 2) * 8 + 8, (q % 2) * 8:(q % 2) * 8 + 8]
                out[sl][op] = rgb[op]
        return out

    def render_mid(self, mid):
        return self.render(self.entries(mid))

def load(engine, e):
    layouts = json.loads((engine / 'data/layouts/layouts.json').read_text())['layouts']
    mj = json.loads((engine / 'data/maps' / e['map'] / 'map.json').read_text())
    lay = next(l for l in layouts if l.get('id') == mj['layout'])
    w, h = lay['width'], lay['height']
    words = np.frombuffer((engine / lay['blockdata_filepath']).read_bytes(), '<u2').reshape(h, w).copy()
    border = np.frombuffer((engine / lay['border_filepath']).read_bytes(), '<u2').copy()
    return mj, lay, words, border

def picture(ts, words):
    h, w = words.shape
    cache = {}
    out = np.empty((h * 16, w * 16, 3), np.uint8)
    for y in range(h):
        for x in range(w):
            m = int(words[y, x]) & 1023
            if m not in cache:
                cache[m] = ts.render_mid(m)
            out[y * 16:y * 16 + 16, x * 16:x * 16 + 16] = cache[m]
    return out

def lawn_cells(ts, words, img):
    """The map's plain lawn metatile for each (row, column) parity: the most used cell there with nothing on its
    top layer and the lawn's own colour over nearly all of it."""
    ids, counts = np.unique(words & 1023, return_counts=True)
    def bare(m):
        return not any(ts.quad(x)[1].any() for x in ts.entries(m)[4:])
    def main(m):                                     # (its commonest colour, how many of its 256 pixels)
        c, n = np.unique(ts.render_mid(m).reshape(-1, 3), axis=0, return_counts=True)
        return tuple(int(v) for v in c[n.argmax()]), int(n.max())
    order = [int(m) for m, _ in sorted(zip(ids, counts), key=lambda t: -t[1])]
    green = next(main(m)[0] for m in order if bare(m) and main(m)[1] >= 200 and main(m)[0][1] > max(main(m)[0][0], main(m)[0][2]))
    out = {}
    for py in (0, 1):
        for px in (0, 1):
            i2, c2 = np.unique(words[py::2, px::2] & 1023, return_counts=True)
            out[(py, px)] = next(int(m) for m, _ in sorted(zip(i2, c2), key=lambda t: -t[1])
                                 if bare(int(m)) and main(int(m))[0] == green and main(int(m))[1] >= 110)
    return out

def find_trees(img, tree, x_lo, x_hi):
    """Trees whose crown's top 16 rows show in the picture, at 16 px steps across [x_lo, x_hi)."""
    op, tr = tree[..., 3] > 0, tree[..., :3].astype(int)
    A = img.astype(int)
    hits = []
    for y in range(-32, A.shape[0] - 16):
        for x in range(x_lo, x_hi, 16):
            ys = slice(max(0, y), min(A.shape[0], y + 16))
            xs = slice(max(0, x), min(A.shape[1], x + 32))
            if ys.stop - ys.start < 8 or xs.stop - xs.start < 16:
                continue
            oo = op[ys.start - y:ys.stop - y, xs.start - x:xs.stop - x]
            if oo.sum() < 60:
                continue
            if (A[ys, xs] == tr[ys.start - y:ys.stop - y, xs.start - x:xs.stop - x]).all(2)[oo].mean() > 0.97:
                hits.append((x, y))
    return hits

def column(e, ts, words, border, tree, art):
    """The column's picture for the rows a stair cell can show, and those rows."""
    h, w = words.shape
    img = picture(ts, words)
    lawn = lawn_cells(ts, words, img)
    gx, gy = e['gate']
    r0, r1 = max(0, gy - ROWS_SEEN), min(h, gy + 7 + ROWS_SEEN)
    east = e['side'] == 'east'
    cx = w if east else -1                           # the column, in map cells
    X0 = cx * 16
    # ground: the map's lawn cells
    col = np.zeros((h * 16, 16, 3), np.uint8)
    for y in range(h):
        col[y * 16:y * 16 + 16] = ts.render_mid(lawn[(y & 1, cx & 1)])
    # trees: those the map carries to this edge
    near = find_trees(img, tree, w * 16 - 112, w * 16) if east else find_trees(img, tree, -16, 96)
    have = set(near)
    trees = []
    for x, y in near:
        if east and x == w * 16 - 16:
            trees.append((x, y))                     # crosses the edge: its other half
        if east and x == w * 16 - 32:
            trees.append((w * 16, y))                # the next of its row
        if not east and x == -16:
            trees.append((x, y))
        if not east and x == 0:
            trees.append((-32, y))
    items = [(y + 48, 'tree', x, y) for x, y in sorted(set(trees))]
    if e.get('like') is not None:
        # this map's forest has its own floor and tree shadows, so its trees are not the bare cut-out: outside
        # the gate's rows the column is the map's own column `like`, which is on the same tree columns and
        # clear of the gate; the gate's first row keeps that column's trunks under the art
        src = img[:, e['like'] * 16:e['like'] * 16 + 16]
        col[:(gy + 1) * 16] = src[:(gy + 1) * 16]
        col[(gy + 7) * 16:] = src[(gy + 7) * 16:]
        items = []
        # the row of trees under the gate runs on past the far stairs: its tips, from the same column
        tip = ts.entries(int(words[gy + 6, e['like']]) & 1023)[4:]
        for q in range(4):
            rgb, op = ts.quad(tip[q])
            sl = np.s_[(gy + 6) * 16 + (q // 2) * 8:(gy + 6) * 16 + (q // 2) * 8 + 8, (q % 2) * 8:(q % 2) * 8 + 8]
            e.setdefault('_tip', []).append((sl, rgb, op))
    if e['cut']:
        items.append((gy * 16 + 104, 'gate', X0, gy * 16))
    for _, kind, x, y in sorted(items):
        src = tree if kind == 'tree' else art
        sx = X0 - x if kind == 'tree' else 0
        part = src[:, sx:sx + 16]
        ys = slice(max(0, y), min(h * 16, y + part.shape[0]))
        p = part[ys.start - y:ys.stop - y]
        m = p[..., 3] > 0
        col[ys][m] = p[..., :3][m]
    for sl, rgb, op in e.pop('_tip', []):
        col[sl][op] = rgb[op]
    return col, (r0, r1), lawn, sorted(set(trees))

def solve_cell(ts, target, lawn_mid, cache):
    """A metatile drawing these 16x16 pixels: an existing one, or entries from existing tiles."""
    key = target.tobytes()
    if key in cache['render']:
        return cache['render'][key], None
    ents = []
    lawn_e = ts.entries(lawn_mid)
    lower, upper = [0] * 4, [0] * 4
    for q in range(4):
        sl = np.s_[(q // 2) * 8:(q // 2) * 8 + 8, (q % 2) * 8:(q % 2) * 8 + 8]
        tq = target[sl]
        lrgb, lop = ts.quad(lawn_e[q])
        found = None
        for ent, (rgb, op) in cache['quads']:
            if op.all() and (rgb == tq).all():
                found = (ent, 0)
                break
        if found is None and lop.all():
            for ent, (rgb, op) in cache['quads']:
                if not op.any():
                    continue
                if (rgb[op] == tq[op]).all() and (lrgb[~op] == tq[~op]).all():
                    found = (int(lawn_e[q]), ent)
                    break
        if found is None:
            return None, q
        lower[q], upper[q] = found
    return None, lower + upper

def build(engine, check=False, out=None):
    tree = np.array(Image.open(TREE).convert('RGBA'))
    g02 = np.array(Image.open(G02).convert('RGBA'))
    report, plans = [], []
    sets = {}
    for e in EDGES:
        key = (e['primary'], e['secondary'])
        ts = sets.setdefault(key, Set(engine, e['primary'], e['secondary']))
        mj, lay, words, border = load(engine, e)
        h, w = words.shape
        east = e['side'] == 'east'
        # the art's stair column, mirrored about the building's middle (art x = 95 - x): the far end
        art = g02[:, 96:112] if east else g02[:, 96:112][:, ::-1]
        col, (r0, r1), lawn, trees = column(e, ts, words, border, tree, art)
        cache = dict(render={}, quads=[])
        for mid in range(ts.count()):
            if mid >= 512 or mid < len(ts.blocks[0]):
                cache['render'].setdefault(ts.render_mid(mid).tobytes(), mid)
        seen = set()
        for part in (0, 1):
            for ent8 in ts.blocks[part]:
                for ent in ent8:
                    ent = int(ent)
                    for f in (0, 0x400, 0x800, 0xC00):
                        e2 = ent ^ f
                        if e2 not in seen:
                            seen.add(e2)
                            cache['quads'].append((e2, ts.quad(e2)))
        cx = w if east else -1
        cells, new = {}, []
        for y in range(r0, r1):
            target = col[y * 16:y * 16 + 16]
            mid, ents = solve_cell(ts, target, lawn[(y & 1, cx & 1)], cache)
            if mid is None:
                if not isinstance(ents, list):
                    raise SystemExit(f'{e["map"]} {e["side"]}: row {y} quadrant {ents} has no tile in the tileset')
                ent8 = np.array(ents, '<u2')
                hit = next((512 + i for i, b in enumerate(ts.blocks[1]) if (b == ent8).all()), None)
                if hit is None:
                    ts.blocks[1] = np.vstack([ts.blocks[1], ent8[None]])
                    ts.attrs[1] = np.append(ts.attrs[1], np.uint16(0))
                    hit = 512 + len(ts.blocks[1]) - 1
                    new.append(hit)
                assert (ts.render_mid(hit) == target).all()
                cache['render'][target.tobytes()] = hit
                mid = hit
            cells[y] = mid
        # the strip: the border block's cells, the column's cells on the rows seen; all solid
        strip = np.empty((h, STRIP_W), np.uint16)
        for y in range(h):
            for sx in range(STRIP_W):
                mx = (w + sx) if east else (sx - STRIP_W)
                strip[y, sx] = int(border[(mx & 1) + (y & 1) * 2]) & 1023
        vis = 0 if east else STRIP_W - 1
        for y, mid in cells.items():
            strip[y, vis] = mid
        strip = (strip & 1023) | 0x0400
        name = e['map'] + ('EastEdge' if east else 'WestEdge')
        plans.append(dict(e=e, ts=ts, name=name, strip=strip, lay=lay, mj=mj, new=new))
        report.append(dict(map=e['map'], side=e['side'], strip=name, rows=[r0, r1 - 1], trees=trees,
                           new_metatiles=new, cells={y: m for y, m in cells.items()}))
        if out:
            out = Path(out); out.mkdir(parents=True, exist_ok=True)
            img = picture(ts, words)
            before = np.empty((h * 16, 16, 3), np.uint8)
            for y in range(h):
                before[y * 16:y * 16 + 16] = ts.render_mid(int(border[(cx & 1) + (y & 1) * 2]) & 1023)
            after = before.copy()
            for y, mid in cells.items():
                after[y * 16:y * 16 + 16] = ts.render_mid(mid)
            gx, gy = e['gate']
            # the screen with the player on the stair cell nearest the edge: 15 x 10 cells
            px = gx if east else gx + 6
            x0 = px - 7
            for tag, c in (('before', before), ('after', after)):
                full = np.concatenate([img, c], 1) if east else np.concatenate([c, img], 1)
                off = 0 if east else 1
                y0 = max(0, gy - 2)
                view = full[y0 * 16:(y0 + 10) * 16, (x0 + off) * 16:(x0 + off + 15) * 16]
                Image.fromarray(view).save(out / f'{name}-{tag}.png')
    if check:
        return report
    layouts_path = engine / 'data/layouts/layouts.json'
    layouts = json.loads(layouts_path.read_text())
    groups_path = engine / 'data/maps/map_groups.json'
    groups = json.loads(groups_path.read_text())
    es_path = engine / 'data/event_scripts.s'
    es = es_path.read_text()
    def snake(n):
        import re
        return re.sub(r'(?<!^)(?=[A-Z])', '_', n).upper().replace('ROUTE_', 'ROUTE').replace('ROUTE3', 'ROUTE3')
    ids = {'JohtoRoute36EastEdge': 'JOHTO_ROUTE36_EAST_EDGE', 'JohtoRoute31WestEdge': 'JOHTO_ROUTE31_WEST_EDGE',
           'VioletCityWestEdge': 'VIOLET_CITY_WEST_EDGE', 'VioletCityEastEdge': 'VIOLET_CITY_EAST_EDGE'}
    for key, ts in sets.items():
        d = ts.dirs[1]
        (d / 'metatiles.bin').write_bytes(ts.blocks[1].astype('<u2').tobytes())
        (d / 'metatile_attributes.bin').write_bytes(ts.attrs[1].astype('<u2').tobytes())
    for p in plans:
        e, name, lay, mj = p['e'], p['name'], p['lay'], p['mj']
        cid = ids[name]
        folder = engine / 'data/layouts' / name
        folder.mkdir(exist_ok=True)
        (folder / 'map.bin').write_bytes(p['strip'].astype('<u2').tobytes())
        (folder / 'border.bin').write_bytes((engine / lay['border_filepath']).read_bytes())
        entry = {'id': 'LAYOUT_' + cid, 'name': name + '_Layout', 'width': STRIP_W, 'height': lay['height'],
                 'primary_tileset': lay['primary_tileset'], 'secondary_tileset': lay['secondary_tileset'],
                 'border_filepath': f'data/layouts/{name}/border.bin', 'blockdata_filepath': f'data/layouts/{name}/map.bin',
                 'layout_version': 'emerald', 'build_target': 'emerald'}
        layouts['layouts'] = [l for l in layouts['layouts'] if l.get('id') != entry['id']] + [entry]
        md = engine / 'data/maps' / name
        md.mkdir(exist_ok=True)
        strip_json = {k: mj[k] for k in ('music', 'region', 'region_map_section', 'requires_flash', 'weather', 'map_type',
                                         'allow_cycling', 'allow_escaping', 'allow_running', 'show_map_name', 'battle_scene') if k in mj}
        strip_json = {'id': 'MAP_' + cid, 'name': name, 'layout': 'LAYOUT_' + cid, **strip_json, 'show_map_name': False,
                      'build_target': 'emerald', 'connections': None, 'object_events': [], 'warp_events': [], 'coord_events': [], 'bg_events': []}
        (md / 'map.json').write_text(json.dumps(strip_json, indent=2) + '\n')
        (md / 'scripts.inc').write_text(f'{name}_MapScripts::\n    .byte 0\n')
        grp = next(g for g in groups['group_order'] if e['map'] in groups[g])
        if name not in groups[grp]:
            groups[grp].append(name)
        inc = f'.include "data/maps/{name}/scripts.inc"'
        if inc not in es:
            anchor = f'.include "data/maps/{e["map"]}/scripts.inc"\n'
            assert es.count(anchor) == 1, anchor
            es = es.replace(anchor, anchor + inc + '\n')
        pj = engine / 'data/maps' / e['map'] / 'map.json'
        parent = json.loads(pj.read_text())
        conns = [c for c in (parent.get('connections') or []) if c['map'] != 'MAP_' + cid]
        conns.append({'map': 'MAP_' + cid, 'offset': 0, 'direction': 'right' if e['side'] == 'east' else 'left'})
        parent['connections'] = conns
        pj.write_text(json.dumps(parent, indent=2) + '\n')
    layouts_path.write_text(json.dumps(layouts, indent=2) + '\n')
    groups_path.write_text(json.dumps(groups, indent=2) + '\n')
    es_path.write_text(es)
    return report

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('engine'); ap.add_argument('--check', action='store_true'); ap.add_argument('--out')
    a = ap.parse_args()
    print(json.dumps(build(Path(a.engine), a.check, a.out), indent=1, default=int))
