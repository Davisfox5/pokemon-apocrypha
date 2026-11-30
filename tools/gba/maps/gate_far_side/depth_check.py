#!/usr/bin/env python3
"""In-game depth and bypass check for every side gate's exterior (headless mGBA, one run).

    python3 tools/gba/maps/gate_far_side/depth_check.py ENGINE OUT

Depth. For each gate the player is captured standing on every stair cell, walking in (facing the gate),
walked out of the gate (facing away), and turned up and down where the game lets them. The player's
sprite is cut from a capture on open ground on the same map with the same facing (pixels that differ
from the map's own decode), and every pixel of it must show on the stair capture: any pixel of the
sprite hidden by the map's top layer is a depth fault. results.json lists hidden pixels per capture.

Bypass. From the cell outside the stairs the player walks up, and on every row tries to walk toward the
gate and the map's edge, then the same going down. The trail of cells reached is recorded; the check fails
if the player reaches a cell inside the gate's own block other than its stair cells, or the map's edge
behind the gate. The collision data's own flood fill from the stairs is checked the same way.
"""
from __future__ import annotations
import json, os, shlex, shutil, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path[:0] = [str(HERE)]
import build as B                                    # noqa: E402

RIGHT, LEFT, UP, DOWN = 16, 32, 64, 128
# proof: index in sMapProofMaps; num: map number in its group; out: the way out of the gate; cols: the gate's columns
GATES = [
    dict(name='route31', edge=1, proof=29, num=29, stairs=[(6, 13), (6, 14)], out=RIGHT, cols=(0, 6), ref=(9, 12), gate_num=33),
    dict(name='route36', edge=0, proof=45, num=44, stairs=[(75, 20)], out=LEFT, cols=(75, 81), ref=(72, 18), gate_num=45),
    dict(name='violet-west', edge=2, proof=43, num=43, stairs=[(6, 29), (6, 30)], out=RIGHT, cols=(0, 6), ref=(9, 28), gate_num=45),
    dict(name='violet-east', edge=3, proof=43, num=43, stairs=[(73, 57), (73, 58)], out=LEFT, cols=(73, 79), ref=(70, 55), gate_num=33),
]

HEAD = r'''
#define main unused_map_qualification_main
#include "RUNTIME_C"
#undef main
#define RIGHT 16
#define LEFT 32
#define UP 64
#define DOWN 128
static const char *out;
static void pos(unsigned*m,unsigned*x,unsigned*y){call("MapProof_ReadState",0);unsigned a=sym("gMapProofState");*m=c->busRead32(c,a+8);*x=c->busRead32(c,a+12);*y=c->busRead32(c,a+16);}
static void shot(const char*t,const char*facing){unsigned m,x,y;screenshot(out,t);pos(&m,&x,&y);printf("{\"shot\":\"%s\",\"map\":%u,\"x\":%u,\"y\":%u,\"facing\":\"%s\"}\n",t,m,x,y,facing);fflush(stdout);}
static void go(unsigned map,unsigned x,unsigned y){call("MapProof_Enter",map|(x<<8)|(y<<16));frames(360,0);}
static int step(unsigned key){unsigned m0,x0,y0,m1,x1,y1;pos(&m0,&x0,&y0);int moved=0;for(int t=0;t<32&&!moved;t++){frames(2,key);pos(&m1,&x1,&y1);moved=(m1!=m0||x1!=x0||y1!=y0);}frames(moved?40:8,0);frames(16,0);return moved;}
static void trail(const char*gate,const char*tag){unsigned m,x,y;pos(&m,&x,&y);printf("{\"trail\":\"%s\",\"at\":\"%s\",\"map\":%u,\"x\":%u,\"y\":%u}\n",gate,tag,m,x,y);fflush(stdout);}
int main(int argc,char**argv){
 if(argc!=4)return 2;
 out=argv[3];FILE*f=fopen(argv[2],"r");if(!f)return 3;while(ns<128&&fscanf(f,"%79s %x",names[ns],&addrs[ns])==2)ns++;fclose(f);
 struct mLogger log={.log=quiet};mLogSetDefaultLogger(&log);c=mCoreFind(argv[1]);if(!c||!c->init(c))return 4;mCoreConfigInit(&c->config,"gate-depth");c->setVideoBuffer(c,pixels,240);if(!mCoreLoadFile(c,argv[1]))return 5;
 c->rtc.override=RTC_FIXED;c->rtc.value=1789315200000LL;
 c->reset(c);frames(600,0);
 call("MapProof_Boot",0);frames(240,0);
 char t[96];unsigned m,x,y;
'''

def body():
    s = ''
    name = {RIGHT: 'RIGHT', LEFT: 'LEFT', UP: 'UP', DOWN: 'DOWN'}
    for g in GATES:
        n, P = g['name'], g['proof']
        out, inn = g['out'], (LEFT if g['out'] == RIGHT else RIGHT)
        dx = 1 if out == RIGHT else -1
        rx, ry = g['ref']
        # the sprite on open ground, each facing (a step in that direction ends facing it)
        for key, (ox, oy) in ((RIGHT, (-1, 0)), (LEFT, (1, 0)), (UP, (0, 1)), (DOWN, (0, -1))):
            s += f' go({P},{rx + ox},{ry + oy});step({name[key]});shot("{n}-ref-{name[key]}","{name[key]}");\n'
        for i, (sx, sy) in enumerate(g['stairs']):
            # walking in
            s += f' go({P},{sx + dx},{sy});step({name[inn]});shot("{n}-stair{i}-in","{name[inn]}");\n'
            # turned up and down on the stair (a blocked step turns the player)
            s += f' step(UP);pos(&m,&x,&y);if(x=={sx}&&y=={sy})shot("{n}-stair{i}-up","UP");\n'
            s += f' go({P},{sx + dx},{sy});step({name[inn]});step(DOWN);pos(&m,&x,&y);if(x=={sx}&&y=={sy})shot("{n}-stair{i}-down","DOWN");\n'
        # walked out of the gate: in through the first stair, back out
        sx, sy = g['stairs'][0]
        s += (f' go({P},{sx + dx},{sy});step({name[inn]});step({name[inn]});frames(240,0);pos(&m,&x,&y);'
              f'if(m!={g["gate_num"]}){{fprintf(stderr,"{n}: not inside the gate (map %u)\\n",m);return 41;}}\n'
              f' step({name[out]});frames(240,0);shot("{n}-walked-out","{name[out]}");\n'
              f' step({name[out]});shot("{n}-one-step-out","{name[out]}");\n')
        if len(g['stairs']) > 1:
            s += (f' go({P},{sx + dx},{sy});step({name[inn]});step({name[inn]});frames(240,0);step({name[out]});frames(240,0);'
                  f'step(DOWN);shot("{n}-walked-out-lower","DOWN");\n')
        # bypass: up (then down) from the cell outside the stairs, toward the gate on every row
        for vert, tag in ((UP, 'up'), (DOWN, 'down')):
            s += f' go({P},{sx + dx},{sy});trail("{n}","start-{tag}");\n'
            s += (f' for(int r=0;r<10;r++){{if(!step({name[vert]}))break;trail("{n}","{tag}");\n'
                  f'  for(int k=0;k<9;k++){{if(!step({name[inn]}))break;trail("{n}","{tag}-toward");}}\n'
                  f'  for(int k=0;k<9;k++){{pos(&m,&x,&y);if(x=={sx + dx})break;if(!step({name[out]}))break;}}}}\n')
            s += f' sprintf(t,"{n}-bypass-{tag}-end");shot(t,"");\n'
    return s + ' c->deinit(c);return 0;\n}\n'

def analyse(engine, out, obs):
    res, pics = [], {}
    for g in GATES:
        e = B.EDGES[g['edge']]
        ts = B.Set(engine, e['primary'], e['secondary'])
        mj, lay, words, border = B.load(engine, e)
        img = B.picture(ts, words).astype(np.int16)
        pad = 16 * 16
        canvas = np.full((img.shape[0] + 2 * pad, img.shape[1] + 2 * pad, 3), -1, np.int16)
        canvas[pad:pad + img.shape[0], pad:pad + img.shape[1]] = img >> 3
        box = np.s_[40:96, 96:144]
        sprites = {}
        mine = [o for o in obs if 'shot' in o and o['shot'].startswith(g['name'] + '-') and o['map'] == g['num']]
        def frame_and_bg(o):
            fr = np.array(Image.open(out / f"{o['shot']}.png").convert('RGB')).astype(np.int16) >> 3
            x0, y0 = pad + o['x'] * 16 - 112, pad + o['y'] * 16 - 72
            return fr, canvas[y0:y0 + 160, x0:x0 + 240]
        for o in mine:
            if '-ref-' in o['shot']:
                fr, bg = frame_and_bg(o)
                mask = np.zeros((160, 240), bool)
                mask[box] = (fr[box] != bg[box]).any(-1)
                rows = np.flatnonzero(mask.any(1))
                mask[rows.max() - 4:] = False        # the shadow at the feet blends with the ground under it
                sprites[o['facing']] = (fr, mask)
        for o in mine:
            if '-ref-' in o['shot'] or not o['facing']:
                continue
            fr, bg = frame_and_bg(o)
            ref, mask = sprites[o['facing']]
            hidden = mask & (fr != ref).any(-1)
            res.append(dict(shot=o['shot'], x=o['x'], y=o['y'], facing=o['facing'], sprite_pixels=int(mask.sum()), hidden_pixels=int(hidden.sum())))
            if hidden.any():
                big = Image.open(out / f"{o['shot']}.png").convert('RGB')
                a = np.array(big); a[hidden] = (255, 0, 255)
                Image.fromarray(a).save(out / f"{o['shot']}-hidden.png")
    return res

def bypass(engine, obs):
    """The in-game trail, and every cell the collision data lets the player reach from the stairs. A fault is any
    reachable cell inside the gate's own block (its columns and seven rows) other than the stair cells, or any
    reachable cell on the map's edge column behind the gate."""
    from collections import deque
    out = []
    for g in GATES:
        e = B.EDGES[g['edge']]
        mj, lay, words, border = B.load(engine, e)
        h, w = words.shape
        gy = e['gate'][1]
        lo, hi = g['cols']
        seen = {g['stairs'][0]}
        dq = deque(seen)
        while dq:
            x, y = dq.popleft()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                c = (x + dx, y + dy)
                if 0 <= c[0] < w and 0 <= c[1] < h and c not in seen and not (int(words[c[1], c[0]]) >> 10) & 3:
                    seen.add(c); dq.append(c)
        walked = {(o['x'], o['y']) for o in obs if o.get('trail') == g['name'] and o['map'] == g['num']}
        edge = 0 if lo == 0 else w - 1
        def fault(c):
            return (lo <= c[0] <= hi and gy <= c[1] < gy + 7 and c not in g['stairs']) or c[0] == edge
        out.append(dict(gate=g['name'], walked=sorted(walked), walked_not_in_collision_data=sorted(walked - seen),
                        faults=sorted(c for c in walked | seen if fault(c))))
    return out

def main():
    engine = Path(sys.argv[1]).resolve(); out = Path(sys.argv[2]).resolve()
    if out.exists(): shutil.rmtree(out)
    out.mkdir(parents=True)
    (out / 'depth.c').write_text(HEAD.replace('RUNTIME_C', str(ROOT / 'tools/gba/maps/runtime.c')) + body())
    flags = shlex.split(os.environ.get('MGBA_FLAGS', '')) or ['-lmgba']
    subprocess.run(['cc', '-O1', str(out / 'depth.c'), *flags, '-o', str(out / 'runtime')], check=True)
    lines = subprocess.check_output([shutil.which('arm-none-eabi-nm'), str(engine / 'pokeemerald.elf')], text=True)
    wanted = {'MapProof_Boot', 'MapProof_Enter', 'MapProof_ReadState', 'gMapProofState'}
    symbols = {r[2]: r[0] for l in lines.splitlines() if len(r := l.split()) == 3 and r[2] in wanted}
    (out / 'symbols.txt').write_text(''.join(f'{k} {v}\n' for k, v in symbols.items()))
    r = subprocess.run([str(out / 'runtime'), str(engine / 'pokeemerald.gba'), str(out / 'symbols.txt'), str(out)],
                       capture_output=True, text=True, timeout=5400)
    (out / 'run.jsonl').write_text(r.stdout)
    for file in out.glob('*.ppm'):
        Image.open(file).save(file.with_suffix('.png')); file.unlink()
    obs = [json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
    depth = analyse(engine, out, obs)
    by = bypass(engine, obs)
    bad = [d for d in depth if d['hidden_pixels']] + [b for b in by if b['faults'] or b['walked_not_in_collision_data']]
    (out / 'results.json').write_text(json.dumps(dict(exit_code=r.returncode, stderr=r.stderr[-2000:], depth=depth, bypass=by), indent=1) + '\n')
    for d in depth:
        print(d)
    for b in by:
        print(b['gate'], 'walked', b['walked'], 'faults', b['faults'], b['walked_not_in_collision_data'])
    print('exit', r.returncode, r.stderr[-400:], 'faults', len(bad))
    sys.exit(r.returncode or (1 if bad else 0))

if __name__ == '__main__':
    main()
