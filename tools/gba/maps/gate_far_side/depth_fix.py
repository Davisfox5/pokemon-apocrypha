#!/usr/bin/env python3
"""Depth at the gates' stairs (found by depth_check.py, 2026-11-30).

The cell above each gate's upper stair cell holds the end of the gate's wing on the top layer. With the
normal layer type that layer draws over the player's head on the stair. Those cells take the covered type,
so the player (who stands in front of the wing) draws over it. On Route 31 the three cells beside the
gate's wall above the stairs were walkable although they hold the wing: they are made solid, as the same
cells at the other gates are.

Usage: depth_fix.py ENGINE   (safe to run again)
"""
import sys
from pathlib import Path
import numpy as np
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import build as B

# edge index in build.EDGES, cells to cover, cells to make solid
FIX = [
    (1, [(6, 12)], [(6, 10), (6, 11), (6, 12)]),     # Route 31
    (2, [(6, 28)], []),                              # Violet, west gate
    (3, [(73, 56)], []),                             # Violet, east gate
]

def main(engine):
    engine = Path(engine)
    for ei, cover, solid in FIX:
        e = B.EDGES[ei]
        ts = B.Set(engine, e['primary'], e['secondary'])
        mj, lay, words, border = B.load(engine, e)
        for x, y in cover:
            m = int(words[y, x]) & 1023
            part = m >= 512
            others = int(((words & 1023) == m).sum()) - 1
            ts.attrs[part][m - 512 * part] = (int(ts.attrs[part][m - 512 * part]) & 0x0FFF) | 0x1000
            print(e['map'], (x, y), 'metatile %03x covered; used in %d other cells' % (m, others))
        for x, y in solid:
            words[y, x] = (int(words[y, x]) & ~0x0C00) | 0x0400
        for part in (0, 1):
            (ts.dirs[part] / 'metatile_attributes.bin').write_bytes(ts.attrs[part].astype('<u2').tobytes())
        (engine / lay['blockdata_filepath']).write_bytes(words.astype('<u2').tobytes())

if __name__ == '__main__':
    main(sys.argv[1])
