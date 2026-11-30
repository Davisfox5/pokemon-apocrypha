#!/usr/bin/env python3
"""Route 31's gate: the player on top of the stairs, and the row of trees under the gate.

- The two stair cells drew their stairs on the layer above the player (layer type normal). They take the
  covered type, as Violet's gate stairs have, so the player stands on them.
- The gate rule's row directly under the gate (crown top 96 px below the gate art's origin) was missing:
  trees at x = 0, 32, 64, 96 on y = 240, the width of the forest below. Rows stay on the forest's 32 px
  spacing, with no doubled row.

Only the top layer changes (ground tiles stay), drawn in painter's order: gate ledge, new trees, the forest
row in front. Tree parts are the map's own tree cells. Existing tiles are used wherever they draw the same
pixels; the few new ones (tree tips over the ledge's ends and foot) go in the secondary sheet.

Usage: route31_under_row.py ENGINE   (run once; then gate_far_side/build.py for the column past the edge)
"""
import struct, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import build as B

E = next(e for e in B.EDGES if e['map'] == 'JohtoRoute31')
TOP, MID, BOT = (0x2e8, 0x2e9), (0x23d, 0x23e), (0x244, 0x245)   # a tree's thirds, left and right cell
STAIRS = (0x2a8, 0x2c2)

def upper(ts, mid):
    out = np.zeros((16, 16, 4), np.uint8)
    for q in range(4):
        rgb, op = ts.quad(ts.entries(mid)[4 + q])
        sl = np.s_[(q // 2) * 8:(q // 2) * 8 + 8, (q % 2) * 8:(q % 2) * 8 + 8]
        out[sl][..., :3][op] = rgb[op]
        out[sl][..., 3][op] = 255
    return out

def over(a, b):
    out = a.copy()
    m = b[..., 3] > 0
    out[m] = b[m]
    return out

def main(engine):
    engine = Path(engine)
    ts = B.Set(engine, E['primary'], E['secondary'])
    mj, lay, words, border = B.load(engine, E)
    sec = ts.dirs[1]
    sheet = Image.open(sec / 'tiles.png')
    pix = np.array(sheet)
    used = {int(v) & 1023 for part in (0, 1) for ent in ts.blocks[part] for v in ent}
    free = [i for i in range(pix.shape[0] // 8 * 16) if i + 512 not in used and not pix[(i // 16) * 8:(i // 16) * 8 + 8, (i % 16) * 8:(i % 16) * 8 + 8].any()]
    free += list(range(pix.shape[0] // 8 * 16, 512))
    entries = {}
    for part in (0, 1):
        for ent8 in ts.blocks[part]:
            for v in ent8:
                for f in (0, 0x400, 0x800, 0xC00):
                    entries.setdefault(int(v) ^ f, None)
    quads = [(e, ts.quad(e)) for e in entries]
    new_tiles = {}

    def tile_for(t):
        """An entry drawing this 8x8 RGBA: an existing one, or a new tile in a bank holding its colours."""
        op = t[..., 3] > 0
        if not op.any():
            return 0
        for e, (rgb, o) in quads:
            if (o == op).all() and (rgb[op] == t[..., :3][op]).all():
                return e
        key = t.tobytes()
        if key in new_tiles:
            return new_tiles[key]
        need = {tuple(int(v) for v in c) for c in t[..., :3][op]}
        for bank in (3, 12, 6, 0, 1, 2, 4, 5, 7, 8, 9, 10, 11):
            colours = ts.pals[bank >= 6][bank]
            if need <= set(colours[1:]):
                slot = free.pop(0)
                idx = np.zeros((8, 8), np.uint8)
                for c in need:
                    idx[(t[..., :3] == c).all(2) & op] = colours.index(c, 1)
                new_tiles[key] = (bank << 12) | (512 + slot)
                new_tiles.setdefault('_px', {})[slot] = idx
                return new_tiles[key]
        return None

    def cell(x, y, target, behind=None):
        """Set the cell's top layer to target. behind: the cell's present top layer, which may move to the bottom
        layer where it is opaque (ledge under a tree of another bank)."""
        m = int(words[y, x]) & 1023
        ent = [int(v) for v in ts.entries(m)]
        lower, up = ent[:4], [0] * 4
        for q in range(4):
            sl = np.s_[(q // 2) * 8:(q // 2) * 8 + 8, (q % 2) * 8:(q % 2) * 8 + 8]
            e = tile_for(target[sl])
            if e is None and behind is not None:
                rgb, op = ts.quad(ent[4 + q])
                tree = behind[sl]
                if op.all():
                    lower[q] = ent[4 + q]
                    e = tile_for(tree)
            if e is None:
                raise SystemExit(f'({x},{y}) quadrant {q}: no bank holds its colours')
            up[q] = e
        ent8 = np.array(lower + up, '<u2')
        hit = next((512 + i for i, b in enumerate(ts.blocks[1]) if (b == ent8).all()), None)
        if hit is None:
            ts.blocks[1] = np.vstack([ts.blocks[1], ent8[None]])
            ts.attrs[1] = np.append(ts.attrs[1], np.uint16(0x1000))
            hit = 512 + len(ts.blocks[1]) - 1
        return hit

    top = [upper(ts, m) for m in TOP]; mid = [upper(ts, m) for m in MID]; bot = [upper(ts, m) for m in BOT]
    solid = lambda x, y, m: (m & 1023) | 0x0400 | 0x3000
    # the row under the gate: trees at x = 0, 32, 64, 96 on y = 240 (rows 15-17), behind the forest row on y = 272
    for x in range(8):
        k = x & 1
        cur = upper(ts, int(words[15, x]) & 1023)
        words[15, x] = solid(x, 15, cell(x, 15, over(cur, top[k]), behind=top[k]))
        words[16, x] = solid(x, 16, MID[k])
        words[17, x] = solid(x, 17, (0x242, 0x243)[k])
    # the stairs under the player
    for m in STAIRS:
        ts.attrs[1][m - 512] = (int(ts.attrs[1][m - 512]) & 0x0FFF) | 0x1000
    px = new_tiles.pop('_px', {})
    if px:
        rows = max(pix.shape[0] // 8, (max(px) // 16) + 1)
        grown = np.zeros((rows * 8, 128), np.uint8); grown[:pix.shape[0]] = pix
        for slot, idx in px.items():
            grown[(slot // 16) * 8:(slot // 16) * 8 + 8, (slot % 16) * 8:(slot % 16) * 8 + 8] = idx
        im = Image.fromarray(grown, 'P'); im.putpalette(sheet.getpalette()); im.save(sec / 'tiles.png')
    (sec / 'metatiles.bin').write_bytes(ts.blocks[1].astype('<u2').tobytes())
    (sec / 'metatile_attributes.bin').write_bytes(ts.attrs[1].astype('<u2').tobytes())
    (engine / lay['blockdata_filepath']).write_bytes(words.astype('<u2').tobytes())
    print({'new_tiles': len(px), 'metatiles': len(ts.blocks[1])})

if __name__ == '__main__':
    main(sys.argv[1])
