#!/usr/bin/env python3
"""Headless mGBA checks for Violet City's cleanup (Cherrygrove's runtime.py harness; one emulator run).

    MGBA_FLAGS='-I... -L... -lmgba ...' python3 tools/gba/maps/violet_city/runtime.py ENGINE OUT

Into both gates by both stairs, the gates' walls and the tree rows round them blocking, the house by the east
gate (door step on the paving, its door and interior), through each gate to Route 31 and Route 36 and back, the two open rows behind Sprout Tower's top roof, a walk down the north road, over the
north bridge, across the landing and the south bridge to the main street, the lake blocking on foot, the
hall's front blocking at its door, the back path behind it open, the lawn its old west wing gave back
walkable, and every door: its opening frames, the interior loaded, back outside below the door on the way out.
Every capture is compared with the installed native decode outside the player sprite: results.json
records the share of identical pixels per frame.
"""
from __future__ import annotations
import json, os, shlex, shutil, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path[:0] = [str(HERE)]
import violet as V                                   # noqa: E402

VIOLET, EAST_GATE, WEST_GATE = 43, 33, 45            # sMapProofMaps / map group indices (src/apocrypha_map_proof.c)

TEMPLATE = r'''
#define main unused_map_qualification_main
#include "RUNTIME_C"
#undef main
#define RIGHT 16
#define LEFT 32
#define UP 64
#define DOWN 128
static const char *out;
static void shot(const char*t){screenshot(out,t);call("MapProof_ReadState",0);unsigned a=sym("gMapProofState");printf("{\"shot\":\"%s\",\"map\":%u,\"x\":%u,\"y\":%u}\n",t,c->busRead32(c,a+8),c->busRead32(c,a+12),c->busRead32(c,a+16));fflush(stdout);}
static void go(unsigned map,unsigned x,unsigned y){call("MapProof_Enter",map|(x<<8)|(y<<16));frames(360,0);}
static void need(int ok,const char*tag){if(!ok){fprintf(stderr,"FAILED %s (map %u at %u,%u)\n",tag,state[2],state[3],state[4]);shot(tag);exit(40);}}
static void at(unsigned map,unsigned x,unsigned y,const char*tag){observe(tag);need(state[2]==map&&state[3]==x&&state[4]==y,tag);}
static void pos(unsigned*m,unsigned*x,unsigned*y){call("MapProof_ReadState",0);unsigned a=sym("gMapProofState");*m=c->busRead32(c,a+8);*x=c->busRead32(c,a+12);*y=c->busRead32(c,a+16);}
static void step(unsigned key){unsigned m0,x0,y0,m1,x1,y1;pos(&m0,&x0,&y0);int moved=0;for(int t=0;t<32&&!moved;t++){frames(2,key);pos(&m1,&x1,&y1);moved=(m1!=m0||x1!=x0||y1!=y0);}frames(moved?40:8,0);frames(16,0);}
static void door(unsigned x,unsigned y,const char*name){char t[64];go(VIOLET,x,y+1);at(VIOLET_NUM,x,y+1,name);
 frames(2,UP);for(int i=0;i<24;i++){frames(4,i<8?UP:0);sprintf(t,"door-%s-%d",name,i);screenshot(out,t);}frames(300,0);observe(name);
 need(state[2]!=VIOLET_NUM,name);sprintf(t,"inside-%s",name);shot(t);
 step(DOWN);frames(300,0);observe(name);need(state[2]==VIOLET_NUM&&state[3]==x&&state[4]==y+1,name);sprintf(t,"out-%s",name);shot(t);
 printf("{\"door\":\"%s\",\"ok\":1}\n",name);fflush(stdout);}
static void walk(unsigned key,int n,const char*name){char t[64];for(int i=0;i<n;i++){step(key);sprintf(t,"%s-%d",name,i);shot(t);}}
int main(int argc,char**argv){
 if(argc!=4){fprintf(stderr,"runtime ROM SYMBOLS OUT\n");return 2;}
 out=argv[3];FILE*f=fopen(argv[2],"r");if(!f)return 3;while(ns<128&&fscanf(f,"%79s %x",names[ns],&addrs[ns])==2)ns++;fclose(f);
 struct mLogger log={.log=quiet};mLogSetDefaultLogger(&log);c=mCoreFind(argv[1]);if(!c||!c->init(c))return 4;mCoreConfigInit(&c->config,"violet-city");c->setVideoBuffer(c,pixels,240);if(!mCoreLoadFile(c,argv[1]))return 5;
 c->rtc.override=RTC_FIXED;c->rtc.value=1789315200000LL;
 c->reset(c);frames(600,0);
 call("MapProof_Boot",0);frames(240,0);observe("new-game");
 // the east gate (both stairs) and the west gate (both stairs), their walls blocking
 go(VIOLET,72,57);at(VIOLET_NUM,72,57,"east-front");shot("east-front");
 step(RIGHT);step(RIGHT);frames(240,0);observe("east-gate");need(state[2]==EAST_NUM,"into-east-gate");shot("east-gate-inside");
 go(VIOLET,72,58);at(VIOLET_NUM,72,58,"east-front-lower");
 step(RIGHT);step(RIGHT);frames(240,0);observe("east-gate-lower");need(state[2]==EAST_NUM,"into-east-gate-lower");
 go(VIOLET,72,55);step(RIGHT);at(VIOLET_NUM,72,55,"east-gate-wall-blocks");
 go(VIOLET,7,29);at(VIOLET_NUM,7,29,"west-front");shot("west-front");
 step(LEFT);step(LEFT);frames(240,0);observe("west-gate");need(state[2]==WEST_NUM,"into-west-gate");shot("west-gate-inside");
 go(VIOLET,7,30);at(VIOLET_NUM,7,30,"west-front-lower");
 step(LEFT);step(LEFT);frames(240,0);observe("west-gate-lower");need(state[2]==WEST_NUM,"into-west-gate-lower");
 go(VIOLET,7,27);step(LEFT);at(VIOLET_NUM,7,27,"west-gate-wall-blocks");
 go(VIOLET,8,25);step(LEFT);at(VIOLET_NUM,8,25,"west-gate-trees-block");shot("west-gate-trees");
 go(VIOLET,73,50);step(RIGHT);at(VIOLET_NUM,73,50,"east-gate-trees-block");shot("east-gate-trees");
 // through each gate to its route and back: the far mat leads out, the route's stair leads back in
 go(VIOLET,72,57);step(RIGHT);step(RIGHT);frames(240,0);at(EAST_NUM,1,5,"east-gate-west-mat");
 for(int i=0;i<10;i++)step(RIGHT);at(EAST_NUM,11,5,"east-gate-east-mat");shot("east-gate-east-mat");
 step(RIGHT);frames(240,0);at(ROUTE31_NUM,6,13,"east-gate-to-route-31");shot("route-31-from-gate");
 step(LEFT);frames(240,0);at(EAST_NUM,11,5,"route-31-to-east-gate");
 for(int i=0;i<10;i++)step(LEFT);step(LEFT);frames(240,0);at(VIOLET_NUM,73,57,"east-gate-to-violet");
 go(VIOLET,7,29);step(LEFT);step(LEFT);frames(240,0);at(WEST_NUM,11,5,"west-gate-east-mat");
 for(int i=0;i<10;i++)step(LEFT);at(WEST_NUM,1,5,"west-gate-west-mat");shot("west-gate-west-mat");
 step(LEFT);frames(240,0);at(ROUTE36_NUM,75,20,"west-gate-to-route-36");shot("route-36-from-gate");
 step(RIGHT);frames(240,0);at(WEST_NUM,1,5,"route-36-to-west-gate");
 for(int i=0;i<10;i++)step(RIGHT);step(RIGHT);frames(240,0);at(VIOLET_NUM,6,29,"west-gate-to-violet");
 // on each gate's stair cell the screen shows one column past the map's edge: the gate's far end, no border trees
 go(VIOLET,6,29);at(VIOLET_NUM,6,29,"west-gate-stair");shot("west-gate-stair");
 go(VIOLET,73,57);at(VIOLET_NUM,73,57,"east-gate-stair");shot("east-gate-stair");
 // the house by the east gate: the paving reaches its door step, the door opens onto its interior
 go(VIOLET,70,44);step(UP);at(VIOLET_NUM,70,43,"house-door-step");shot("house-door");
 door(70,42,"House6");
 // behind Sprout Tower: two open rows under the top roof, the trees behind them blocking
 go(VIOLET,35,4);shot("beside-sprout-tower");step(RIGHT);step(RIGHT);step(RIGHT);at(VIOLET_NUM,38,4,"behind-sprout-tower");shot("behind-sprout-tower");
 step(UP);at(VIOLET_NUM,38,3,"behind-sprout-ridge");shot("behind-sprout-ridge");step(UP);at(VIOLET_NUM,38,3,"trees-behind-tower-block");
 step(DOWN);step(DOWN);at(VIOLET_NUM,38,4,"tower-blocks-from-behind");
 step(RIGHT);step(RIGHT);step(RIGHT);step(RIGHT);step(RIGHT);at(VIOLET_NUM,43,4,"out-the-far-side");shot("past-sprout-tower");
 // the north road, both bridges and the landing, south to the main street
 go(VIOLET,39,13);at(VIOLET_NUM,39,13,"north-road");shot("north-road");
 walk(DOWN,30,"south");
 observe("main-street");need(state[2]==VIOLET_NUM&&state[3]==39&&state[4]==43,"walked-south-to-the-main-street");
 printf("{\"walked\":\"north-road-to-main-street\"}\n");
 // the lake blocks on foot
 go(VIOLET,30,15);step(DOWN);at(VIOLET_NUM,30,15,"lake-blocks");shot("lake-blocks");
 // the hall: its door blocks from the spur, the lawn its old west wing gave back is open
 go(VIOLET,58,43);step(UP);at(VIOLET_NUM,58,43,"hall-blocks");shot("hall-front");
 go(VIOLET,54,33);step(RIGHT);step(RIGHT);at(VIOLET_NUM,56,33,"back-path-open");shot("back-path");
 go(VIOLET,47,40);step(RIGHT);step(RIGHT);at(VIOLET_NUM,49,40,"old-wing-open");shot("old-wing");
 // every door: it opens, the interior loads, walking out puts the player back below the door
DOOR_TESTS c->deinit(c);return 0;
}
'''

def generate():
    import doors as D
    tests = ''.join(f' door({d["cell"][0]},{d["cell"][1]},"{d["name"]}");\n' for d in D.DOORS
                    if d['name'] != 'EastGate')   # the east gate is entered by its stairs now (checked above)
    src = TEMPLATE.replace('RUNTIME_C', str(ROOT / 'tools/gba/maps/runtime.c')).replace('DOOR_TESTS', tests)
    return src.replace('#define RIGHT 16\n', f'#define RIGHT 16\n#define VIOLET {VIOLET}\n#define VIOLET_NUM {VIOLET}\n#define EAST_NUM {EAST_GATE}\n#define WEST_NUM {WEST_GATE}\n#define ROUTE31_NUM 29\n#define ROUTE36_NUM 44\n', 1)

def parity(engine, outdir, shots):
    img, _, _ = V.decode(engine)
    pad = 16 * 16
    canvas = np.full((img.shape[0] + 2 * pad, img.shape[1] + 2 * pad, 3), -1, np.int16)
    canvas[pad:pad + img.shape[0], pad:pad + img.shape[1]] = img
    canvas = np.where(canvas >= 0, canvas >> 3, -1)
    sprite = np.zeros((160, 240), bool); sprite[40:96, 96:144] = True
    res = []
    for s in shots:
        f = outdir / f"{s['shot']}.png"
        if s['map'] != VIOLET or not f.exists():
            continue
        frame = np.array(Image.open(f).convert('RGB')).astype(np.int16) >> 3
        x0, y0 = pad + s['x'] * 16 - 112, pad + s['y'] * 16 - 72
        cc = canvas[y0:y0 + 160, x0:x0 + 240]
        valid = (cc[..., 0] >= 0) & ~sprite
        res.append(dict(shot=s['shot'], x=s['x'], y=s['y'], identical=round(float(((cc == frame).all(-1) & valid).sum() / max(1, valid.sum())), 4)))
    return res

def main():
    engine = Path(sys.argv[1]).resolve(); out = Path(sys.argv[2]).resolve()
    if out.exists(): shutil.rmtree(out)
    out.mkdir(parents=True)
    (out / 'violet_runtime.c').write_text(generate())
    flags = shlex.split(os.environ.get('MGBA_FLAGS', '')) or ['-lmgba']
    subprocess.run(['cc', '-O1', str(out / 'violet_runtime.c'), *flags, '-o', str(out / 'runtime')], check=True)
    lines = subprocess.check_output([shutil.which('arm-none-eabi-nm'), str(engine / 'pokeemerald.elf')], text=True)
    wanted = {'MapProof_Boot', 'MapProof_Enter', 'MapProof_ReadState', 'gMapProofState'}
    symbols = {r[2]: r[0] for l in lines.splitlines() if len(r := l.split()) == 3 and r[2] in wanted}
    assert symbols.keys() == wanted, wanted - symbols.keys()
    (out / 'symbols.txt').write_text(''.join(f'{k} {v}\n' for k, v in symbols.items()))
    r = subprocess.run([str(out / 'runtime'), str(engine / 'pokeemerald.gba'), str(out / 'symbols.txt'), str(out)],
                       capture_output=True, text=True, timeout=5400)
    (out / 'run.jsonl').write_text(r.stdout)
    for file in out.glob('*.ppm'):
        Image.open(file).save(file.with_suffix('.png')); file.unlink()
    obs = [json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
    res = dict(exit_code=r.returncode, stderr=r.stderr[-2000:], parity=parity(engine, out, [o for o in obs if 'shot' in o]))
    (out / 'results.json').write_text(json.dumps(res, indent=1) + '\n')
    print(r.returncode, r.stderr[-600:])
    sys.exit(r.returncode)

if __name__ == '__main__':
    main()
