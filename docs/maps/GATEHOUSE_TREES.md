# Trees round a gatehouse

Owner rule, 2026-11-25. Applies to every Johto gatehouse on every map.

Every Johto gatehouse gets its trees laid out the way the finished Route 31 gate has them, plus one
row of trees directly under the gate. This is the accepted result at both Violet City gates
(`tools/gba/maps/violet_gates/trees.py`). Do it this way first time, on every map:

- Behind the gate: rows on the forest's normal 32 px spacing, the last row with its crown top 32 px
  above the gate art's top-left pixel. Its trunks tuck 8 px behind the roof and show only at the roof corners.
- Under the gate: one row with its crown top 96 px below that same pixel, tips 10 px over the ledge,
  then the rest of the forest on the normal spacing.
- Never change the spacing between rows, never leave a lawn strip or a doubled row where the gate's
  rows meet the forest. If the forest beside the gate is off those rows, move that whole strip of
  forest (its columns, map edge to map edge) by half a tree so its rows land on the gate's rows.
  A stagger against the neighbouring forest is fine.
- No tree over walkable paving. The column beside the stairs steps down half a tree if the paving's
  corner is walkable there.
- Whole tree cut-outs drawn in order (ground, trees behind, gate, trees in front). No clipped or doubled
  trees and no background inside a tree tile.
- Anything that frees tileset tiles counts the layout's border block as in use.

## Gatehouse interiors and links

Both Violet gates use the shared Johto gate room (`LAYOUT_VIOLET_EAST_GATE` / `LAYOUT_VIOLET_WEST_GATE`
on `data/layouts/JohtoGate`, tilesets `johto_gate`): HGSS's east-west gate, a mat on each side wall, an
officer behind the counter. Each mat is an arrow warp. Every stair cell outside warps to the mat on its
side, and each mat leads back out to the first stair cell on that side. `tools/gba/maps/violet_city/runtime.py`
walks Violet, gate, route and back through both gates.

## The column past a gate on the map's edge (owner review, 2026-11-29)

A side gate stands against its map's edge, and the player on its stair cell sees one column past that
edge. Never leave the border block there: it puts half trees against the gate on their own rows, and on
the routes the gate art (G02) is cut flat at that end. Check this on every map with a gate before
showing it: capture the screen with the player on the stair cell.

- The gate's far end is drawn whole in that column (far wing and far stairs).
- No tree beside the gate. Only trees whose rows the map's own forest carries to that edge continue, whole.
- Nothing inside the map changes. `tools/gba/maps/gate_far_side/build.py ENGINE` builds the column as a
  solid strip map joined as a connection, from tiles the tileset already has. Add the map's gate to its
  `EDGES` list. Done for Route 31, Route 36 and both Violet gates.

## Checks before showing any gate (owner review, 2026-11-29)

- Both sides of every gate follow this rule, the route side as well as the town side. Route 31's own gate
  had no row under it until 2026-11-29 (`tools/gba/maps/gate_far_side/route31_under_row.py`).
- Capture the player standing on each stair cell. The player must be drawn on top of the stairs: stair
  cells use the covered layer type, never normal.
- Run `tools/gba/maps/gate_far_side/depth_check.py ENGINE OUT` for every gate exterior (add the gate to its
  `GATES` list). It captures the player on each stair cell walking in, walked out of the gate, and turned
  up and down, and fails if any pixel of the sprite is hidden by the map's top layer. The cell above the
  upper stair holds the end of the gate's wing: it must be solid and use the covered layer type.
- The same run walks up and down beside the gate, trying to walk toward it on every row, and fails if the
  player reaches a cell inside the gate's block or the map's edge behind it. Cells that hold any part of
  the gate (wing, stair top) are solid.
