## Latest: complete Routes 38 and 39, fresh HGSS reconstruction (October 25)

Owner explicitly chose complete routes after rejecting the terrain-only attempts. Fresh engine baseline is the
accepted Ecruteak revision before all rejected Route 38/39 work. Source `codex/routes3839-complete`, commit
`7cf7ce296f2cf8fc51bc2ad0181d24efab7908ac`; native maps 80.53/54, shared private banks, original dimensions.
Trees, fences, tall grass, directional ledges, stairs, pasture and original-model farm buildings are included.
Latest shared Johto catalog routines and Porytiles used. Porymap/native pixels match; local build, a continuous
344-step tour, 79 ledges, 365 obstacle cases, signs, ordinary saves and cold Continue pass. Twenty-one real game
frames match 719,840 native RGB555 pixels after explicit exclusions. Owner visual review remains pending.

Read [complete-route evidence](../gba/art/routes3839-complete/README.md). Farm interiors, Ecruteak gatehouse,
Olivine connection and campaign actors/rewards remain unwired; this is full outdoor architecture. Prior drafts
and saves preserved. Do not replay the authoring scripts over the committed native maps.

## Latest: Routes 30 and 31 by the Mahogany/Route 43 process (October 25)

Owner: "do the routes between Cherrygrove and Violet City in the same manner" as Route 29. Both are HGSS
only, rendered from DS data at 16 px per cell, and traced square by square. Trees sit on non-overlapping
2x2 roots, the ground is the Cherrygrove painter, and the catalog art and terrain are Blackthorn's FRLG
rock, Route 43's pond and the catalog stairs.

- Route 30 = HGSS + (5,2), 37x104. Cherrygrove's band sits south and two rows north repeat HGSS row 0, its
  stairs as road.
- Route 31 = HGSS, 64x32. G02 gatehouse and Dark Cave warps sit on HGSS's cells.

Each route has its own CherrygrovePrimary copy (`cherrygrove_route30`, `cherrygrove_route31`), packed
jointly by `tools/gba/maps/route30_catalog/pair_pack.py`. The cells visible across the 30/31 seam are
secondary ids both secondaries define.

Engine change (PR #39): a crossing into a map on another primary loads that primary and redraws the whole
view. The cells on screen otherwise keep the old tilesets' tile numbers.

Checks:
- Audits are clean: Route 31 has 6 declared gatehouse-base cells.
- Walkable areas equal HGSS. Route 30 adds the 6 pad road cells.
- All four seam directions are clean.
- Porymap 6.3.1 exports equal the native decodes.
- Both headless runs pass: walks, gate and cave warps, ledges, blocks, items and saves.

Owner review (October 25), refined the same day:
- The houses are now Gen 3 sprites by Blackthorn's method (HGSS models at C06's angle,
  `tools/gba/maps/route30_catalog/buildings.py`).
- Second review: the stairs reuse the Johto pieces (`stair_pieces.py`). North-south flights take the earlier
  Route 30's grey treads; east-west flights take Route 36's plank flight.
- The road meets each flight on the flight's own columns.
- HGSS moved one column east, so the trees stand in the Cherrygrove band's columns. Route 30/31 offsets
  are -27/27.
- Johto rock colouring: the owner-locked Mahogany's, Blackthorn's FRLG terraces in the HGSS ramp
  (`rock.py` ROCK_RAMP, identical in Mahogany, Route 43, Blackthorn and Route 30). Use it for Johto rock.
- Cherrygrove's sea cliff is redrawn in it and turns north at Cherrygrove columns 40-41 into Route 30's west
  wall, at HGSS's levels (`tools/gba/maps/cherrygrove_town/`, installed after the pack). The wall's cells sit at secondary ids
  from 596, defined in both Route 30's and Cherrygrove's secondaries. CherrygrovePrimary palette 5's seven
  unused slots now hold the ramp. Route 30's primary now keeps only palettes 0 and 3 (all its visible
  Cherrygrove cells use) and frees 1, 2, 4 and 5 for route art.
- The route's tree lattice runs on through the band and Cherrygrove's north forest (the seam forest,
  `reference.py` BAND_ROOTS / CG_ROOTS), crowns overlapping. Rock tops meeting same-height grass take
  `rock.py`'s soft fringe. Order: `cherrygrove_town/town.py --render` and `--primary`, Route 30 assembly,
  `pair_pack.py --install`, `town.py --install`.
- Whole-town cleanup (October 26, `gba/art/cherrygrove-town/README.md`): Cherrygrove moves to its own
  CherrygrovePrimary copy (`cherrygrove_town`); forests on the overlapping lattice; the islands in Johto rock;
  the pond with Route 30's natural bank; the beach's sand wedges cleared. The houses are the owner's accepted
  architecture: keep them. Traversal, warps and every other
  CherrygrovePrimary map unchanged. Owner revisions: the approved C06 Center and M01 Mart
  (`gba/art/johto-common/approved-buildings.json`; the tower Mart is gone), every dirt path on Route 30's
  road ground with rounded corners, HGSS Route 32's pier boards on the dock, the two small boats redrawn
  (`boats.py`), the large boat as the base draws it. The copy animates only sea tiles 1-87, the previews
  draw a frozen secondary (`cherrygrove_preview`), and the town's sheet stops at slot 495 (tiles 1008-1023
  are the door frames'). 26 copy slots left.
- Violet City (October 29, `gba/art/violet-city-review/README.md`): the newest Violet, Route 36 and the west
  gate ported from `codex/johto-editor-consolidation` 8eb43845f6 into PR #39's engine branch unchanged
  (engine 42cd9d1a53), then cleaned: cobble streets with a sand verge and rounded corners, HGSS's north
  lake bank, HGSS's landing border and ring. Both private tilesets repacked
  from scratch (`tools/gba/maps/violet_city`). October 30: door slots 496-511 always reserved for door
  animations; the islet back as the port had it (owner's choice); the university rebuilt as a Johto hall
  in Sprout Tower's materials, 15 x 8 cells (was 20 x 9), saving 39 tiles. October 31: Sprout Tower and
  the hall in HGSS's lighter roof tones, with HGSS's own carved front (no stone plinth); the tower's
  edging cleared; the hall two storeys, centred on its door, both roofs the tower's full hip roof (the
  lower one wrapping round the upper floor). Owner accepted Sprout Tower and the hall
  (October 31, "lock those in"): don't redraw them without a new request.
  Doors (October 31): all eleven animate (`tools/gba/maps/violet_city/doors.py`, frames on the top layer via
  the `layered` door-table flag added to `src/field_door.c`) and lead into working shells (Center, Mart,
  university, lecture hall, five houses, Sprout Tower). Door cells sit where the player
  stands against the building (house doors one row up from their first cut, Sprout Tower and the hall 8 px lower).
  Entering a door: the fade starts halfway through the step onto the door cell, the warp as the player stops (engine `Task_DoDoorWarp`, all maps).
  November 3: the tower's and hall's doors at HGSS's full 17 rows; the Center on lawn, a 3-cell street to its door. 1 tile free.
  November 3, interiors (`tools/gba/maps/violet_interiors`, `gba/art/violet-interiors/README.md`): Sprout Tower 1F-3F as
  HGSS has them, the university (HGSS school plus a library wing), the lecture hall (HGSS gym, the pit a stone practice
  court), five campus homes; all rendered from HGSS's own room data, each building on a private tileset pair. No NPCs yet.
  November 4 (owner): Sprout Tower and the houses rebuilt in Gen 3 pieces (sprout_native.py on HGSS's plan; houses_native.py
  from floor plans, FireRed pieces, the Celadon apartments' method); lecture hall shortened, desks facing the court.
  November 5 (owner): houses get kitchens and paired beds on the north wall (S.S. Tidal cabins), FireRed pieces retoned to
  HGSS's Violet house colours; the lecture hall's glass panels and rails replaced with court stone.
  November 5, round 4: owner approved all but Sprout Tower; Sprout Tower 1F-3F rebuilt as a custom tileset converted from
  HGSS's textures (sprout_gen3.py), pillar at Gen 3 pitch (wall height, two bands, no black cap), FireRed ladders; 23 x 26.
  November 8: Johto Center (HGSS 1F + B1F) and Mart (HGSS, 18 wide, two counters: Cherrygrove Discount Corner, Violet specialty) on
  shared layouts for Cherrygrove and Violet; Sinnoh Center (Platinum's plans) for Sandgem. Rebuilt after the owner rejected DS
  renders: Emerald's own Center/Mart pieces square by square on the originals' plans (shops_native.py; johto_shops.py and
  sinnoh_shops.py install). Engine: shop discount flag, westward escalator exit. Unova Center waits on owner-supplied B2W2 files.
  November 10 (owner approved the modern mockup): Johto Center 1F/B1F styled by modern() in shops_native.py (cool floor, white
  panels with the red band, slate counters, displays, light strips, kiosks); station posts and notice board finished; walk audit
  fixes (side walls, escalator rails, plant tops, staff side closed, B1F escalator warp now (15, 11)); warm decor (wood bookshelf,
  region map, planters, rugs, runner) as proposals. Porymap probe not re-run on this build.
  November 6: owner accepted Sprout Tower (statues off the black row; 3F east statues and rail one square east). Interiors locked in.
- West of HGSS's west wall the padding stands at the wall's top, so the wall has one face and the north
  rock no longer turns a corner.
- The south road keeps the painter's wavy edge down to Cherrygrove's band.

Read `gba/art/route30-catalog/README.md` and `gba/art/route31-catalog/README.md`. Next: owner visual review.

## Previous: Route 29 by the Mahogany/Route 43 process (October 25, owner review fixes)

The owner rejected the October 24 draft: placement, overlapping trees, paths, missing grass, ledges,
borders and walking routes were wrong. Root causes:

- The old screenshot reference is a tilted capture at about 12 px per row.
- Roads were drawn from a footstep flag.
- HGSS 0x38/0x39 are jump-east/west ledges, not walls.

Rebuilt on the accepted process. HGSS is rendered from its DS data at 16 px per cell (native = HGSS +
(4,3), 102x35). The Cherrygrove tree sits on non-overlapping 2x2 roots (integer program). Ground is the
Cherrygrove painter on HGSS's 8 px lawn/road grid. Catalog G15/L11-13/G01a/P14 come from
`codex/violet-city` de5d8cfb. Seam windows use only metatiles both towns draw identically, with New Bark
ids pinned. Exact pack onto CherrygrovePrimary.

Owner decision, October 25: HGSS only. The carried coast (ridge, sea, lookout) is removed; the map ends
at HGSS's south forest border. The Potion is HGSS's item ball at (82,5), `FLAG_ITEM_APOC_ROUTE29_POTION`
(0x264). Crown cells stay solid, so the walkable area equals HGSS. DESIGN.md's Route 29 entry still
names the ridge and a hidden Potion; it was not edited.

Seam follow-up (owner: "fix the weird borders on the left and right"): HGSS's road met both town roads
half a cell off, with a wavy edge against the towns' straight kits, and the route's palettes were written
with a different 8-bit rounding than the towns', so the seam strips showed a shade darker in Porymap. The
straight runs next to each window now sit on the towns' road rows with the kits' own edge, the windows
carry the lawn rims, and palettes are written as 5-bit value x 8.

Checks: material audit 3,072/3,072, walkable area equal to HGSS, seams clean, Porymap 6.3.1 export equal
to the native decode. Headless mGBA walks the route step by step and tours every area; all ledges,
blocks, grass, signs, the item ball and saves pass. Engine `claude/route29-hgss-decoded` (PR #34). Read
`gba/art/route29-catalog/README.md`. GitHub Actions is disabled on the engine repo. Next: owner visual
review.

## Previous: Route 29 rebuilt from the decoded HGSS map (October 24, superseded)

Redone from scratch under `docs/GBA_MAP_RECONSTRUCTION.md`. The decoded DS map
(terrain types, collision bytes, zone events) is the square-by-square reference;
material and traversal are separate grids with a ledger and a declared-adaptation
list. Native art: accepted lawn, dirt kit and the 2x3 Cherrygrove tree with complete
footprints (HGSS canopy stacking via composite metatiles); tall grass, ledges, walls,
gate, Apricorn tree, flowers and sign sliced from the HGSS render. Tileset
`route29_hgss` pins every seam metatile id used by Cherrygrove and New Bark and
leaves tile 0x200 blank (stale-VRAM artefact after connection crossings). Ridge and
seam windows carried from `2722eaf`. Checked: local ROM build, headless mGBA (both
connections, all ledges, walls, gate, grass, signs, trees, Potion, save, cold reload,
Continue), Porymap 6.3.1 offscreen project/map load, audit 2478 agree / 18 declared.
Branch `claude/route29-hgss-decoded`, PR against `apocrypha`. Read
`gba/art/route29-hgss/README.md`. Next: owner visual review of the comparison
sheets and gameplay frames; known limits are listed there. Do not replay the
generator over Porymap edits on the branch.

## Previous: Route 29 rebuilt from HGSS slices as a Porymap tileset (superseded draft)
## Dragon's Den and Slowpoke Well (November 11, owner review pending)

Both built by a shared Johto cave kit, `tools/gba/maps/johto_caves/` (Mt. Mortar's method as a library: render, events, assemble, pack, install, check, runtime, porymap, review), each cave's specifics in its own `cave.py` (`tools/gba/maps/dragons_den/`, `tools/gba/maps/slowpoke_well/`, thin entry scripts beside it). Engine `claude/dragons-den` (on `claude/mt-mortar`) adds `DragonsDen_Entrance` (id 70, 32x32) and `DragonsDen` (71, 64x64) from HGSS D44R0101-0102 (area bank 86), wired to Blackthorn (32, 4), metatile 521; the shrine, its deck, the pier, the wreck and the whirlpool keep HGSS's own pixels (each group in 15 colours), the whirlpool is solid (no Whirlpool in Gen 3), the shrine's interior is not built (door solid, its warp left out), the moss terraces take `d17_rdr1`'s green. Engine `claude/slowpoke-well` (on `codex/azalea-town`, the other session's Azalea) adds `SlowpokeWell_Entrance` (51), `_B1F` (52, 64x32), `_B2F` (53) from D26R0101-0103 (bank 84), wired to Azalea's well ladder (48, 14), metatile 208; puddles are Emerald's own (MB_PUDDLE); the Strength boulder on B1F is placed. Both lossless with exact banks; audit (reach equals HGSS's), headless mGBA and Porymap 6.3.1 pass; the towns change no pixel. Read `gba/art/dragons-den/README.md` and `gba/art/slowpoke-well/README.md`.

## Mt. Mortar (November 5, owner review pending)

Engine branch `claude/mt-mortar` (stacked on `claude/ice-path`) adds `MtMortar_1F_Entrance` (id 66, 96x64), `_1F_Back` (67, 75x88: HGSS's 96x96 cropped of its void margin, because Gen 3 loads a map only while (w+15)*(h+14) <= 10240), `_2F` (68, 64x64) and `_B1F` (69, 64x96) from HGSS zones D38R0101-0104 (area bank 79) by the cave method: `mt_mortar/assemble.py` uses Dark Cave's layout code and recolours to HGSS's Mt. Mortar textures. New in this cave: the 1F falls as MB_WATERFALL in HGSS's own pixels (as Route 45's cascades), Rock Climb walls as MB_ROCK_CLIMB with HGSS's holds pasted on the normal wall (AGENTS.md), east ledges (the routes' west ledge unmirrored), 1F back's brown hall in `droad02`'s tones; Ice Path's owner reviews carried over (north edges drop, up-ladders top over foot). Lossless pack: 523 tiles, 295 metatiles. HGSS's warps index for index; two Strength boulders placed. Route 42: native wiring only (its four mouths become doors; no pixel changes). Audit (field-move reach equals HGSS's on every floor), headless mGBA (41 captures: all mouths, every warp, the falls' current, the Waterfall and Rock Climb prompts, east and west ledges, save/continue) and Porymap 6.3.1 pass. Owner review November 6: one stair throughout (Ice Path's Seafoam 644, east-west flights turned on their side, each climbing the way HGSS's floor says), Dark Cave's cave water, no south face on a wall HGSS shows facing north, and the falls as Emerald's own animated waterfall (`InitTilesetAnim_MtMortar` in tileset_anims.c, tiles 506-511) with the upper pool kept as water. Owner review November 8: east-west flights as the routes' side stairs (S04/S05) down each wall tier; doors are Union Cave's own arch light, cut from its native `UnionCaveRoute32Entrance` into `gba/art/mt-mortar/source/union-cave/door-light.png` by the owner's direction, on a straight rim, and holes are that arch in darks set into a levelled wall (196 metatiles). Not placed: NPCs, items, encounters. Read `gba/art/mt-mortar/README.md`.

## Ice Path (November 3, owner review pending)

Engine branch `claude/ice-path` joins the Mahogany stack (`claude/route-42`) and the Blackthorn stack (`claude/dark-cave`) in one merge (only registration lists conflicted; both sides kept), then adds `IcePath_1F` (id 62, 64x64), `_B1F` (63, 32x64), `_B2F` (64, 64x32), `_B3F` (65, 32x32) from HGSS zones D39R0101-0104 (area bank 76) by Dark Cave's method: `ice_path/assemble.py` maps each floor from HGSS's data and draws it with Dark Cave's layout code (the Johto route rock and road), recoloured to HGSS's Ice Path; FRLG Icefall Cave's slide ice (843, MB_ICE), pillar (2x2 clusters), crystal and ice rock, holes and ladders recoloured the same way; HGSS's nine stair flights as FRLG Seafoam's ice stairs (644; owner review November 4: they had been left out). Owner review November 5: raised floors' north edges are drops with HGSS's pale lip, not cliff faces looking south (`assemble.py` limits Dark Cave's back-slope rule to floor that is really lower); up-ladders are Seafoam's top (654) over its foot (662), not the foot twice. HGSS's warps index for index; B1F's four script holes are MB_MT_PYRE_HOLE; Strength boulders drop to B2F as FRLG Seafoam's (flags 0x4E7-0x4EF named for it; 1F hides the B2F copies once). Lossless pack: 209 tiles, 68 metatiles. Route 44 (89,9) and Blackthorn (57,16): native wiring edits only, no pixel changes. Audit (reach equals HGSS's on every floor), headless mGBA (35 captures: doors, every ladder and stair flight, a hole drop, ice slides, a boulder pushed into a hole) and Porymap 6.3.1 pass. Not placed: NPCs, items, encounters. Read `gba/art/ice-path/README.md`.

## Dark Cave (November 3, owner-accepted: ten years on, the mine, Dive)

Owner direction (November 2-3): make the cave read as ten years later with bigger changes, dig a new mine section, use existing art from the repo's games (new tiles only when unavoidable), and add a Dive spot in the lake to an underwater path and a new cave section built from scratch. `decade.py` edits the mapped ledger before drawing: the Route 31 side's mine (drift from the west cavern at (14-15, 26), gallery closed by a rockfall, ore and quartz stopes, crosscut, lower gallery, barricaded drift, loading room; rock rings like HGSS's), a sign (13, 26); the Route 45 side's lake two cells higher (no one-cell fingers), a 3x3 Dive spot (37-39, 31-33) in Emerald Cave's dive water recoloured, a rockfall across the east shore path (48-51, 39-40), camps, moss rocks spread one at a time without cutting reach, debris heaps (FRLG Power Plant 693), a worn track, the Johto grade. Props are Slateport crates, Mauville's log stack, the route sign, FRLG boulders in ore and quartz tones. No lamps or rails (no existing art). New maps: `DarkCaveGrotto` (id 51, 40x30, `grotto.py`, a creative proposal: pool, terrace, quartz chamber, two stair flights) and `DarkCaveUnderwater` (id 52, 64x64 in the Route 45 side's coordinates, `underwater.py`: Emerald's underwater pieces by rule, recoloured). Dive connection Route 45 side to the path, emerge back (only under the spot); the path's water door (28, 33) warps into the grotto's pool; the grotto dives back to (28, 34) by ON_RESUME setdivewarp. All four maps pack losslessly into `gTileset_DarkCavePrimary` (330 tiles, 176 metatiles). The audit proves reach against HGSS: added cells are only the mine, lost cells only the decade's blocked cells, exits join as in HGSS on foot and with Surf, every HGSS item and NPC cell is still reached, the Dive spot equals the emerge cells. Headless mGBA 54 captures (Dive with Gen 3's TrySetDiveWarp/DoDiveWarp both ways, the door, the grotto's dive back) and Porymap 6.3.1 pass. **Owner accepted and locked all four maps on 2026-11-03** (engine `0ce719368e`): edit their native source, never regenerate them; `install.py` refuses to run over them.

Sixth pass (November 1): engine branch `claude/dark-cave` (stacked on `claude/route-46`) has `DarkCaveRoute45Side` (id 49) and `DarkCaveRoute31Side` (id 50), 64x64 each in HGSS coordinates, in the owner's chosen style, HGSS's own cave textures (no Union Cave assets). Owner review (October 31): no HGSS render pixels, no blended tiles. `assemble.py` maps the cave cell by cell from HGSS's data (floor heights and tier tops from its mesh, stairs, ledges, water, boulders) and draws it with the routes' own pieces (FRLG rock via `rock_frlg`, the routes' road and shore, FRLG ledges and boulders, catalog flights S01-S05; HGSS's void is rock), then swaps every colour for HGSS's cave colours. Later reviews (October 31, November 1): ponds are FRLG General's rock-edged pond, one brown lip only where water meets ground; HGSS's 2x2 rock piles are small route-rock formations and its moss rocks FRLG's boulder in HGSS's moss tones; `regularise` cleans the mapped shapes (floor-height noise, far outer tiers, free-standing and narrow formations, spines, bumps, nubs). Traversal is HGSS's permission grid (MB_CAVE floor, pond water, one-way ledges, arrow-warp exits, the hole as a non-animated door); underground, Flash required. Doors pair as in HGSS: Route 45 (10,6) with the Route 45 side, its south exit with the Route 31 side's hole, the Route 31 side's exit with Route 46 (20,9). Routes 45 and 46 stay locked: native wiring edits only (mouth metatile behaviour, collision, one warp), no pixel changes. Route 31's exit stays solid (another agent's maps). Rock Smash rocks and the Strength boulder are placed; NPC, items and encounters are not. Read `gba/art/dark-cave/README.md`.

## Route 46 (October 29, owner-accepted)

Engine branch `claude/route-46` (stacked on `claude/route-45`, engine PR #43) has `Route46` (id 48, 32x70) west of Route 45's foot, from decoded HGSS land_data 113-114 and the top six rows of Route 29's chunk below by Route 45's method: Blackthorn's FRLG rock terraces, the Dark Cave mouth (solid; Dark Cave not built) and FRLG boulders, HGSS's Rock Climb wall as cliff with its pegs (solid; Gen 3 has no Rock Climb), S01-S03 flights, T01, G15, P14/P13, and the Route 29 gatehouse as the whole G01a (doorways solid; the gatehouse and Route 29's side are not built in this style). Owner review (October 29): the woods close on the gate, two lattice trees behind its roof narrowing the road to its doorway, and the map ends under the gate so its border never shows. Route 45 is locked, so `pack_fixed.py` packs Route 46 beside Route 45's tilesets: Route 45 keeps every pixel and gains its connection west (offset 128) and 18 appended metatiles (892-909) and 7 tiles (992-998) no Route 45 cell uses. The seam opens on exactly HGSS's rows: Route 45's west-edge stairs (0, 138-140) onto Route 46's lawn (31, 10-12), and the dirt plateau (29-31, 20-23), unreached as in HGSS without Rock Climb. Foot reach equals HGSS's from Route 45's stairs plus the road under HGSS's taller gate. Audits (0 material mismatches), headless mGBA (33 captures, seam crossed both ways on all three rows, mid-step included) and Porymap 6.3.1 pass. **Owner accepted and locked it on 2026-10-30** (engine `f4d5ab678a`): edit its native source, never regenerate it. Read `gba/art/route-46/README.md`. Not placed: trainers, Apricorn trees, the X Speed, wild encounters.

## Route 45 (October 28, owner-accepted)

Engine branch `claude/route-45` (stacked on `claude/blackthorn-city`, engine PR #26) has `Route45` (id 47, 32x160) south of Blackthorn, from decoded HGSS land_data 108-112 by Route 42's method: Blackthorn's FRLG rock, its cave mouth on Dark Cave (solid; its Route 45 side is not built) and FRLG boulders; the river and pond in CherrygrovePrimary's animated sea (Blackthorn's lake water) inside Route 43's natural bank; Blackthorn's plank bridge turned east-west on HGSS's seven decks; HGSS's own three cascades (Waterfall cells); S01-S03 straight and S04/S05 diagonal stairs (and stairs down to the river at both ends of the Surf route); T01, G15, P14/P13. Packed beside Blackthorn's tilesets (`pack_fixed.py`): Blackthorn keeps every pixel and its tilesets, and gains its south connection. For the 512-metatile budget the ground is one material per cell with lawn, road and rim wave repeating every 16 px; the road is Cherrygrove's sand, as Blackthorn's. Foot reach equals HGSS's plus the owner's new ground (Route 46's dirt pocket and two woods pockets unreached, as there). Owner review (October 25): the river banks read as raised spikes because ground sat at level 0 under every wall; ground and water now take their HGSS heights, so a wall shows a face only toward lower ground and its top is the ground beside it (north-facing slopes stay rock); bridges meet the banks flush, the step walls fall in line with the cascades, the cascades span the river with a bright lip, the diagonal stairs keep their whole cliff, the sign cells are road. Owner review (October 26): the river is walled in rock faces; Surf starts only from a lawn shore at the foot (18-21, 150) and ends at a sand landing below Blackthorn (20-21, 11); decks are bridges over the sea (elevation 15) and the cascades Waterfall cells, so the river is the return route past the ledges; the road round the row 47 ledge's east end is closed; `check3.py` proves ledges one-way and walks the Surf route. Owner review (October 27): the walls on the river's south banks face the water (FRLG's south face and corners turned north, `assemble.north_faces`); side walls are FRLG's side piece whole, face band and rock top (topping them with the road left stripes in the sand); S04 stairs lead down to the landing. Owner review (October 28): the landing has an S04 flight in each level of the bank, (21, 10-12) and (20, 11-13); the shore at the foot is S01-S03; the 60 deck cells over the river carry the deck on the top layer (layer type normal), so a surfer passes under and a walker is drawn over, both checked in mGBA (a warp onto water starts Surf). Audits, headless mGBA (42 captures, mid-crossing included; the harness rewrites the warp row past 127) and Porymap 6.3.1 pass. **Owner accepted and locked it on 2026-10-26** (engine `cc8ecc5324`): edit its native source, never regenerate it. Read `gba/art/route-45/README.md`. Not placed: NPCs, items, hidden items, wild encounters; Route 46 and Dark Cave not built.

## Route 42 (October 25, owner review pending)

Engine branch `claude/route-42` (stacked on `claude/route-44`) has `Route42` (id 51, 96x32) west of Mahogany, from decoded HGSS land_data 82-84 by Route 44's method: G02 east-west gatehouse on HGSS's Ecruteak gate, the four Mt. Mortar mouths (HGSS pixels), S04 stairs, two ponds with water at the rock's foot, T01 woods on regular lattices, G15 tall grass, Blackthorn's FRLG rock, the Cherrygrove painter. Packed onto Mahogany's tilesets (`pack_fixed.py`, now also adding tiles to Mahogany's secondary tile sheet where its vocabulary lacks a quadrant); Mahogany keeps every pixel and gains its west connection, 11 metatiles and 18 tiles no Mahogany cell uses. Adaptations: the east route sign two cells west, the tall grass's last column lawn, Rock Climb drawn as cliff; Mt. Mortar and the gate interior not built (solid), so the middle and west are reached by Surf. Owner review fixes (October 25): the stairs stand on an unbroken one-cell cliff; the Mt. Mortar ledge is cave-floor dirt edge to edge, with that dirt past the rock edges round it; the woods overlap the Ecruteak gate as on the owner-approved Route 36 gate surround, trees behind its top rows and crowns on its foundation, its footprint and both sides solid (new AGENTS.md rule: woods close tight on gates and buildings); HGSS's boulders are FRLG's boulder in the rock ramp, rock levels count every HGSS step (the Mt. Mortar slope had one too few), and the Rock Climb wall is FRLG face with HGSS's pegs. Audits, headless mGBA (35 captures, mid-crossing included) and Porymap 6.3.1 pass. Read `gba/art/route-42/README.md`.

## Route 44 (October 25, owner review pending)

Engine branch `claude/route-44` (stacked on `claude/lake-of-rage`) has `Route44` (id 50, 96x32) east of Mahogany, from decoded HGSS land_data 101-103 by Mahogany's process: T01 woods, G15 tall grass, S01/S03 stairs, P14/P13 signs, Blackthorn's FRLG rock and ledges, the Cherrygrove painter, Route 30's HGSS water inside Route 43's natural bank, and HGSS's own bridge, Ice Path mouth and boulders. Mahogany is locked and HGSS joins the two directly, so `pack_fixed.py` packs Route 44 onto Mahogany's tilesets: Mahogany's primary, a secondary carrying exact copies of what Mahogany's visible edge uses, and the part of Route 44 Mahogany's tilesets draw built from Mahogany's own metatiles. Mahogany keeps every pixel; its only changes are the connection east and two appended metatiles (672-673) no Mahogany cell uses. Crossing swaps the secondary tileset at the start of the step with the old view on screen, so the trailing column counts too (checked in mGBA mid-step). Owner review: the woods were staggered; each woods block now takes one regular 2x2 tree lattice (`elements.tree_footprints`). Audits (0 seam differences either way, 3 material mismatches at the declared pond corner), headless mGBA (35 captures at VRAM parity, seam crossed on all three road rows) and Porymap 6.3.1 pass. Read `gba/art/route-44/README.md`. Not placed: NPCs, items, hidden Elixir, wild encounters; Ice Path not built.

## Lake of Rage (October 24, owner review pending)

Engine branch `claude/lake-of-rage` (stacked on `claude/route-43`) has `LakeOfRage` (id 49, 96x64) from decoded HGSS land_data 89-94 by Route 43's process: T01 woods (non-overlapping roots), P13 signs, Mahogany's accepted house, Blackthorn's FRLG rock, the Cherrygrove painter, Route 30's HGSS water inside Route 43's natural bank (shore noise periodic along each edge for the tile budget), and HGSS's own flooded-tree crowns, shadow blobs and driftwood. HGSS joins it to Route 43 with no gatehouse, so `pack_pair.py` packs both maps with a shared primary (seam strips only use shared tiles, palettes 0-5 and metatiles 0-511) and both maps use the Lake's woods border; Route 43 keeps every pixel and gains its up connection (offset -32). Audits (both maps exact, both seams exact under the other map's tilesets, 0 material mismatches), headless mGBA (29 captures at VRAM parity, the seam walked both ways at both openings) and Porymap 6.3.1 pass. Read `gba/art/lake-of-rage/README.md`. Not placed: NPCs, items, Cut trees, wild encounters; house interiors not built.

## Route 43 (October 24, owner review round 1 fixed)

Engine branch `claude/route-43` (stacked on `claude/mahogany-town`) has `Route43` (id 46, 32x64) and two gatehouses (`Route43Gatehouse` 47, `Route43MahoganyGatehouse` 48 on Emerald's `LAYOUT_BATTLE_FRONTIER_RECEPTION_GATE`), built by Mahogany's accepted process from decoded HGSS land_data 87-88: Cherrygrove painter ground, G15 tall grass, Route 30's HGSS pond water with natural local banks, T01 woods (136 non-overlapping roots; 34 crown-overhang cells open), L11-L13 ledge, P14/P16 signs, G01a toll gate and the top of Mahogany's gatehouse, Blackthorn's FRLG rock terraces; lossless pack (571 tiles, 9 exact banks). Owner review: overlapping trees fixed; tall grass is G15, the whole-cell piece, on every tall-grass cell; pond banks redrawn rough and natural (`assemble.pond`). Both rules added to `AGENTS.md`. Mahogany's gate doorway (12,5)/(13,5) now warps into the Mahogany gatehouse (native-source edit; no Mahogany pixel changed). No map connection: Gen 3 draws a connected map with the current map's tilesets and the two maps have their own pairs. Native and material audits, headless mGBA (32 captures at VRAM parity, gatehouses both ways, ledge, tall grass, signs, save/reload/Continue) and Porymap 6.3.1 pass. Read `gba/art/route-43/README.md`. Not placed: trainers, item ball, Apricorn and Cut trees, wild encounters; Lake of Rage edge unwired.

## Mahogany Town, Blackthorn-style rock (October 24, owner-accepted)

Engine branch `claude/mahogany-town` at `02dc6b15` (draft PR #28 against `apocrypha`) has `MahoganyTown` (ids 43-45 with the Center and its upstairs) rebuilt to `docs/GBA_MAP_RECONSTRUCTION.md`. After the third draft the owner found the rock faces still wrong and named Blackthorn as the reference: rock is now Blackthorn's FRLG terraces (`elements.rock_frlg`), one terrace per HGSS height layer, one face per metatile. Ground is the approved Cherrygrove painter on an 8 px grid from HGSS's flat colours; shared catalog ledges, T01, signs, C06, G01a; local HGSS houses, Gym, towers, antenna tree. Lossless pack (901 tiles, 13 exact banks). Native and material audits, headless mGBA (31 captures at VRAM parity, ledges, barriers, signs, Center, save/reload/Continue) and Porymap 6.3.1 pass. Read `gba/art/mahogany-town/README.md`; findings in `evidence/review3/findings.json`. Doors to unbuilt interiors are solid; no connections. **Owner accepted and locked it on 2026-10-24**: edit its native source, never regenerate it. Map ids collide with Blackthorn's PR #26 (both append 43+).

## Earlier: Mahogany Town, third draft (October 24, rock replaced)

Third draft at engine `8c60a820`: same pipeline with R02/R12 rock courses on HGSS's projected faces.

## Earlier: Mahogany Town, HGSS's own art converted (October 23, rejected)

Engine branch `claude/mahogany-town` (draft PR #28 against `apocrypha`) has `MahoganyTown` (ids 43-45 with the Center and its upstairs) converted from HGSS's own art on its own tileset pair: `gTileset_MahoganyPrimary` (512 tiles) and `gTileset_MahoganyTown` (488 tiles, C06 Center). The owner rejected the first draft (Gen 3 element build: "done from scratch", flat textures, wrong house textures, wrong rock depth). This draft keeps HGSS's ground, cliffs, walls, ledges, trees, houses, Gym, gate, towers, antenna tree and signposts at HGSS's heights; only the Center is C06. Generator `tools/gba/maps/mahogany/convert.py`; read `gba/art/mahogany-town/README.md`. Audit, headless mGBA (31 captures at VRAM parity, save/reload/Continue) and Porymap 6.3.1 round trip pass. Doors to unbuilt interiors are solid; no connections. Owner visual review pending. Map ids collide with Blackthorn's PR #26 (both append 43+).
## Latest: Olivine City, second pass (October 23)

Answers the owner's first review of the element-built Olivine (engine `claude/olivine-city`, now `20fbdb8d`). Objects have no background: everything that stands draws in painter's order by its own pixels, and where two palette families share a tile the art behind goes whole on the bottom layer (`elements.split`), replacing the rule that let a building delete tree, fence and rock pixels (the grass boxes round the Lighthouse's lantern, gaps at the fences). Trees are Cherrygrove's (HGSS's `tree01_re` at 1:1, 32x48), crowns rising over the row behind; rock corners onto lower rock show its top instead of grass; boulders take one terrace; the north-gate flag line, which hangs past the map edge, is left out. To fit, the derived primary has its own sea callback, `InitTilesetAnim_OlivinePrimary`, playing Cherrygrove's sea frames into tiles 1-16 only (Olivine draws no other sea tile), which frees slots 17-92; bank 3 gains the plain greens in two slots no Cherrygrove tile draws. 854 tiles (423/496 secondary), every pixel exact; audit, 41-frame headless run, Porymap round trip and determinism pass; ROM `33d5e5a6`. Read `gba/art/olivine-elements/README.md`; AGENTS.md and the playbook carry the new rules.

## Latest: Olivine City from Gen 3 elements (October 23)

Engine branch `claude/olivine-city` (on `claude/cianwood-city`) adds Olivine as one ordinary 64x64 map, `OlivineCity` (ids 50-53 with the Center, its upstairs and the Mart, `MAPSEC_OLIVINE_CITY`), built by the element method from HGSS's map header 77 (land_data 58-61, zone T26). Codex's three-district screenshot trace (`codex/olivine-city`, maps `JohtoOlivine*`) is untouched; only one Olivine should merge. The town needs 838 tiles, so it runs on `gTileset_OlivinePrimary`, derived from CherrygrovePrimary (its tile 0, 92 animated sea tiles and every tile Olivine draws at their own indices, banks 0, 1, 3 and the animation callback kept; 384 slots and banks 2, 4, 5 learned) plus `gTileset_OlivineCity` (454/496 tiles). Vocabulary: FRLG rock in the HGSS ramp, Cherrygrove grass, sea and path, Slateport's paving in HGSS's cobble blues, pier planks and quay in one harbour-grey ramp, HGSS's own trees, fences, sea rocks, boulders and rock-climb holds; HGSS's buildings at C06's angle (the Gym a civic hall without emblem or sign: no Gym in canon), C06 Center and shared Mart pixel exact. Every pixel exact; audit, 41-frame headless run with zero VRAM mismatches, Porymap round trip and determinism pass. Engine `6314c7da`, local ROM `7164b7aa`. Read `gba/art/olivine-elements/README.md` (45 adaptations, limits). Owner visual review pending; tools in `tools/gba/maps/olivine_elements/`.

## Latest: Cianwood City from Gen 3 elements, second pass (October 23)

Engine PR #27 (`claude/cianwood-city`, on top of `claude/blackthorn-city`) adds Cianwood as one ordinary 32x64 map, `CianwoodCity` (ids 47-49 with the Center and its upstairs), on `gTileset_CherrygrovePrimary` plus one secondary (493/496 tiles, 304/512 metatiles, every pixel exact). Same method as Blackthorn: layout cell for cell from HGSS's decoded heights and permissions; FRLG mountain set in the rock ramp; FRLG ledges south and east; the owner-locked C06 Center pixel exact in banks 8-9. The second pass answers the owner's first review: every building is HGSS's own model and textures rendered at C06's angle (38 degrees, fitted from HGSS's Center model, `evidence/elements/c06-angle.png`), so roofs and doors match the Center; the sea's inner corners curve into the beach; grass meets sand on rounded edges; the beach is Gen 3-style sand with decals; tufts, stones and sea rocks redrawn; after the second review the Gym's roof shells have their own wood ramp and HGSS's two plank seams back. Read `gba/art/cianwood-elements/README.md` ("After the first review", then the vocabulary, 34 adaptations, audit, headless, VRAM-parity and Porymap evidence). Engine `3b3a06c6` (with Blackthorn's C06-angle houses and Gym merged in), local ROM `71ed4263`. Three tiles spare: further art must free tiles first. Gym, Pharmacy, houses, studio and the Cliff Edge Gate are unbuilt (solid). Codex's earlier attempt (engine #25, hub #22) is untouched; both install `CianwoodCity`, so only one engine branch can merge. Owner visual review pending; tools in `tools/gba/maps/cianwood_elements/`.

## Latest: Blackthorn City from Gen 3 elements (October 22)

Engine PR #26 against `apocrypha` now adds Blackthorn as one ordinary 64x64 map, `BlackthornCity` (ids 43-46 with the Center, its upstairs and the Mart), on `gTileset_CherrygrovePrimary` plus one secondary (465/496 tiles, 345/512 metatiles). It replaces the earlier three-section build and its city view. Layout is cell for cell from HGSS's decoded height map and permissions; the art is Gen 3 elements: FRLG's mountain set recoloured to Blackthorn's HGSS ramp as a top-layer overlay (whole inner-corner pieces, over-rock edges for stacked terraces, FRLG ledges joined into the cliffs), Cherrygrove ground and water, Route 30's pond rim carrying the lake's own water, the Gym and houses rendered from HGSS's own models and textures at C06's angle (`hgss_camera.view`), redrawn gate posts and stone, all on the top layer (walk-behind), shared Violet Center and the owner-locked Johto Mart (M01, `e53f3450`) pixel exact. Two other rock treatments were built for comparison (HGSS pieces compressed, over budget; Emerald rock recoloured). Read `gba/art/blackthorn-city/README.md` for the element vocabulary, adaptations, audit, headless, VRAM-parity and Porymap evidence. Engine `64a8b9e8`, local ROM `45b126c7`. Gym, houses, Ice Path, Dragon's Den and Route 45 are unbuilt (solid). Owner visual review pending. Until the owner edits or accepts it, the map is regenerated from `tools/gba/maps/blackthorn/` each round (AGENTS.md, "Converting a Gen 4 map"); after that, edit natively in Porymap.
## Latest: Cianwood native exterior (October 21)

Engine PR #25 against `apocrypha` adds the HGSS-based Cianwood exterior and shared Center. Read `gba/art/cianwood-city/README.md` for exact source/ROM identities, reference adaptations, grids, Porymap exports and headless save/movement evidence. Final source: `4e3b27c1a15ed52a81ee1f28285cf8cebcbf294c`. Existing IDs/maps/art preserved. Other interiors and Route 41/western connections are unwired. Owner visual review remains pending; no CI run was available, so the PR is a draft. Edit native source; do not replay generators over owner changes.
## Latest: Olivine inward corners / extra coastal tier removed — 2026-10-24

Current engine `0e47f9cc35cfe8f3c43764fa43109e092622d3e0`, same branch/draft PR23.
Read `gba/art/olivine-city/evidence/corner-revision/README.md` first. Owner approved
straight-face directions and external corners, requested correction of all inward
corners and removal of the unnecessary lowest coastal grass/rock tier.

Correct native mountain joins are 089 (SW), 074 (SE), 0BF (NE), established from
actual original Emerald Route 111 placements. Fifteen retained inward bends were
replaced. Removed 69 coastal cells (20 formerly open), with native ocean directly
beneath the remaining wall. The retained straight/convex rock pixels and all
pixels outside 127 recorded edit cells remain unchanged. No palette or renderer
changes. Native additions preserve old entries/IDs: 243 catalog entries/481 stored
glyphs; 225 active metatiles/468 viewport glyphs, peak 268/1008.

All 13 actual Porymap views, 2,057 open cells /8,228 movement attempts, 2,057 pixel-exact
BG/sprite comparisons, save/reload/Continue, prior Olivine/Goldenrod saves and
7,459 protected previous native files pass. Updated 2:04 recorded walk. Local build;
no hosted CI or second compilation claimed. Stairs remain removed; city/pier has
1,076 ordinary reachable cells and six separately qualified terrace components.

`corner_revision.py` is guarded to a clean df08620e and records this additive
installation; never replay over newer edits. Current direction model is in
`elevation.py`; historical first installer uses frozen `foundation_elevation.py`.
Current engine files remain authoritative. Next: owner review, then only requested
local changes. Preserve the approved faces/external corners; do not add stairs,
objects, services or route connections unless requested.

## Historical: Olivine native terrain foundation / directional cliffs — 2026-10-21

Current engine `df08620e053e1a437557370399cac39667bbd2a4`, same branch/draft PR23.
Read `gba/art/olivine-city/evidence/base-terrain/README.md` first. The owner removed
all trees, buildings, fences, flags, parasols, boats and stairs, then corrected
the cliff methodology: derive levels from HGSS and use matching directional
Gen 3 faces/corners. Generated concept contours and undirected border textures
are superseded. Original HGSS overview is the geometry authority; relative
height interpretation and 16px adaptations are explicit, not extracted DS data.

Actual native terrain has 220 reusable metatiles /471 glyphs, 351 directional
cliff cells, 3,510 native cells, zero stairs/foreground objects. All 2,077 open
cells /8,308 directional attempts pass, with pixel-exact backgrounds/sprite
composites. The 1,090-cell city/pier component is ordinary reachable; stairless
terraces require separate test placements. There is a 2:04 continuous city walk.
Save/reload/Continue, prior Olivine/Goldenrod saves, Porymap, local build and
7,459 protected native files pass. Native atlas peak 268/1008. No hosted CI claim.

Opening the cleared ground exposed a T-junction incoming-map bug: inclusive end
selected the preceding section one row out of bounds. Olivine alone now uses
exclusive end bounds. Its native camera border also continues each terrain
course. Preserve those corrections and the previous stripe-release renderer fix.

Engine map/tileset files are current editing authority. `elevation.py` records
relative planes and directional donors; `base_terrain.py` is guarded baseline
installation provenance, not a replay tool over current native edits. Old
features/building metadata and earlier runtime/overlay proof are historical.
Next: owner review of this base; apply requested local fixes without reintroducing
objects or stairs. Do not merge, add services/routes, or expand the design.

## Latest: full Olivine collision and foreground audit — 2026-10-20

Owner authorized redesigned flags and every-tile collision/overlay inspection.
Engine `c1363f3f147e4b61028da9f8a86f9ababda10280`, same branch/draft PR23.
Read `gba/art/olivine-city/evidence/interaction-audit/README.md` for the current
map, 4:19 continuous recording, clean cutouts and full cell/physical ledger.
All three strings use new maritime bunting; all three parasols have transparent
cloth overlays and solid tables. Building floors, fences, posts, signs, terrace
trunks and ramp guards have explicit footprints; 182 collision cells corrected.
HGSS terrain and shared architecture remain, with local receiving repairs.

All 877 open cells /3,508 directional attempts pass; 868 ordinary reachable and
nine separately qualified decorative west pavement cells. 877 standing BG and
actual sprite-layer comparisons have zero errors, including semitransparent OBJ
shadows. Another1,012 mid-scroll samples are pixel exact. A real scrolling cache
overflow was caught and fixed by releasing the complete outgoing stripe before
allocating replacements; final peak1,005/1,008. Local build, actual Porymap,
save/reload/Continue, prior Olivine/Goldenrod saves and clean source/atlas guards
pass. 47 generated native/atlas files reproduce exactly. No second clean build
or hosted CI success claimed; previous7,459 native files unchanged.

`city_interactions.py` requires clean engine dc3c5bf1 and hub c82106e source
layers; never rerun on current art. Exterior services/interiors/routes remain
unwired; owner visual review remains pending. Preserve the independent remote
Olivine/Ecruteak branch. Earlier flag passes below are historical.

## Historical: flag alpha backgrounds corrected — 2026-10-20

Owner found that the prior foreground masks still contained grass/pavement.
Current engine `dc3c5bf1fe54365b65e2839b01d50fcd7f6a4e41` fixes the actual alpha, restores local receiving
street/lawn and preserves post heads/shafts exactly. Read
`gba/art/olivine-city/evidence/flag-alpha-cleanup/README.md`.1,367 terrain pixels
removed from masks;1,769 cloth/rope pixels retained. No collision/elevation,
palette, map ID or renderer code changes. Two local native sections edited.

The updated2:41 continuous recording adds direct passes beneath both orange
emblems. Four real sprite poses verify both retained flags and visible player
pixels through removed backing. Checkerboard cutouts and post preservation
proofs are included. Full Porymap/native,134 BG capture, save/reload/Continue,
previous Olivine/Goldenrod saves, clean source/atlas guards and guarded native
reproduction pass. Peak959/1,008 slots. No hosted CI or second clean compilation
claimed. Owner may still provide diagram-based art cleanup; do not expand scope.

Earlier flag-layering proofs are historical: they did not detect bad alpha.
`refine_flag_alpha.py` is an isolated83936f1b baseline patch, not a current editor.

## Historical first layering pass — alpha was incomplete — 2026-10-20

Owner authorized the repair after the recorded review. Current engine `83936f1b20920137a816535dd900e7429928a79f`
on the same branch/PR23. Read `gba/art/olivine-city/evidence/flag-underpasses/README.md`.
Both hanging flag spans now use exact transparent cloth/rope masks on the native
split foreground layer. No collision, elevation, palette, geography or renderer
code changes. Town composite stays pixel-identical; source background remains
below the foreground mask. Atlas generation omits only fully hidden background
quadrants (all64 foreground pixels opaque), preserving ordinary native source.
Peak cache999/1,008 slots. Guarded `flags.py` is an86b1e47e-baseline provenance edit,
not a current-map editor. Do not replay it over newer source.

Same2:32 recorded route now passes under both flag strings, both directions.
Physical barriers still block. Exact real-sprite occlusion checks pass for both
spans; player pixels remain visible outside the masks. Full Porymap/native parity,
134 BG frames, save/reload/Continue and previous Olivine/Goldenrod saves pass.
New video and before/after GIF are preserved beside the unchanged old recording.
No second clean compilation or hosted CI success claimed. Owner may provide an
annotated diagram for further art cleanup; do not expand this fix's scope.

## Historical before-repair review: recorded Olivine walk — 2026-10-20

Owner requested a recorded collision/layering review before sending annotated art
corrections. `gba/art/olivine-city/evidence/walking-tour/` contains a continuous
2:32 real mGBA recording, flag preview, input/coordinate logs and timestamps.
Current engine/ROM remain unchanged from the receiving-context pass below.
Both flag spans permit movement but the player draws OVER the flags. Foreground
mask/layer repair remains outstanding; do not claim underpass occlusion works.
The west support, fences, lamp and waterfront barriers block as expected.
Owner may provide an annotated diagram next. Preserve this before-repair recording.

## Latest: Olivine HGSS receiving-context repair — 2026-10-20

The owner clarified the desired middle ground: keep Goldenrod's HGSS terrain
character and the polished Olivine buildings; completely remove superseded
objects and rebuild all hidden fences/ground before fitting replacements.
The independent generic terrain pass below was rejected. AGENTS and the city
playbook now reflect the clarification. Do not return to generic wholesale
terrain replacement or unresolved prefab stamping.

Current engine `86b1e47e0305596bb76fd1a1ff94f3b47947e47d`, branch
`codex/olivine-goldenrod-playbook-20261019`, draft PR23. Read
`gba/art/olivine-city/evidence/middle-ground/README.md`. The current native map
retains repaired HGSS terrain, groves and shoreline with polished transparent
architecture. No144-tree layout. Full old contact shadows and small support/
window remnants were removed. Hidden west-house/service/Gym/quay fences are
complete before placement. The Mart shifts5px right to clear the original lamp;
only two lamp collision cells change from81697. Native table padding fixes
neighbor attribute lookups during section crossings; mirrored atlas sharing
preserves every decoded native quadrant. Section IDs/topology stay fixed.

Local ROM build, actual Porymap3510-cell parity, all approaches, continuous
walking/barriers, SaveMapView/cold reload/title Continue, prior Olivine and
Goldenrod saves pass.134 BG captures /5,145,600 pixels have zero errors. Four
walking clips and source/clean-ground/final contexts are published. Clean source
and both atlas guards pass; guarded native reproduction hashes agree. Previous
7459 native files remain unchanged. No second clean compilation or hosted CI
success claimed. ROM SHA256 `d5aa20b933f2040c7bd3b52a576fa3ec76234b150dcb99eb4f3c729ef170eb97`.

Owner visual acceptance remains pending. Exterior only; services/interiors/ferry/
routes remain unwired. Preserve the independent remote Olivine/Ecruteak branch.
Never replay old author/rebuild tools over current source. `middle_ground.py`
is an isolated clean81697-baseline provenance edit, not a general current editor.

## Historical rejected generic-terrain pass: Olivine independent-asset reconstruction — 2026-10-20

The owner rejected the overview-based first pass as prefabs pasted over the
original map. They authorized reconstruction from individual assets. Read
`gba/art/olivine-city/evidence/rebuild/README.md` and the owner correction in
`docs/GBA_CITY_BUILDING_PLAYBOOK.md`. AGENTS now explicitly disallows treating
full-overview palette conversion as a completed city-art reconstruction.

Current engine `81697bbe0f9582ca30567604c748f22d0166a458`, same distinct branch
`codex/olivine-goldenrod-playbook-20261019`, draft PR23. All architecture except
canonical service prefabs is newly prepared standalone art. Terrain and props
are independently drawn modules; no overview raster is sampled by the assembler.
All original conifers are replaced with144 complete shared trees. Blue glass,
cliff caps/faces, fan paving, yellow/blue flags, prop spacing, forest/roof palette
overlap, source festival-gate opening and upper stair joins received local review.

Same section IDs/dimensions, previous native cities intact. Twenty-four cells
repair the rejected trace's cliff/railing bypasses, stair shoulders and moved
lamp/sign footprints. Elevation and save schema are unchanged. Source-cache
restoration and queued static tile DMA on fast Return/Continue are bypassed only
for the static Olivine exterior; player state remains intact.

Local build, actual Porymap parity over3510 cells, all building approaches,
continuous walking/barriers, ordinary view-snapshot save/cold reload/Continue,
old Olivine save with new physical lamp check, old Goldenrod save and exact
Goldenrod return scenery pass.134 BG views /5,145,600 pixels have zero errors;
there are four walking clips. Clean source hash/atlas guards and guarded art
reproduction over340 native/derived files pass. No second clean compilation or
hosted CI success claimed. ROM20f7acf35a45e6dd611cc172b352369d49db5dd481cd0d902a5b6cf88cae1a77.

Owner visual acceptance is pending. Exterior only; no services/interiors/ferry
operation/routes. The pre-existing remote Olivine/Ecruteak branch remains
preserved and requires reconciliation before merging. Never replay `author.py`;
it is rejected historical provenance. `rebuild.py` is a guarded c996146b/8fb82f73
baseline patch only, not an editor for current native work.

## Latest: city playbook and separate Olivine review pass — 2026-10-19

The owner accepted Goldenrod's carnival result and requested a full retrospective
as the template for every city, then an Olivine pass. Read
[GBA_CITY_BUILDING_PLAYBOOK.md](GBA_CITY_BUILDING_PLAYBOOK.md), now linked from
AGENTS, the context index and reconstruction workflow. It covers initial HGSS
registration, native hardware/layers, all building/tree/equipment revisions,
transparent Center receiving-context diagnosis, concept iterations, carnival
modules, owner constraints and independent validation.

Olivine exterior evidence: `gba/art/olivine-city/README.md`. This work is on
`codex/olivine-goldenrod-playbook-20261019` in both repos. Engine source
`c996146b286add8b16f434346a4eed376e6c2b6e`,
[draft PR #23](https://github.com/Davisfox5/pokeemerald-expansion/pull/23), stacked
on Goldenrod `eb63c24c`. Thirteen new native sections append map IDs63–75.
All prior native maps/layout IDs remain exact relative to that baseline.

Important: publication discovered a PRE-EXISTING remote `codex/olivine-city`
branch, head `506860f6`, containing later Ecruteak/Olivine work. It was preserved
unchanged. The local pass was published under the distinct name above. Do not
merge or replay either onto the other without reconciling geography, IDs, engine
adapters and owner review history. This pass does not supersede that work.
PR22 was an accidental branch-target mismatch, closed without a merge.

The Olivine pass retains HGSS geography, canonical transparent Center/Mart,
126 complete shared trees plus isolated original cliff-pocket trees, coherent
native material palettes, nine building context comparisons, actual Porymap
parity over3,510 cells and118 exact gameplay BG views (4,531,200 pixels).
Continuous walking found a private-metatile/diagonal-void overlay bug; only
Olivine camera transitions skip stale `MoveMapViewToBackup` after InitMap.
Goldenrod transition behavior is preserved. Production build, movement/barriers,
ordinary save/cold reload/Continue, prior Goldenrod save, exact Goldenrod return
scenery, four walking clips and independent clean-source hash/atlas checks pass.
ROM `48e52dffd193ed7619a428c3ecc5ec4da5a84121f9f52486ecdc5374de1ce1b0`.
Fresh worktree source equality is verified; no separate fresh compilation claimed.
Hosted Actions remains disabled. Owner visual review of this pass is pending.
No interiors, services, NPCs, operational ferry or route exits are implemented.
Native maps are authoritative; never replay first-authoring helpers over them.

## Latest: Goldenrod carnival boardwalk — 2026-10-19

Owner approved the Coney Island-style map concept and authorized native building.
Read `gba/art/goldenrod-city/evidence/boardwalk/README.md`. Engine source is
`eb63c24cb7e28c7de1eddd7db0b693a6510b29d4` on `codex/goldenrod-city`,
[draft PR #20](https://github.com/Davisfox5/pokeemerald-expansion/pull/20),
based on pending Azalea `d8223066`. The area delta remains 525 files; this update
changes 59 Goldenrod native/script/derived files. Previous areas and stable IDs
remain intact. Do not replay guarded one-shot authors over current native maps.

Built: timber carnival pier northwest of the black-roofed station annex, complete
Ferris wheel, three stalls, continuous two-cell gangway, railings/piles/lamps,
station departures/kiosk, broadcast sign/bench and structurally joined planting
beds. No bikes or Department Store enlargement. The rear aisle is deep enough
for a full-wheel view at normal game zoom. Native map extent and twelve sections
are unchanged. Four unused foliage-palette entries are extended; all existing
used colors, 49 tree contexts, canonical Center and Radio equipment are unchanged.

Scenery/traversal pass only: six readable attraction/counter descriptions, static
wheel, no ride operation, vendors, trading or train service. Local build, Porymap
parity over 4,704 cells, independent traversal, actual walking/barriers/messages,
ordinary save/cold reload/Continue, previous-build proof-save load, 91 exact BG
comparisons and separate-worktree native/atlas reproduction pass. Buffered views
use at most 904 of 1,008 slots. Fresh-checkout hashes pass; source/ROM identities and
five walking clips are retained. Latest visual acceptance remains with the owner.

`boardwalk.py` expects clean engine `fdaf387b` plus immutable hub `bcfb58b5` metadata;
use a separate baseline worktree for reproduction. `boardwalk_art.py --reproduce`
checks master hashes first. Future Porymap edits require only `stream.py` adapter
regeneration. Preserve prior refinements and saves. GitHub Actions is disabled;
hosted CI is blocked. Broader interiors/services/route/campaign work remains
unwired. No original owner save was provided or modified. Source checkouts remain
`/workspace/apocrypha-src` and `/workspace/pokemon-apocrypha`.
## Latest: Route33 exposed rock/depth review; trees intentionally removed

Engine `codex/route33-hgss` at `74e91ff1ea5fa45637ec0d798f0226ced284fcb1`, draft PR10.
Read `gba/art/route33-hgss/README.md` and the current tree-free reference comparison.
The owner rejected6e4d438b and explicitly requested removal of trees while fixing
rock depth/levels with the completed other-thread catalog. All88 large trees and
both Apricorns plus border repetitions are absent. Collision remains reserved;
this is a tree-free review build, not a claim that open lawn is traversable.
New source: ddafe9de common R02 COMPLETE tiles, superseding separate rim pieces.
156 whole master placements; preserve24px mountain profiles via8px local bevels
fitted to shared stone ramp plus16px unmodified wall bodies. Northern three fronts
and southeast two-level formation exposed; no height flattening or scaling.
Actual Porymap equality, exact nine-file native reproduction,27 headless observations
and copied6e4d ordinary-save compatibility pass. No native collision, elevation,
attributes or warp changes. Four foliage-rim pixels removed from boulder silhouettes.
Native source and source/terrain-depth layers are current; old shared/marked repair
images/tools are rejected history. Owner visual acceptance and CI remain pending.

## Latest: Route 29 rebuilt from HGSS slices as a Porymap tileset (proposal)

First map done the shared-source way: the HGSS Route 29 vocabulary (tall grass,
ledges, gate, Apricorn tree, flowers, light lawn, sign) sliced at 16 px into one
secondary tileset `apoc_route29` (332 tiles, 161 metatiles), the layout laid out
from the HGSS cell plan over the town's own lawn, path and forest, blossom trees
fading in from Cherrygrove, and the accepted sea ridge and seam carried over
verbatim. Branch `claude/route29-hgss-slices` on the expansion fork, PR against
`apocrypha`. Read `gba/art/apoc-route29/README.md`. Not walked in an emulator and
not opened in Porymap here. Next: owner visual review; if accepted, Codex's
Route 29 generators retire in favour of editing this layout in Porymap.

## Latest: shared map source branch on the expansion fork

The current accepted Johto source (`gba/johto-synthesis.patch`, all 437 files)
now lives as Git history on `Davisfox5/pokeemerald-expansion` branch `apocrypha`,
reconstructed from public patches on upstream `e8bd1cd7` plus
`gba/cherrygrove-baseline.patch` (the public equivalent of private base
`f09ec1de`). Verified against the committed source manifest byte for byte.
A GitHub Actions build runs on every push and PR there and is green on `373e460`. Production roster and
mechanics are merged in (five files taken from the production tree); Poryscript
3.6.1 is wired into the build. `main` is the integration branch again.
Read `docs/GBA_SHARED_SOURCE.md` for setup, tool versions (Porymap 6.3.1,
Poryscript 3.6.1, Porytiles, porygon), lanes and rules. Next:
move Codex's install step onto the branch.

## Latest: standard Emerald Route 31 rock and stairs

Owner requested standard Emerald tiles across the central Route 31 section.
The divider, southern rim, nearby jump ledges and both crossings now use
original Emerald pixels/colors in route-specific bank 8. Rock IDs 0x075,
0x07c, 0x076 and 0x087 supply directional faces and the junction. Mossdeep
0x0af/0x0cf supplies gray stairs, unchanged north/south and quarter-turned
for east/west. Original lawn is transparent over local ground; no rescaling.
Route 30's adjoining northern rock strip and seam stairs match. Dark Cave and other maps are preserved.

All map collision, behavior and ground-cell arrays match 522b72e. Twenty-two
packed-tile samples match the original donor pixels/colors. Background tests
pass: 267 Route 31 boundary/surf probes (25 surf), ordinary travel/crossings,
doors, cave sign/warps, 1200 grass steps, save/reload/Continue, and 512 water
frames/eight states with static terrain unchanged. Probe count changed through
metatile deduplication; geometry did not. Route 31 uses 911/1008 scenery slots.
ROM: `541b8e68ccc4f6443accc757d6e1fec77e4c8ec971cef0e26244a5c840244e49`.

See gba/art/johto-synthesis/README.md, evidence/divider-review.png,
emerald-rock-pixels.json and emerald-rock-baseline.json. Source is preserved
in gba/johto-synthesis.patch. Native screenshots were inspected; no desktop
emulator was launched and no Porymap UI reload/save is claimed.
Next: owner visual review.

## Latest: Cherrygrove rock and verified Emerald cliff stairs

Owner requested existing Cherrygrove rock on the Route 31 ledges and suitable
Emerald stairs. The central divider and southern rim now reuse C/cliff.idx.png
and Cherrygrove bank 2: a complete 32px course, with the town contact edge, turned
90 degrees for the side face. Actual Emerald general 0x0af/0x0cf stone stairs
were verified in MossdeepCity_Layout (x63..65/y18..19 and x25..26/y24..25).
Native five-value shading is recolored to the warm town rock ladder; edge tiles
are mirrored at the opposite boundary. Crossing is 32x32, southern stair is
48x32 and continues identically into Route 30. No artwork is rescaled.
Route 114 0x293 was initially investigated but rejected after inspecting its
original map: it is bridge decking, not stairs. It is not the final donor.

All solid, behavior and ground arrays match 405a2a7 exactly. Pond placement,
cliff extent, cave/sign, thirteen complete adjacent trees and crossing geometry
are retained. Other map pixels remain unchanged except the Route 30 seam stairs.
Native screenshots inspected; 270 Route 31 boundary/surf checks (28 surf),
ordinary crossing/travel/doors/stairs, 1200 grass steps, save/reload/Continue,
cave sign/warps and 512 animated-water frames/eight states pass. Static VRAM
unchanged. Source patch reproduces 437 files and validates 108 warp references.
Route 31 uses 929/1008 scenery slots, excluding the reserved 16 door slots.
ROM: `63d1a753a03c782de1192dfad6cf115f0a29d875befc453a32fb15d0381f2b5e`.

See `gba/art/johto-synthesis/evidence/divider-review.png`, full route31.png,
town-rock-baseline.json and terrain-provenance.json. No desktop emulator was
launched; Porymap UI reload/save was not performed. Next: owner visual review.

## Latest: Route 31 pond, east-facing divider and aligned steps

Owner rejected the narrow central cliff, its overlaps with southern trees,
short northern extent, diagonal stair fragments and pond against the path.
The divider now uses the complete 32px HGSS face, with high ground west and
exposed face east, from map row 3 to the southern rim. The existing HGSS wood
columns are rectified onto a 2x2 crossing at x33..34/y16..17. Trees are placed
after reserving the two cliff columns; 13 adjacent complete trees are checked.
The pond moves north 16px to rows 6..14, leaving lawn at row 15 above the path.
Water behavior and collision follow the moved shoreline. Dark Cave is unchanged.

ROM: `5f33193a5296f9e8f18d5d6a4d5094d38b09371f67137a49e17e2858cea9820c`.
Native background screenshots inspected. 268 Route 31 boundary/surf checks
(26 surf) pass, plus east/west crossing, north/south wall blocking, water edge,
all ordinary travel/doors/stairs, 1200 grass steps, save/reload/Continue, cave sign
and entry/return, 512 water frames/eight states with static VRAM unchanged.
Source patch reproduces 437 files and 108 warp references. Route 31 now uses
942/1008 scenery slots. Geometry and pixels outside the explicit correction
scope match `5d50fbb`; other map images are unchanged. See divider-baseline.json,
divider-structure.json, divider-review.png and the full route31.png in
`gba/art/johto-synthesis/evidence/`. No desktop emulator launched; Porymap UI
reload/save was not performed. Next: owner review of the revised divider.

## Latest: aligned Dark Cave base, shaded entrance and relocated sign

The current revision aligns the lowest HGSS rock course at native y=215, fills
its transparency holes and the grass notch right of the entrance, and shades
local dirt into the retained arch. The sign is a freestanding prop at (51,14),
with its original text and matching collision. Its old wall position is repaired.
Cave warp (52,13) and all other geometry are unchanged against `6ce0635`.
All other map images and door animations remain identical. Three complete tree
crowns use 36 rock-backed quadrants; Route 31 now uses 966/1008 scenery slots.

ROM: `42c463400d208970a578d8e378b8446cefbb84daa30ed2fa3c92f4daef8b86c8`.
Fresh background proof passes 304 Route 31 boundary/surf cases (26 surf),
ordinary travel/doors/stairs, cave sign interaction and entry/return, 1200 grass
steps, save/cold reload/Continue, and 512 water frames with eight states and
unchanged static VRAM. Portable patch reproduces 437 source files and validates
108 warp references. No desktop emulator was launched. Porymap was not rechecked;
a fresh editor reload/save is not claimed. Native screenshots were inspected.

Initial ordinary tests failed at lab return because injected position polling
interrupted the warp callback. Direct emulator-memory position reads resolve it;
the final full suite passes. No game warp code was changed for that harness fix.
See `gba/art/johto-synthesis/README.md`, `evidence/cave-review.png` and
`evidence/route31-cave-sign-runtime.png`. Next: owner visual review.

## Latest: Dark Cave rock/trees and continuous dirt entrance

Owner requested smoother cliff feet, rock behind the foreground treetops, and
one dirt material extending into Dark Cave's black opening. Implemented in the
existing `johto_synthesis` generator, native tiles, standalone patch and review ROM.
The three crowns now use real rock lower tiles / transparent tree upper tiles;
24 backing quadrants and all crown pixels are checked. The exposed cliff foot
is rounded at native pixels. Imported threshold/ground residue is removed, and
Cherrygrove dirt is drawn continuously beneath the arch. See `cave-review.png`
and `cave-structure.json` in `gba/art/johto-synthesis/evidence/`.

All collision/behavior/ground-cell hashes remain unchanged from `74b13f5`.
Other generated maps and approved Cherrygrove are pixel-identical. Warp (52,13)
is unchanged. Source reproduces all 437 files; 108 warp references still resolve.
Route 31 uses 1008/1008 scenery slots; future additions require further reuse.
This is not an engine blocker. Door-animation slots 1008..1023 remain reserved.

Final ROM SHA256: `765af2ae61fe006c6550a959b0e40d2bd444552a601a593fd8acf7f2bc9ca0ba`.
Fresh background travel/doors/stairs, 1200 grass steps and save/cold reload/Continue
pass. All 302 Route 31 boundary/surf cases (26 surf) pass; this latest boundary
rerun is deliberately map-scoped, not a new all-map run. The other maps' geometry
and images are checked unchanged. Water: 512 frames, eight states, static VRAM
unchanged. Native cave entry/return and the extra crown camera were inspected.
Porymap is still blocked by the locked Mac; no UI refresh/save is claimed.
No desktop emulator was launched. Next: owner review of the cave revision.

## Latest: Emerald ledges, blade grass and terrain transitions

The owner accepted the general route build and requested cleaner tall-grass and
rock transitions, more readable grass texture, and actual Emerald ledges.
`gba/art/johto-synthesis/README.md` remains the current package. New native donor
adapter: `tools/gba/maps/johto_synthesis/terrain.py`; source hashes and metatile IDs
are in `terrain-provenance.json`. Emerald blade silhouettes replace the noisy
HGSS egrass material; native ledge foregrounds retain rounded caps and corners,
recolored for Johto. Local approved ground shows through transparent outlines.
HGSS cliff feet are restored below the old crop, exterior tree/ground residue is
removed, and rock shadows use warm colors. The Route 30 bridge outline preserves
its wooden planks; an over-aggressive intermediate mask was rejected in runtime
review and corrected before final evidence.

All five generated maps retain exact prior solid/behavior/ground-cell hashes
against `1016f4a6`; see `evidence/terrain-geometry.json`. Approved Cherrygrove remains
pixel-identical. Static checks preserve 95 one-way ledges, five forbidden regions,
the mandatory bridge/grass crossings, both lower stairs and every door. There are
251 identical connected-window metatiles. Route 31 uses 989/1008 scenery slots;
the unchanged town still uses 998. Door animation slots remain reserved.
The standalone patch reproduces all 437 changed source files, with 108 valid warp
references across 43 maps. No ROM or save is tracked.

Final ROM: `4c9219bc7f4a52637947bb63096ef9c5133a62e7217c277c6eddaecc19e1383e`.
Fresh ordinary travel/doors/stairs, 1200 grass steps, save/cold reload/Continue
pass. All 1,664 independent boundary/surf cases (including 98 surf cases) pass.
The 512-frame water test shows eight states with static terrain VRAM unchanged.
Before/after captures are in `evidence/terrain-review.png`; both columns use
actual background emulator captures at the same camera positions.
Porymap remains unavailable because the Mac is locked. No desktop emulator was
launched. Next: owner visual review of this terrain revision; accepted route
geometry, architecture and the original lab remain unchanged.

## Latest: connected Johto routes and New Bark; HGSS barrier revision

The owner requested the approved Cherrygrove synthesis across Routes 29/30/31
and New Bark, then specifically corrected rock faces, Dark Cave, route widths,
gaps, windmill placement and jump ledges. See `gba/art/johto-synthesis/README.md`
and its native map/runtime evidence. Generator: `tools/gba/maps/johto_synthesis/`.
Isolated engine: `tools/vendor/gba/johto-synthesis-work`; standalone patch:
`gba/johto-synthesis.patch`, base `f09ec1de2e6754e9f9a8e02281d3d773efcfa65e`.
Do not stack it on the Cherrygrove patch. Main `game/` and main checkout are untouched.

Whole approved houses/trees, HGSS ground/tall grass and animated water are reused.
The accepted original laboratory and southern housing remain. Actual HGSS low
ledges, oriented cliffs, stairs, plateau bridge and Dark Cave arch replace the
bad compressed/rotated rock. The northern Route 30 divider and eastern approach
are restored. Both southern stair flights and the lower ledge survive: Route 30
now appends the approved town connector instead of overwriting twelve core rows.
Windmills are on grass with pole-base collision; the cave apron meets its threshold.

Static checks protect five unavailable areas, the mandatory Route 31 bridge,
Route 30 encounter passage, two lower stair flights and 95 one-way ledge cells.
258 connected-window metatiles resolve identically. Approved Cherrygrove pixels
are unchanged. Worst new map uses 1005/1008 scenery slots, with door animation
slots 1008..1023 reserved. The patch reproduces all 437 files in a fresh checkout;
all 108 warp references across 43 maps resolve. Existing map IDs are stable;
old regional preview stubs are preserved as appended IDs 41/42.

Final ROM SHA256: `00aa8eae76902bbcd028ba8b96db48b2f351ace1b2aac3bd3f0e223420d57bb2`.
Native ordinary travel, doors, stairs, 1200 grass steps, save/cold reload/Continue
pass. All 1665 independent boundary/surf cases pass, including 99 surf cases. The
512-frame water proof shows eight animation states with static VRAM unchanged;
all runtime evidence matches the final ROM hash.
No desktop emulator was launched. Porymap access was blocked by the locked Mac;
a fresh Porymap UI reload/save is not verified. Campaign scenes, furnishings,
NPCs and full Violet City are not completed by this isolated map revision.
Next: owner visual review, with the lab and approved Cherrygrove art preserved.

## Latest: Center door, dock path and tighter building collision

The owner requested a centered Pokemon Center entrance, dirt straight to the
dock, and closer building collisions. Center facade moved six pixels within its
native canvas; its glass leaf and animation are centered on the unchanged warp
at (61,9). Dirt replaces the two-cell sand strip at x38..39, y18..19; shoreline,
water and dock collision are unchanged.

Collision now uses explicit wall rectangles. One rear row and narrow side eaves
are walkable and use native BG1 occlusion, so the player can stand closer and
partly behind roofs. A deeper first attempt hid the player and was rejected
before final verification. This follows the stated classic-overlap interpretation;
the optional clarification question received no answer during implementation.
All seven building wall approaches were visually reviewed in the background ROM.

Fresh final proof: 3,256 movement cases, 49 exact travel cases, 481 focused
land/surf probes, 21 wall approaches plus two view captures, ordinary save/Continue
and static-VRAM/water-animation protection all pass. 926 connected walking cells;
998/1008 scenery tiles and 596 metatiles. All 285 reproduced engine source files
match except allowed palette line endings. ROM SHA256 starts 9a6efde5c87a5c98.
Visible door anchors and event records are unchanged from 80da530. Both approach
map renders remain byte-identical. Main checkout and production game/ are untouched.

See `gba/art/cherrygrove-synthesis/README.md`, `door-dock-collision-review.png`,
`building-collision-review.png` and `center-door.gif`. New focused capture tooling:
`verify_geometry.py OUTPUT_DIRECTORY TOOLCHAIN_DIRECTORY`. Existing full
verification scripts remain available. No desktop emulator was launched; final
Porymap UI reload remains unverified. Next: owner review of this revision.

## October 11 Cherrygrove access and collision audit

The owner accepted the current artwork and requested verification of paths,
doors, warp points and collisions. Fixed three walkable tree tiles at x45,
y14..16; moved the Unova resident's stroll one cell west, clear of the garden
house; redirected both exits of the obsolete transplant interior to the harbor
house landing. Visible door anchors, warp IDs, all artwork and other towns are
unchanged. The inactive old warp slot stays forest-blocked and has no incoming
map references. Corrections are reproducible in `build.py` and `events.py`.

Fresh native proof: 3,056 position-specific movement checks, 49 exact travel
cases, 452 focused land/surf probes, water animation/static-VRAM protection,
ordinary save, cold reload and title Continue all pass. The 49 cases cover all
seven buildings (both exit tiles), bedroom/Center stairs, every lane across both
town connections, five onward preview links and safe exits from the old room.
875 outdoor walking cells are connected. All visible doors remain reachable with
NPC ranges treated as occupied. The 285-file source patch reproduces exactly,
except permitted palette line endings. ROM SHA256 starts a4aa570a60177299.

See `gba/art/cherrygrove-synthesis/README.md`, `evidence/access-runtime.json`,
`collision-overlay.png` and `door-access-review.png`. Playable package remains
`tools/vendor/gba/Cherrygrove-synthesis-preview`. This is isolated map validation;
Chapter 1 scenes/campaign and a final Porymap UI refresh are not newly qualified.
No desktop emulator was launched. Next: owner playtest/review of this map.

## October 11 Cherrygrove canopy and terrain borders

The owner accepted the HGSS crops and requested repair of the upper-right canopy
and rough terrain joins. Current source adds 42 missing canopy pixels using the
same HGSS tree's opposite shoulder; trunk and all previous opaque pixels are intact.
Terrain joins use HGSS edge strips with rounded native-cell transitions. Ground
interiors are verified against the installed atlas after palette conversion.
See `gba/art/cherrygrove-synthesis/README.md`, the tree before/after and terrain
source comparison. Layout collision and events remain unchanged. Six scenery
slots remain available (1002/1008 used, plus 16 dedicated door slots).
Fresh build, 451 movement probes, seven door pairs, two route round trips, water
animation protection and ordinary save/Continue pass. The 284-file reproduced
source matches. ROM SHA256 begins b8ccadb076bd3ad4.
The older Porymap screenshot is historical; use fresh native/runtime evidence.

## October 10 HGSS tree and texture correction

The owner rejected the invented trunks and ground motifs in `9cc4857`. They are
removed. Current trees include the short trunk and shadow cropped from the HGSS
map; grass, path and sand repeat literal HGSS source patches. Crop coordinates,
reference hash and native palette/size adaptation are recorded in
`gba/art/cherrygrove-synthesis/references/HGSS-direct/provenance.json`.
Fresh build and 372 movement probes pass, with seven building round trips, two
route round trips, water-animation protection, ordinary save and title Continue.
All 284 reproduced source files match. Read the synthesis README for evidence.
Keep buildings, original door
anchors, terrain collision, pink tree placement and accepted New Bark lab intact.
The final Porymap refresh remains unverified; native rendering and background
emulator evidence are the current visual proof.

## October 10 Cherrygrove detail refinement

Latest isolated revision addresses the owner's shoreline, missing trunks, sparse
pink trees, flat ground textures, chopped building edges and southeast forest gap.
Read `gba/art/cherrygrove-synthesis/README.md`. The original B/C/E bundles remain
frozen; `refine.py` and `refined/` preserve the traced HGSS silhouettes and native
asset repairs. New tree footprints are explicit, with NPC lanes and door anchors
preserved. Fresh build, 366 movement probes, seven door pairs, two route round
trips, animated-water protection and ordinary save/Continue pass. The 284-file
source reproduction matches. Keep the accepted New Bark laboratory unchanged.

Final Porymap visual reload remains unverified (disabled File commands/no returned
screenshot). Use the decoded native overview and fresh background emulator proof
for this revision. Do not claim the older Porymap screenshot proves this revision.

## October 10 Cherrygrove B/C/E synthesis

The owner selected B's houses/roof colors, Center/Mart, shoreline and whole green/pink
trees; C's bright palette and cleaned cliff; E's clean 80×48 layout, door alignment,
dock and shipyard. Reference uncertainty below is resolved by this explicit synthesis.
Read `gba/art/cherrygrove-synthesis/README.md`. Keep the accepted New Bark lab.

Current isolated source: `tools/vendor/gba/cherrygrove-synthesis-work`; standalone
patch: `gba/cherrygrove-synthesis.patch`. Source references, native overview, in-game
screenshots/motion, fresh movement/door/route/save proof and reproduction evidence
are included. Original owner workbench and production source remain untouched.

Porymap opened/reviewed/saved an earlier synthesis with exact map/events hashes.
The Mac locked before the final house/Center adjustments could be reloaded. Final
editor refresh is pending; final native decoding and background-emulator validation
are complete. Do not claim the final Porymap reload occurred. Owner visual review
of this synthesis is the next step, before propagating its palette/art to more maps.

## October 10 accepted original lab; Cherrygrove hybrid reference pending

Read `gba/art/johto-native-refinement/README.md`. The owner accepted the original
masonry/metal-roof laboratory. It is integrated at door (16,6), tested and preserved
with its imagegen source/prompt. Current full tree copies Claude's saved indexed
asset exactly; the screenshot-crop generator was the source of the truncated tree.
Route31 water now reuses the existing animated Cherrygrove primary. New Bark has
southern scenery padding; native packing and fresh emulator/save checks pass.

The owner now recalls **Codex owner-edited designs with Claude's palette**. No exact
hybrid was verified in historical chat/Git review; reference selection/reconstruction
question is pending. Current trees/water are provisional, not accepted. Do not resume
from a blanket claim that Claude's build is the approved reference. Keep the new lab.
Porymap selection/save roundtrip remains unresolved; do not claim UI validation.

## October 10 Cherrygrove asset reuse — Porymap roundtrip pending

The owner rejected the generic local redraw (`f732965`) and required the exact
previous Cherrygrove style. Current source `tools/gba/maps/johto_native_refinement/`
now directly reuses approved `claude_cherrygrove` houses, gables, trees, blossoms,
daisies, mailboxes, ground and cliff textures. Seven exported asset families are
verified pixel-identical to that baseline. The enlarged institute assembles
existing house wings and central gable; southern homes reuse unchanged assets.
Do not reintroduce generic substitute roofs, walls or tree silhouettes.

Patch: `gba/johto-native-refinement.patch`; branch `codex/johto-native-refinement`;
review/evidence: `gba/art/johto-native-refinement/README.md`.
Compilation, fresh source reproduction, scenery packing, preserved town/flags/
encounters, directed corridor/Potion access and fresh headless seams, grass,
eight town doors, ledges, cave/gate travel and ordinary save/cold Continue pass.
Production `game/`, main checkout and owner ROM/save work remain preserved.

Porymap still blocks controls behind an inaccessible file-watcher warning;
editor inspection/save roundtrip is pending. The Mac is accessible again, but
Escape/Return and map selection did not dismiss the warning. Owner visual
acceptance is pending. Earlier proposals below are historical.

## October 9 cohesive route and New Bark correction

Current proposal: `gba/art/johto-cohesion/README.md`, generator
`tools/gba/maps/johto_cohesion/`, patch `gba/johto-cohesion.patch`, cloud
workbench `tools/vendor/gba/johto-cohesion`. The owner explicitly rejected the
johto-polish exterior quality and authorized correction of Claude Route 29/30,
Route 31 and an enlarged institute plus connected southern New Bark housing.
All earlier drafts and workbenches remain preserved. Production `game/` is untouched.

Route buildings reuse accepted Cherrygrove house/gable modules. Tall grass now
derives from recovered HGSS TEX0 `egrass`, uses the measured darker palette
ladder, and avoids mirrored quadrant stripes. Exact two-layer packing replaces
lossy mixed-palette route packing. Route 31 retains the complete measured HGSS
cliff silhouette with bounded source texture representatives. New Bark is 36×44;
its institute is 208×80 pixels and four southern homes connect to two streets.
All eight town doors have independent returns; stable existing map IDs are kept
and residence IDs append at 20–23. No new dialogue, roles or quests were added.

The exterior is a review proposal, not owner visual acceptance. Route 29's gate
and Route 30 houses retain existing closed behavior. Borrowed GBA interiors,
static windmills/pond and unfinished full Violet/Dark Cave remain concrete limits.
No Porymap GUI roundtrip was performed in the cloud. Native overview comparisons,
gameplay frames, headless input/door/seam/collision/save evidence and source
reproduction records accompany this proposal. See its README before resuming.

## October 9 johto-polish draft — subsequently rejected

The owner rejected the October 8 exterior quality and asked for a fresh rebuild at Cherrygrove's standard. Neither October 8 proposal below is an accepted visual baseline. Current source/review: `gba/art/johto-polish/README.md`, `tools/gba/maps/johto_polish/`, workbench `tools/vendor/gba/johto-polish-ready`.

Architecture uses measured silhouettes rather than destructive grass color-keying; complete roofs, windmills, mailboxes and fencing are retained. Hardware layer factoring preserves foliage under architecture. Route 31 has stepped cliff platforms/faces, dark cave mouth, pond-bank wall, one bridge, Apricorn tree and a separate freshwater pond material. Windmill blades and pond are static. Coastal sea keeps its original animation. Source references, former previews and Claude's routes remain preserved. Decoded scenery pixels match authored indexed assets exactly; capacities are 479 New Bark / 456 Route 31 secondary tile slots.

All four New Bark doors are wired with separate return destinations: institute `(19,8)`, west home `(13,17)`, east home `(24,19)`, upper home `(27,10)` (new stable map index 19). Provisional GBA interiors and the previous Violet arrival court are retained. Full Violet, full Dark Cave, Johto interiors, expanded institute/campaign integration remain unfinished. No Porymap GUI save round trip was run here. Do not infer owner visual acceptance from compilation or pixel checks.

Verified October 9: ROM compilation, 470,354 exact authored scenery pixels, 210 identical seam metatiles, all four New Bark door round trips, native bridge/gate/cave walking, barriers/ledge/signs, ordinary save/cold reload/Continue, native walking film, preservation assertions, fresh-source match and forward/reverse patch checks. Source patch `gba/johto-polish.patch`; package `/workspace/library-files/Apocrypha-Johto-polish-preview.zip`; evidence under `gba/art/johto-polish/evidence/`. Owner visual approval remains pending. Serial `make -j1 generated` avoids the upstream multi-output map-generation race before parallel ROM compilation.

## October 8 HGSS recreation supersedes the exterior campus proposal

Owner asked to inspect previous Porymap layouts and use the same strategy for HGSS recreation, and to show Claude's routes. Continue from `gba/art/hgss-connections/README.md`. Generators and checks: `tools/gba/maps/hgss_connections/`; isolated workbench `tools/vendor/gba/hgss-connections-final`. This revision restores HGSS New Bark's four-building arrangement/eastern water and Route 31's pond, terraces, bridge and Dark Cave frontage, using native-scale cutouts and the existing town/route compiler. Claude's Route 29 and Route 30 remain intact. The earlier campus proposal below is separately retained, not the current visual direction.

New Bark is 36x24 (30x24 source geometry plus a six-cell seam approach); Route 31 is 63x30. Institute door `(19,7)`; homes `(13,17)`, `(24,19)`; Route 31 gate `(4,15)`, cave `(52,13)`. Route 29 to New Bark offset 4; reciprocal -4. Route 30/31 offsets -28/28 remain. Full Violet, complete Dark Cave, expanded institute, original HGSS mailboxes/wind turbines and detailed cliff terraces remain unfinished. The upper-right New Bark house is closed. Provisional interiors/arrival court are retained. A new Porymap GUI save round trip has not been performed; standard Emerald native files use the existing verified workflow.

Verified: reachable exterior doors, 174 identical seam metatiles, native route/bridge/gate/door traversal, barriers, signs, ordinary save, cold reload and title Continue. Source preservation and reverse patch application pass. Patch `gba/hgss-connections.patch`; playable package `/workspace/library-files/Apocrypha-HGSS-connections-preview.zip`. Native captures and evidence are under `gba/art/hgss-connections/evidence/`.

## October 8 routes to New Bark and Violet, campus proposal: isolated, qualified

Owner requested resuming both routes and New Bark's layout/tileset. Continue from
`gba/art/johto-connections/README.md`, not the legacy DS main branch. Workbench:
`tools/vendor/gba/routes-new-bark`; package `tools/vendor/gba/Apocrypha-routes-NewBark-preview.zip`.
Source generators/checks: `tools/gba/maps/johto_connections/`. Patch
`gba/johto-connections.patch` follows the refreshed Claude town and routes patches.

Route 29 connects to a new research-campus New Bark (44x34); Route 30 connects
to Route 31 (48x30), the Violet gate and a small Violet arrival court. Native teal
institute/annex, paving, equipment and cave-entrance art; old houses/terrain reused.
Elm's exterior door remains `(27,11)`. Two staff houses return to separate doors.
Annex closed; Dark Cave is only a bounded entrance room. Researchers have brief
flavor dialogue, no new quest flags. The shared 511-tile primary, old map geometry,
old referenced art/palettes, flags and encounter tables are unchanged.

Compilation, decoded seam pixels/attributes, reachable doors/signs, real walking
across both connections both ways, institute/housing/gate/cave round trips,
barriers, ledges, dialogue, native flash save/cold load and title Continue pass.
Fresh source generation matches 95 changed/new files byte for byte. Source patch
forward/reverse checks pass. Engine capture boards and native walking GIF are
in the art folder. Compiler: Debian Arm GNU 14.2.1; libmGBA 0.10.5. The pinned
vendor download was proxy-blocked; local Debian packages worked without bypass.

This is a visual/layout proposal for owner review, not Chapter 1 campaign integration.
Full Violet/university, full Dark Cave, route trainers/encounters, Johto interior
art and Elm's scene remain pending. Production `game/`, earlier previews and
owner saves are untouched. Branch `codex/routes-new-bark`; no push made.

## October 4 Route 29 and Route 30 (Claude build): isolated, qualified

Owner asked Claude for the routes north and east of Cherrygrove. Read `gba/art/claude-routes/README.md`.
Both routes follow the HGSS renders, extend Claude's Cherrygrove (`gba/art/claude-cherrygrove/`) and replace
its stubs; workbench `tools/vendor/gba/claude-routes`, package `tools/vendor/gba/Routes-claude-preview.zip`.
Connections to the town are seam-safe on both sides (`tools/gba/maps/claude_routes/seams.py`); the shared
primary is at 511 of 512 tiles. New state: one hidden-item flag aliased on `FLAG_UNUSED_0x264` (no overlap
with the Chapter 1 overlay's 0x020-0x02F). Engine: random wild battles skip an empty party. Not built: the
gate and house interiors, Route 30 trainers, New Bark and Route 31 maps. `gba/claude-cherrygrove.patch` was
refreshed from the current town generator; the old copy predated its last revision. Not merged into Codex's
campaign workbench.

## September 30 Cherrygrove native detail test — isolated

Owner rejected the whole-town artwork study visually, then asked to try one small section before abandoning the approach. Read `gba/art/cherrygrove-detail-sample-v1/README.md`: closer reference house/tree/grass/path conversion, native palette clustering, actual engine captures and focused walking/house-blocking proof. Source `tools/vendor/gba/cherrygrove-detail-sample-work`; package `tools/vendor/gba/Cherrygrove-detail-sample-20260930.zip`. **769 patterns for this section alone: visual test, not a scalable full-town tileset.** Await visual feedback, then modularize assets if accepted. Neither prior full map was replaced. The first whole-town art study below is owner-rejected visually despite functional checks.

## September 30 Chapter 1 scene refinement — isolated

The latest Chapter 1 review ROM is
`tools/vendor/gba/Chapter1-refinement-review-20260930/Apocrypha-Chapter1-refined.gba`.
Read `gba/art/chapter1-refinement/README.md` for the real Route 30 return from
Kestra's rescue, Gold/Silver camera pan, Kestra's exit paths, safe outdoor
fades, five-stop blocking proof, build identity, and remaining art/battle limits.
Its independent workbench is `tools/vendor/gba/chapter1-scene-refinement-work`;
the prior campaign workbench and owner ROM/save remain untouched. Three changed
scripts are preserved as an overlay on the September 29 chapter overlay.
Fresh New Game/save/Continue and all three starter branches reached the
northbound departure in headless mGBA. No desktop emulator was opened for this
refinement.

## September 30 reviewed Cherrygrove artwork conversion — isolated

Owner requested one of the five reviewed artworks as a playable map. Cherrygrove revision 3 was converted in `tools/vendor/gba/cherrygrove-art-study-work`; read `gba/art/cherrygrove-art-study-v1/README.md`. Separate package `tools/vendor/gba/Cherrygrove-art-study-20260930.zip`. Seven door pairs, two native route round trips, island, 224 movement probes, twelve walkers, ordinary Save/cold reload/Continue pass in headless mGBA. Actual capture gallery and reference comparison in evidence. Native budget 990/1008 tiles, 342 metatiles, 13 palettes. Incremental patch `gba/cherrygrove-art-study.patch` and source overlay preserve edits. This is an art review candidate; active editor, campaign source/build and owner saves were not replaced. Avoid replaying generators over later edits. Water is static; surfing/full service dialogue not requalified.

## September 29 Chapter 1 scene blocking correction — isolated

The latest review ROM is
`tools/vendor/gba/Chapter1-staging-review-20260929/Apocrypha-Chapter1-staging.gba`.
Read `gba/art/chapter1-staging/README.md` for the full five-stop walking tour,
actor facing/placement changes, native captures, background recording, current
ROM hash, and the focused mGBA checks. The modified engine source is in
`tools/vendor/gba/opening-house-work` and preserved in
`gba/art/chapter1-route/source-overlay/`; the route generator is
`tools/gba/maps/build_chapter1_tour.py`. The owner's active playable ROM/save,
production `game/`, and Porymap state were not changed. The remaining Route 29,
New Bark and institute art work is separate from this scene staging revision.

## September 27 Pokégear service layer — isolated and qualified

Owner authorized maps, phone services and broadcasts after approving the modern
shell/phone icon. Read `gba/art/pokegear-services/README.md`. Current isolated build
has five original-game atlases, zoom/cursor/100 saved notes, a 75-slot phone registry,
favorites/order/history/redial, queued and missed calls, ordinary-walking callbacks,
event gift/rematch adapters and four working radio broadcasts. Map Card stays locked
until Gold's later event; atlas/gift/registry captures use explicit service fixtures.
Only Mom has authored phone content in this opening. Broader HGSS campaign parity
and chapter event wiring remain open, as listed in that README.

New versioned/checksummed gear state appends to SaveBlock3: 940/1624 bytes total,
previous upstream offsets preserved. Old-save migration, new-state ordinary Save /
cold Continue, callback walking, capacity limits, corruption isolation and the full
opening regression pass. Damaged known gear records show a visible notice rather
than silently clearing them. No desktop game or active-editor install occurred.
Patch `gba/pokegear-services.patch` follows `gba/pokegear-modern.patch`; apply checks
pass. Latest gallery: `gba/art/pokegear-services/evidence/services-review.png`.

## September 27 modern Pokégear visual direction

Owner requested the B/W equivalent's polish, then explicitly kept Pokégear
identity and asked for a distinct design. Current isolated application has a
slate bezel, recessed dark screen, orange hardware index, persistent clock/name,
recognizable field-device tabs, circular radio dial and restrained accents.
Owner subsequently accepted the direction except for the phone icon; that
icon is now a crisp mobile handset. Latest capture is
`gba/art/pokegear-modern/evidence/phone-icon-revised.png`.
Read `gba/art/pokegear-modern/README.md`; patch `gba/pokegear-modern.patch` applies
over the opening-house revision patch. The C-Gear honeycomb draft is superseded.
This is a native visual revision; full maps, incoming calls/contact/rematch
services and radio broadcasts remain pending. No networking scope was added.
ROM compilation, patch forward/reverse checks, ordinary opening/app input and
menu Save/cold Continue pass. Short button edges are queued across redraws;
one-frame input checks now retain all theme/tuner selections and saved settings.
Background captures only; no desktop game window or active-editor installation.

## September 27 owner review corrections — house qualified, gear incomplete

Owner identified incorrect facing/Mom staging, bottom-side stair warps and an
incomplete Pokégear. Read `gba/art/opening-house-revision/README.md` and
`gba/art/pokegear/README.md`. Isolated `opening-house-work` now has scripted
mutual facing, Mom's doorway/stairs/box positions, directional stair entrances
on the right-side red landings and the door exit/return one tile higher.
Both appearances passed ordinary button playthrough, actor facing/position
assertions, PC Potion once, stair/door round trips and four menu Save/cold
Continue cycles each. No desktop game window or active-editor install occurred.

`gba/opening-house-revision.patch` supersedes the previous opening patch when
applied over `floccesy-polish-work`; forward/reverse checks pass. The old patch,
ROM package and screen recording remain preserved. Current native Pokégear
supports RTC, Mom call, tuner/presets, palette choices and saved settings, but
**is still a prototype**. Regional maps, complete HGSS backgrounds, incoming
calls/contact/rematch services and actual radio programs are not complete.
Do not describe it as full HGSS functionality or use its screens as proof of
those services. Full Pokégear reconstruction is the owner's highest priority
before advancing the chapter. Gen 5 additions remain a preference question;
default is faithful HGSS first. Preserve Gold's later Map Card handoff.

## September 27 opening house milestone — isolated, qualified

Owner authorized the opening-house slice and corrected the interior method to
use the existing Johto templates. Read `gba/art/opening-house/README.md`.
Source `tools/vendor/gba/opening-house-work` now has HGSS-derived rooms, moving
boxes, appearance-only New Game, cold opening, PC/Potion, Mom handoff and exit.
Both appearances passed button-driven playthrough and menu Save/cold Continue
at stages 1, 2 and 4. Desktop emulator/game stayed closed as requested.
The tracked source patch passed forward/reverse checks; current approved mechanics
were carried into the isolated source. Production/active editor remain untouched.
Next scoped scene is Gold/Silver's friendly battle and Kestra's later naming beat;
full Chapter 1 is still pending. Phone/clock are basic; radio/map/contact expansion
is not finished. Screenshots: `gba/art/opening-house/evidence/playthrough.png`.

## September 27 opening chapter direction — scope recorded, implementation pending

The owner agreed to visual cleanup/standards with a caveat: towns must retain
independent visual identity, especially Unova and potentially Diamond/Pearl
Sinnoh. This clarification is recorded in FOUNDATION_DECISIONS.md. The owner also
supports opening chapter(s) as the next coherent-game test. Read
`docs/GBA_OPENING_CHAPTER_PLAN.md` for the bounded Chapter 1 milestone and actual
assembly requirements. Current player-home scripts are exploratory dialogue;
Chapter 1 is not implemented by the map previews. No campaign source or active
editor was modified by this planning pass.

## September 26 roofs, fences, park and woodland opening — latest playable revision

The owner rejected sloppy roofs/tree overlap, fencing, park and the cave-like northern opening. Read `gba/art/floccesy-polish/README.md`. Revised roof planes/ridges/canopy ordering, fence modules, park ground/props and woodland opening are in `tools/vendor/gba/floccesy-polish-work`. In-game captures are in its evidence folder. Active Porymap is untouched. Package: `tools/vendor/gba/Floccesy-polish-20260926.zip`.

Final ROM passed paired exploration/dialogue/save/Continue, town travel, six doors, Center stairs, 199 collision probes and 1,800 recorded NPC samples. All 4,368 cell exploration properties, event/scripts, NPC routes, warps and other layouts match the prior cleanup revision. Exact layer factoring and metatile repacking preserve authored pixels and border IDs; 999/1,008 referenced patterns including border, 640 metatiles. Door art references regenerated, implementation unchanged. Patch `gba/floccesy-polish.patch` applies over cleanup with forward/reverse checks. The woodland opening is still decorative/blocked; no new functional exit. Preserve subsequent owner edits before rebuilding/installing.

## September 26 surface cleanup and training court — previous playable revision

The owner requested removing plants from streets/walls/steps/doors, cleaning building edges/shadows and improving the arena. Read `gba/art/floccesy-cleanup/README.md`. Isolated source: `tools/vendor/gba/floccesy-cleanup-work`; playable package: `tools/vendor/gba/Floccesy-cleanup-20260926.zip`. Explicit surface cleanup, native silhouette repairs and the clay court/markings/fencing are implemented. Actual in-game captures are in its evidence folder. The active editor remains untouched.

All 4,368 exploration cell properties, events/scripts, NPC routes, doors/warps and other layouts are preserved. The final ROM passed paired traversal/dialogue/save/Continue, town travel, six door round trips, Center stairs, 193 collision probes and 1,800 recorded NPC samples. Compiler is lossless, uses legal palette banks and 930 metatiles. `gba/floccesy-cleanup.patch` applies over the prior materials revision, with forward/reverse checks. See `evidence/qualification.json` and `preservation.json` for final ROM/source hashes. Preserve later owner edits before rebuilding or installing.

## September 26 corrected walls and town materials — previous playable revision

The owner approved the native sample textures, rejected the tower-square walls and authorized extending the treatment to the town after fixing them. Read `gba/art/floccesy-materials/README.md`. Corrected directional coping/corners/stair jambs and town-wide lawn, paving, paths, curbs, flower textures and foliage palette are in `tools/vendor/gba/floccesy-materials-work`. Actual before/after wall captures, town views, walking GIF and door frames are in its evidence folder. No v5 painting import or active-editor installation occurred. All 4,368 cell collision/elevation/behavior/layer properties, events, NPC routes, warps and other layouts are preserved. Door art references were regenerated; engine door logic is unchanged. The native compiler remains lossless and uses supported palette banks only.

ROM build, static checks, paired exploration/dialogue/save/Continue, six door round trips, Center stairs and travel passed. Movement sweep: 190 probes, zero failures; 1,800 NPC samples recorded. `gba/floccesy-materials.patch` applies over the previous clock sample, with forward/reverse checks. Playable package: `tools/vendor/gba/Floccesy-materials-20260926.zip`. The map uses 997 tile patterns plus protected border patterns within the 1,008-slot budget, and 919 metatiles. Preserve later owner edits before rebuilding or installing.

## September 26 native clock-garden sample — owner review

The owner rejected the v5 painting as excessive and approved a small native sample with exploration fixed. Read `gba/art/floccesy-clock-sample/README.md`. Actual in-game comparisons and movement GIF are in its evidence folder. Isolated sample source: `tools/vendor/gba/floccesy-clock-sample-work`; playable ZIP: `tools/vendor/gba/Floccesy-clock-sample-20260926.zip`. All cell collision/elevation/behavior/layer properties, event scripts, NPC routes, doors and warps are preserved. The sample uses 960/1,008 referenced tile patterns with lossless lower-layer reuse, 755 metatiles and supported palettes 0–12. Paired baseline/sample traversal, walls, dialogue, save/cold reload/Continue and sample town travel/interiors passed. No active-editor installation or whole-town art expansion occurred.

**Correction to v4 evidence:** v4 referenced palettes 13–15, but this engine loads only 0–12. Some foliage could therefore render incorrectly despite the offline map. The separate `gba/floccesy-clock-palette-fix.patch` repairs that art data over v4. `gba/floccesy-clock-sample.patch` applies after it. Both pass forward/reverse checks. Before/after captures compare against the corrected baseline (`floccesy-clock-baseline-work`), not the faulty v4 display. The older claim that v4 was visually verified is too broad. Do not use the v5 painting as the native target or change exploration geometry to match it.

## September 26 Floccesy 2026 art direction — artwork proposal

The owner requested another pass with less primitive graphics: Gen 3-style design made for a 2026 audience, with visual progress reflecting the ten-year setting. `gba/art/floccesy-v5/floccesy-2026-art.png` is a built-in imagegen revision using the original-game reference and v4 native overview. See its README and exact prompt. It proposes coherent lighting, richer roofs/masonry, overlapping mature foliage, landscaped clock/park gardens, path lights and bicycle parking. This is artwork only; generated spacing is not validated against native collisions or doors. No game/editor source changed. v4 below remains the latest playable revision. Translate the new art direction into reusable native modules and inspect in-game before making native visual claims; do not import the entire painting or present it as gameplay proof.

## September 25 detailed Floccesy map — latest isolated playable revision

The owner's follow-up was that v3 still looked boring. `gba/art/floccesy-v4/README.md` describes the native v4 pass: trees grew to 48×56 px, outer forest rows were staggered, shaded/sunlit foliage palettes and a northern woodland opening were added, and court/ground/flower detail increased. Isolated source: `tools/vendor/gba/floccesy-detailed-work`; patch over active v2: `gba/floccesy-v4.patch`; playable package: `tools/vendor/gba/Floccesy-detailed-preview-20260925.zip`. The ROM compiled, forward/reverse patch checks pass, and mGBA core checks passed two-way travel, six interiors, Center stairs, save/cold reload/Continue, 264 ordinary movement probes and 1,800 NPC samples. Native map and actual in-game captures are in `gba/art/floccesy-v4/evidence/`. The active `johto-restart-game` is still v2 because Porymap is running on a locked Mac; inspect unsaved editor state before installing v4. Do not confuse the isolated preview with an active-editor installation.

## September 25 richer Floccesy map — previous isolated playable revision

The owner asked for larger buildings and more of the original map's detail. `gba/art/floccesy-v3/README.md` describes a revised native map with larger Center/houses/northern buildings, brighter textured grass, court and garden detail, and a more developed right park. It is built in `tools/vendor/gba/floccesy-rich-work`; the active `johto-restart-game` remains v2 because Porymap is running while the Mac is locked, preventing an unsaved-editor-state check. Do not overwrite the active project until that state is checked. The 97 KB incremental `gba/floccesy-v3.patch` applies over v2 and passes forward/reverse checks. Playable package: `tools/vendor/gba/Floccesy-rich-preview-20260925.zip`.

The isolated ROM compiled. Six building round trips, Cherrygrove travel, Center stairs, normal save/cold reload/Continue, 186 native collision probes and 1,800 NPC movement samples passed. Decoded native map and in-game captures are in `gba/art/floccesy-v3/evidence/`. This verifies the isolated preview, not an installation into the active editor project. The Unova visitor moved to (39,51) to clear the larger house; other residents and non-Floccesy source remain unchanged.

## September 24 Floccesy native tiles — active editor baseline

The owner requested in-game tiles from the richer v2 artwork. Converted separate generated assets to native tiles and integrated them into `tools/vendor/gba/johto-restart-game`. Read `gba/art/floccesy-v2/README.md`. Actual decoded map: `evidence/town-overview.png`; source patch `gba/floccesy-v2.patch` passes forward/reverse checks. 1,000/1,008 tiles, 263 metatiles, 13 palettes. Static reachability/layer checks and ROM compilation pass. Porymap reloaded and visually inspected. **No emulator or runtime tests run**, per owner restriction; v1 runtime evidence does not prove v2 gameplay. All event data and non-Floccesy maps/tilesets preserved. Backup `tools/vendor/gba/johto-before-floccesy-v2-20260924`. Do not overwrite later owner edits with generators.

## September 24 Floccesy artwork revision — visual review

The owner rejected the September 23 Floccesy art as too primitive and supplied the original map again. New built-in image_gen artwork preview is `gba/art/floccesy-v2/floccesy-art-preview.png`, with the exact prompt, owner reference and limitations in that folder. This restores richer foliage/architecture/terrain and closer proportions. It is **artwork only**, not native game integration, and has not been approved yet. No emulator was opened or run at the owner’s explicit instruction. Existing game source, maps and saves were unchanged. The v1 technical checks below remain historical evidence, not visual acceptance or proof of the v2 image in-game.

## September 23 Floccesy Town — current Unova preview

Built a custom 2D adaptation of the original B2W2 spring Floccesy map, connected both ways to Cherrygrove's eastern approach. Read `gba/art/floccesy-v1/README.md` before editing. Source remains `tools/vendor/gba/johto-restart-game`; Floccesy is group 80 map 20, 56x78, start (30,62); six interiors/upstairs are maps 21–27. New separate preview: `tools/vendor/gba/Floccesy-preview-20260923/Floccesy.gba` and matching `.sav`, ZIP beside folder. Existing owner saves untouched. Porymap is open on FloccesyTown; mGBA launched the preview.

Six generated custom assets, native paving/court, and an approved reused bench establish the town. Six regional walkers, six door pairs, Center stairs, both-way Cherrygrove travel, save/cold reload/Continue, and 126 native collision probes pass. Every new exterior tile draws below characters; visual inspection caught and fixed early paving occlusion. NPC frames/paths pass over 1,440 samples. 1,439 reachable tiles have scenery-covered camera footprints. Existing Cherrygrove and Sandgem regression checks also pass. Interiors use existing Emerald room art, and the eastern onward path is fenced.

All existing layout binaries remain identical except two directional cells on CherrygroveRoute29Approach; prior Johto metatiles are preserved with two appended clones. Exact backup `tools/vendor/gba/johto-before-floccesy-20260923`. Standalone source patch `gba/floccesy.patch` includes all three towns; forward/reverse checks pass. Do not rerun builders/installers over new owner changes. Evidence and prompts are in `gba/art/floccesy-v1`.

## September 22 Sandgem owner-reference revision — current

The owner rejected the invented Sandgem coastline/buildings and supplied an original-game screenshot. Current Sandgem follows that image: turquoise asymmetric northwest lab, orange Center, compact northeast Mart, two blue-gabled houses, saturated mint grass, dense round trees, southeast dry sand, **no water**. Read `gba/art/sandgem-v1/README.md` before editing. Rejected draft is preserved separately at `tools/vendor/gba/sandgem-rejected-20260922`.

Current source remains `tools/vendor/gba/johto-restart-game`; Sandgem is group 80 map 13, size 48x40. Its southern path connects both ways to Cherrygrove's northern approach via native directional warps. Cherrygrove town layout remains byte-identical. New playable ROM/save is `tools/vendor/gba/Sandgem-reference-20260922/Sandgem.gba` and `.sav`, start (29,29). Older live saves are untouched. Porymap is refreshed on SandgemTown and mGBA launched this new revision. Current standalone source patch is `gba/sandgem.patch`, including both towns. Do not regenerate over newer owner edits.

All five Sandgem door pairs, upstairs, both-way town travel, save/cold reload/Continue pass, as does the previous seven-door Cherrygrove regression. 55 native collision probes pass; 420 reachable exterior cells have covered camera footprints. Interiors are existing Emerald rooms, not custom Sinnoh interiors. Build identity and machine evidence are under `gba/art/sandgem-v1/evidence`.

## September 22 collision audit — current

Reviewed all 6,432 exterior cells across Cherrygrove and both approach maps (329 unique metatiles). Corrected 1,349 collision/elevation cells and aligned terrain behaviors: open grass, flowers, beach and deck are walkable; trees, buildings, cliffs, boats, fences and reef hazards are solid; water uses surfing elevation/behavior; seven doors retain native entry behavior. Graphics are unchanged. One visible fence at town (8,6) closes a newly accessible cliff-top strip. Latest owner edits otherwise remain intact; exact pre-audit snapshot is `tools/vendor/gba/johto-before-collision-audit-20260922`.

Current source remains `tools/vendor/gba/johto-restart-game`. New separate preview: `tools/vendor/gba/Cherrygrove-collision-20260922/Cherrygrove.gba`, matching fresh save starts at (48,20); ZIP beside the folder. The previous `Cherrygrove-live-20260922` ROM and owner save were left intact. Use the matching fresh preview save because old saves cache nearby map collision.

Validation: 288/288 representative native movement probes pass, seven building entry/exit pairs, bedroom stairs, both route round trips, pier/island barriers, ordinary save, cold reload and title-screen Continue pass. Static reachability checks cover 906 walkable cells and 1,652 combined walking/surfing cells without uncovered camera edges. The complete cell classification is `evidence/collision-audit.json`; movement proof is `collision-runtime.jsonl`, broader acceptance `collision-acceptance.json`, visuals `collision-in-game.png`; build identity is `evidence/build.json`. Standalone `gba/johto-restart.patch` regenerated and forward/reverse application verified.

Porymap was reloaded cleanly after unlock, with no unsaved marker, and the corrected map was visually verified. mGBA launched the matching `Cherrygrove-collision-20260922/Cherrygrove.gba` revision. Do not replay older map regeneration scripts. The audit script is guarded against unknown map changes and uses the exact pre-audit backup; future owner edits require a fresh snapshot and review.

## September 22 pond repair and live emulator — current

Latest owner edits were successfully saved from Porymap (80x48), backed up at `tools/vendor/gba/johto-owner-pond-20260922`, and retained in full. This resolves the older pending editor reconciliation below. Do not replay earlier regeneration scripts: the owner changed 1154 cells since the prior candidate. `fix_owner_pond_bank.py` repaired only (68..69,3..7), mirroring the left bank with native tile flips. All other 3830 cells and their pixels are verified identical. Porymap was reloaded cleanly with matching tiles and the corrected pond visually inspected.

Current source: `tools/vendor/gba/johto-restart-game`; live ROM/save: `tools/vendor/gba/Cherrygrove-live-20260922/Cherrygrove.gba` and `.sav`, start beside the pond at (67,10). Build, save, cold reload and ordinary Continue pass in `tools/vendor/gba/johto-pond-live-runtime-20260922`. mGBA app is `/opt/homebrew/Cellar/mgba/0.10.5_2/mGBA.app`. Preserve any save the owner makes there. Native screenshot `gba/art/johto-restart/evidence/pond-bank-fixed.png`; current build identity in evidence/build.json. Prior exhaustive boundary/movement results describe earlier map state and should not be asserted for subsequent owner edits without a new check.

## September 22 direct owner-map revision — editor reconciliation pending

The owner authorized bench reversal/north one tile, upper southeast house north one tile, barge east **one** tile, aligned forest/route boundaries, and rocks stopping surfing at the western water edge. Implemented by `tools/gba/maps/edit_owner_cherrygrove.py` directly over the exact turn-start snapshot `tools/vendor/gba/johto-owner-direct-20260922`, not the rejected reconstruction. Current built source is `tools/vendor/gba/johto-restart-game`; candidate package is `tools/vendor/gba/Cherrygrove-owner-direct-20260922.zip`.

**Do not reload or overwrite Porymap yet.** It acquired an unsaved marker during work. The user continued interacting with it, so two attempted saves were rejected by the control tool. An asynchronous question asks the owner to pause editing and reply "paused". No save/reload has succeeded. Before attempting that save, the complete candidate map/layouts/events/tilesets, door source/art and patch were backed up to `tools/vendor/gba/johto-direct-before-editor-save-20260922`. After the owner pauses: capture/save the UI changes; diff the editor-saved map against the immutable turn-start snapshot with its original tilesets; preserve and merge those deltas; rebuild/recheck as needed; only then reload the matching map and tilesets together. The previous restoration incident was caused by a cached mismatched tileset. Do not blindly save cached old map IDs against new tiles.

Candidate map is 80x48: eight scenery columns on each side and six rows below. All owner coordinates translate +8 x; no y translation. Exact pixels are preserved for 2478 original cells outside requested placement/border changes. Actual water is now clear collision at surf elevation 1; land remains elevation 3 and rocks are impassable/non-water. The western reef touches only original water edge cells, preserving the cliff and existing rock island. A southern reef closes the bypass without entering the coast/forest. Outer forest crowns align with the existing three-row/odd-column southern pattern; both route approaches have coherent paths and full crowns.

Evidence is bound by `gba/art/johto-restart/evidence/build.json`. All 818 reachable walking tiles checked: 811 stable emulator positions and seven automatic door-step cells separately covered by building round trips. Both routes and saves pass. Combined walking/surf flood-fill has covered camera footprints; 57 physical surfing boundary probes pass. All twelve NPC movement/frame/route checks pass; automated dialogue checks did not complete and must not be reported as passing. The new girl route is (60,20)-(61,20), avoiding the moved house and Silver. Updated native door generation also resolved the restored HarborHouse transition failure.

New validation helpers: `check_johto_direct_boundaries.py`, `johto_direct_runtime.c`, `johto_direct_boundary_runtime.c`, `review_johto_direct_views.py`, `johto_surf_boundary_runtime.c`, `check_johto_direct_npcs.py`, `johto_direct_npc_runtime.c`. Runtime evidence: `tools/vendor/gba/johto-direct-accepted-20260922`, sweep `/tmp/johto-direct-boundary-sweep.jsonl`, surf `/tmp/johto-direct-surf.jsonl`. Candidate board: `gba/art/johto-restart/evidence/direct-in-game.png`.

## Restored owner-edited Cherrygrove (2026-09-21)

The owner rejected the boundary-review revision and requested their edited version back. **Current source is `tools/vendor/gba/johto-restart-game`, town 64x42.** Its map is byte-identical to `tools/vendor/gba/johto-concurrent-boundary-save/data/layouts/CherrygroveCity/map.bin` (SHA256 prefix `981d0a9ce5c231f2`), the latest saved owner edits. Matched original tilesets remain intact. The active art overview and standalone patch have been restored to that source. Recovery snapshot: `tools/vendor/gba/johto-owner-restored-20260921`. Restored package: `tools/vendor/gba/Cherrygrove-owner-restored-20260921.zip`. Cold reload and Continue pass. HarborHouse entrance did not transition in the exact restored map; do not claim all seven doors pass. No repair was applied during restoration.

**Do not regenerate this map from older snapshots.** The boundary reconstruction lost owner details by rebuilding from an older source and carrying only selected deltas. Future revisions must edit this actual map directly and preserve current Porymap state. `extend_johto_port.py` and the boundary audit scripts describe the rejected separate reconstruction, not the active owner map. Rejected source remains in `johto-boundary-review-game`; rejected art/patch is retained in `johto-rejected-boundary-art`. Older validation claims below do not apply to the restored owner version.

## Current Cherrygrove boundary review (2026-09-21)

Current source: `tools/vendor/gba/johto-boundary-review-game`. The owner is editing
`johto-restart-game` live; do not overwrite it or reload its unsaved view. A second
concurrent save was preserved separately before this revision was isolated. Read
the new top revision section in `gba/art/johto-restart/README.md` for backups,
placement changes, preserved path edits and exhaustive boundary validation.
Barge shifted east two tiles, bench reversed/north one tile, NeighborHouse north
one tile, southeast tree fragments removed. Town now 72x42; Route 29 24x42;
Route 30 72x18, with inaccessible scenery buffers around reachable camera views.
Latest package: `tools/vendor/gba/Cherrygrove-boundary-review-20260921.zip`.
All 834 reachable exterior cells have covered camera footprints; 827 stable
positions and seven door entries/exits were checked in-game. No exposed black
map edge remains. Package identity and validation paths are in evidence/build.json.
Older entries below are historical. The guarded extension/door/check/patch scripts
now default to the separate boundary review checkout.

## Current Cherrygrove island revision (2026-09-21)

Porymap showed another unsaved-change marker after the final refresh. Those newer
in-memory edits were left untouched; preserve them before any future reload. The
ZIP and standalone patch preserve the verified revision independently.

The latest preview is `tools/vendor/gba/Cherrygrove-island-20260921.zip` in
`johto-restart-game`. Read the first section of `gba/art/johto-restart/README.md`.
Dock joins the walkable island; north-facing cargo/fishing boats flank it; bench
and trees enclose the pond. Town is now 64x42 with inaccessible southern padding.
Tree grass no longer uses the above-character layer. Route 30 has complete crowns.
Recovered 29 previously unsaved owner shoreline tiles before refreshing Porymap;
backup/delta locations are documented. Preserve future Porymap edits before rerunning
the guarded extension builder. The fresh-layout builder must not be used here.

## Current Cherrygrove port revision (2026-09-21)

Owner edits backed up before the extension. Current source remains
`tools/vendor/gba/johto-restart-game`; current playable package is
`tools/vendor/gba/Cherrygrove-port-20260921.zip`. Read the new top section of
`gba/art/johto-restart/README.md` for the shift correction, preserved snapshot,
port/boats, two additional houses, southern forest and validation evidence.
Seven building round trips, route returns, boundaries, twelve walkers, water and
ordinary saves pass. Porymap refresh was blocked by the Mac locking; source files
are updated, but do not save an old cached editor view over them. Reopen the project.

## Owner editing in Porymap (2026-09-21)

The owner is manually tidying `CherrygroveCity` in
`tools/vendor/gba/johto-restart-game`. Treat that checkout as authored work.
Before any regeneration, capture its current map/tileset/event diffs and incorporate
the owner edits; do not run `build_johto_restart.py` over them. The September 21
feedback ZIP and standalone patch preserve the pre-manual-edit baseline.

# Continue Apocrypha here

Updated 2026-09-11 at the owner's request before usage runs out. Read root
AGENTS.md and CONTEXT_INDEX.md, then this page. Load other documents only for the
specific task. Claude/Gemini root files already point to the same AGENTS.md.

## Remote source access (2026-09-15)

The owner requested independent Cherrygrove builds from Claude and Grok. The GBA
source, art and handoffs are now prepared on `codex/gba-source-handoff` in
`Davisfox5/pokemon-apocrypha`. Start with [the remote setup guide](GBA_REMOTE_HANDOFF.md).
Use its portable workbench preset for an independent exterior; no access to the
owner's Mac or old DS build is required. Existing preview documentation describes
historical local paths; the remote guide is authoritative for fresh-clone setup.
The owner found the fresh custom exterior mostly good and requested comparisons.
Preserve each agent's separate work; this is not authorization to replace another
agent's preview or merge experimental maps into production.

## Immediate next task

**Claude's independent Cherrygrove (2026-09-15):** built on the portable workbench
preset (Linux container, then the owner's Mac). Second revision after the owner
asked for the Gen 4 HGSS Johto look in 2D: scenery is now derived read-only from
HGSS itself (buildings, cliff, rocks, flowers, fences and props lifted at native
scale from the 1:1 HGSS Cherrygrove render, the tree from the DS texture, ground
painted in the render's sampled colours with its rim profiles); the pier, boats,
nets, benches and lanterns stay original art. Own primary and secondary tilesets.
Gold (sprite rebuilt from the HGSS hero), Silver, Kestra, four Johto residents
and five regional visitors walk and talk; the sea animates. Revision 3 answers the
owner's nineteen pinned review notes. Doors, stairs, both route stubs, ordinary
save, cold reload, title-menu Continue and a Porymap save round-trip pass. See [the README](../gba/art/claude-cherrygrove/README.md);
source patch `gba/claude-cherrygrove.patch` applies on top of the workbench preset.
Production `game/` and every earlier preview are untouched.

**Custom Cherrygrove feedback fixes (2026-09-21):** continuing the owner's preferred
custom restart. Tree backplates removed; cliff ends finished and southern gap blocked;
Route 30 rock strip removed; northeast pond bank enclosed and trees kept on land;
tree foliage now covers overlapping flowers. Route-stub pond repetition corrected.
Latest preview: `tools/vendor/gba/Cherrygrove-custom-feedback-20260921.zip`.
See `gba/art/johto-restart/README.md` and focused in-game evidence. The September 14
package remains intact. This is an isolated visual revision, not a production merge.

**Fresh custom Cherrygrove (2026-09-14):** the owner rejected the repurposed HGSS
art direction and requested a fresh start, returning to the custom buildings on
Emerald terrain. [The current preview](../gba/art/johto-restart/README.md) starts
from clean town baseline f09ec1de, with an independent layout and newly generated
Mart/tree/cliff/island art. Approved house/Center pixels and the prior character
integration are retained. No rejected v4 art, layout or source patch was used.
The fresh town has three houses, Mart/Center, a curved western beach, gardens and
north/east exits. Twelve residents include Gold/Silver/Kestra and all five region
samples. Five doors, route transitions, save/cold reload/ordinary Continue,
7,200 frames of NPC routes and eight conversations pass; native water animation
leaves static tiles intact. Actual native screenshots and movement were inspected.
Review `tools/vendor/gba/Cherrygrove-custom-restart-preview.zip` next; Continue
starts at (40,20). The README links a walking tour, provenance and measured limits.
`gba/johto-restart.patch` is standalone on f09ec1de, not an incremental v4 patch.
Patch regeneration is byte-identical; the regenerated ROM matches the tested ROM.
Existing interiors and route stubs remain preview content. Owner visual acceptance
is pending. Keep production `game/` and all earlier sources/previews intact.

**Rejected visual direction — HGSS reconstruction (2026-09-14):** v4 passed
technical checks but the owner disliked the repurposed art and preferred the
custom buildings. Preserve `gba/art/johto-v4/` and its patch as historical evidence;
do not resume it or use it as the foundation for the current exterior. The current
fresh build above supersedes it for visual review.

**Five-region scale preview (2026-09-13):** the owner authorized reducing the
large custom cast toward Emerald scale and adding characters from all five
regions. [The new preview](../gba/art/regional-scale-v1/README.md) places walking
Hoenn, Kanto, Johto, Sinnoh and Unova samples near the shops beside smaller
Gold/Silver/Kestra. Hoenn player/buildings/geography retain their scale. Regional
samples have A-button region labels; this is visual-review staging. The isolated
build, all eight actor movement/dialogue checks and ordinary save/Continue pass.
Actual OBJ VRAM frames are checked. Latest package:
`tools/vendor/gba/Cherrygrove-regional-scale-preview.zip`. Continue beside the group.
Review the shared-scale proposal next; no global art replacement is assumed.
Source is preserved in `gba/regional-scale-v1.patch` after art v3, NPC v1 and
cast v1. Original assets/previews and production `game/` remain separate.


**Custom cast preview (2026-09-13):** Gold and Silver's native overworld walk cells
are cleaned up, and both now join Kestra and the three roaming citizens near the
shops. See [the cast handoff](../gba/art/johto-cast-v1/README.md). Original art is
preserved. This preview also fixes missing step/idle table registration affecting
the earlier NPC pilot; the checker now compares displayed VRAM pixels with source
frames during movement and interaction. The latest package is
`tools/vendor/gba/Cherrygrove-cast-preview.zip`, with Continue beside the group.
Review appearance and movement next. Name labels and placements are for visual
review; no new campaign scene or battle art was added. Source is preserved in
`gba/johto-cast-v1.patch`, applied after v3 art and NPC v1. Production `game/`
remains separate.

**Custom Gold recovered (2026-09-13):** the owner confirmed a custom Gold sprite
existed. It was found in Aseprite recovery data for temporary `adultgold_grid.png`,
not the normal trainer asset directory. The latest recovered 24-cell overworld
grid and editable Aseprite copy now live at `assets/src/trainers/overworld/gold_adult_ow_grid.*`.
See [recovery evidence](../assets/src/trainers/recovered-gold/README.md). Pixels,
palette and transparent index are preserved, and original recovery records are
copied into the repo. This is Gold, distinct from the existing custom adult Silver.
Gold has not yet been placed in the GBA preview; classify the 24-cell action layout
before adapting the NPC importer. Do not replace this custom source with stock Ethan.

**Johto NPC pilot (2026-09-13):** the owner liked the v3 map and authorized getting
Johto residents onto it and walking. [The NPC preview](../gba/art/johto-npc-v1/README.md)
imports five existing HGSS human strips with exact colors/pixels and explicit
direction mapping. Three residents walk near the shops; the waterfront woman
and functioning clerk also use Johto sprites. Runtime observation verifies
movement, simultaneous palettes and conversation stop/face/resume. All town
entry/connection/shop/save/Continue phases pass. Latest package:
`tools/vendor/gba/Johto-NPC-preview.zip`; Continue starts beside the residents.
The manifest/importer and `gba/johto-npc-v1.patch` preserve the work. Apply this
NPC patch after the v3 art patch on the town baseline. Review the NPC appearance
and movement next; broader roster imports and story characters remain separate.
Production `game/` was not modified.

**Cherrygrove revision 3 (2026-09-13):** the owner loves the building designs;
preserve the v2 house and Center pixels. Their requested corrections are now in
[revision 3](../gba/art/johto-v3/README.md): one continuous tree crown, scenery
composition that preserves backgrounds and animated water, and a broad western
bay/curved beach/northern cliff based on the HGSS map. The existing park, fourth
home and fishing waterfront remain Apocrypha additions. The layout source is
`gba/maps/cherrygrove/town-v3.json`; the older town.json reproduces v1/v2 only.
The isolated ROM builds, all three runtime/save phases pass, native/movement/water
captures were inspected, and the patch passes forward/reverse checks. Latest
package: `tools/vendor/gba/Johto-art-v3-preview.zip`. Review the corrected trees,
scenery and geography next; no unrequested building variants were introduced.
Source and patch are preserved outside production `game/`.

**Johto art revision (2026-09-13):** the owner preferred the generated house and
Center to their first map imports. [Revision 2](../gba/art/johto-v2/README.md)
uses the same generated designs with preserved proportions, 80×80 native pixels
and two shared per-tile building palettes. Its isolated ROM builds and all three
town runtime/save phases pass; captures and movement frames were inspected.
`tools/vendor/gba/Johto-art-v2-preview.zip` is the latest art preview. Old art,
evidence and ROM package remain intact. Review this version before expanding art.

**Johto aesthetic samples (2026-09-13):** the owner clarified that Cherrygrove must
reproduce Johto's visual identity, not simply recolor Emerald scenery. Three HGSS
reference-based house/Center/tree samples now have native GBA assets and a tested
isolated ROM. See [the art sample pack](../gba/art/johto-v1/README.md) for reference
comparisons, in-game captures, prompts, source patch and capacity. These are
proposals awaiting visual review; remaining town art is still the prior prototype.
Production `game/` and Claude's mechanics work were not modified.

**Cherrygrove town follow-up (2026-09-13):** the owner authorized the first town.
An isolated explorable GBA proposal now exists with six enterable buildings,
blossom park, waterfront, player-home stairs and connected route approaches.
See [CHERRYGROVE_GBA.md](CHERRYGROVE_GBA.md) for the preview, source patch,
runtime evidence and exact scope. Porymap's uniform Emerald-format town workflow
now passes open/render/save/rebuild; native FRLG mixed-format editing remains a
separate question. Review/revise this town before expanding map production.
Opening cutscenes, Gold/Kestra/Silver art and starter events are not integrated.

**2026-09-13 owner priority:** qualify maps beyond Hoenn before advancing campaign
design. See [GBA_MAP_QUALIFICATION.md](GBA_MAP_QUALIFICATION.md). An isolated ROM
now runs five appended region fixtures, native Kanto art, collision, NPC warping,
map connections and cold location reloads (ten runtime processes pass). The
editor round-trip, regional town-map/Fly support and full asset budget remain
unqualified. This proof has not been applied to production `game/`.
The owner has story bones through about eight or nine chapters and a gym leader
list; Pokémon placement, trainer teams and level curve remain undesigned.
The mechanics/tutor continuation below describes the separate ongoing work;
it does not override this map-first priority for campaign development.

**M03a-M03d and M04 are implemented and verified.** The ordinary ROM rebuilt
(exit 0) and all eighteen mechanics tests pass. Evidence in `gba/evidence/`:
`m03a-build.json` through `m03d-build.json`, plus `m04-build.json`.

Settled: Gen 5 base stats, abilities, move data and experience yields; ORAS
level-up learnsets; and a tiered move economy whose TM half is built.

**Read [MOVE_ECONOMY.md](MOVE_ECONOMY.md) before touching TMs, tutors or move
distribution.** The owner's design tiers moves deliberately: TMs are the generic
toolkit (100, twenty per region, origin-matched, capped at 85 power, single-use),
while signature moves like Thunderbolt, Ice Beam and the starter ultimates are
**tutor-only and locked to the region that invented them**, bought with trade
goods from a *different* region, trickling in late with the full list post-game.
An earlier same-day build imported B2W2's TM list wholesale; the owner rejected
that. Do not re-import a stock list.

**The next task is the tutor tiers**, which are designed but not implemented.
This is the first piece that genuinely couples to world design, so it cannot be
finished as a data edit. What it needs:

1. Choose which signature moves each region teaches from the candidate pools in
   MOVE_ECONOMY.md. Johto has 10 candidates, Kanto 25, Hoenn 19, Sinnoh 30,
   Unova 19.
2. Design the trade goods: what each region produces, names, how the player gets
   them, and rates. Only the *shape* is approved (common currency for ordinary
   tutors, cross-region goods for signature ones).
3. Implement. `all_tutors.json` is generated by scanning `data/**/*.inc`, so a
   tutor exists only if an NPC script offers it. This is map and script work.

**Place a Fairy tutor early.** Dazzling Gleam is no longer a TM under this design.
Nothing regressed in reachability -- every Fairy-typed species still learns a
Fairy attack by level-up after M03c -- but the breadth is gone until a tutor
exists.

Also open after that: `B_UPDATED_MOVE_FLAGS` and the reserved move pool. Breeding
and Hidden Ability access were decided on 2026-11-20.

**TM capacity is full.** The item enum reserves exactly `ITEM_TM01`-`ITEM_TM100`
and the list fills all 100. Adding a TM means removing one or renumbering every
item id after `ITEM_HM01`. `SaveBlock1` has 284 bytes free of 15,872.

**Vanilla TM rewards were rethemed, not designed.** 18 TMs that vanilla content
referenced are no longer TMs, so 28 files in `game/data`, `game/src` and
`game/test` were retargeted to type-matched survivors to keep the build green.
Those are placeholder rewards; re-specify them when the regions are built.

Three open threads to raise at the right moment, not bundled into one question:

- **Move tutors are still Emerald's 30**, and TM placement in the world has not
  started. M04 settled the TM list but none of the 50 new TMs is obtainable in
  play yet.
- **Hidden Ability access: decided 2026-11-20.** Gifts, Hidden Grottoes and DexNav;
  rare one-way Ability Patch and Ability Capsule; Gen 5 inheritance; official nerfs
  pinned. Grottoes and DexNav still have to be built. See `docs/GBA_MECHANICS_AUDIT.md`.
- **Gym leader and trainer teams.** Weather setters now exist (M03b) and the big
  special attacks hit harder (M03c). No team has been designed around either.
- **Breeding: settled 2026-11-20.** Gen 5 rules plus
  Gen 6 Egg moves, Gen 7 ball inheritance and the 5-IV Destiny Knot; see
  `docs/GBA_MECHANICS_AUDIT.md`. Ability inheritance is Gen 5. Incense is required for baby species again.
  **Egg-move data itself is settled and needs no decision:** it is a single file
  with no per-generation option, and a safety review confirmed nothing
  egg-exclusive on this roster is unbalanced. See
  `gba/evidence/egg-move-audit.json`.
- **Reserved move pool**, recorded 2026-09-12 and expected to integrate with the
  breeding decision above. The owner may grant some currently unreachable powerful
  moves through a deliberately difficult late-game path. Catalogue:
  [RESERVED_MOVE_POOL.md](RESERVED_MOVE_POOL.md) and
  `gba/evidence/reserved-move-pool.json`. The hook already exists --
  `sBreedingSpecialMoveItemTable` in `game/src/daycare.c`, currently one row
  (Pichu + Light Ball -> Volt Tackle). **Read the vault/TM-gap split before using
  the list:** 83 of the 255 unreachable moves are only unreachable because the
  TM/HM list is vanilla, and belong to the TM decision, not behind a reward gate.

**Resolve `species_enabled.h` before judging what is reachable.** Filtering species
by name suffix is not enough: Sirfetch'd, Ursaluna and Basculin White-Striped carry
no form suffix but are compiled out by `P_GALARIAN_FORMS`, `P_GEN_8_CROSS_EVOS` and
`P_HISUIAN_FORMS`. The egg-move review first under-counted egg-exclusive moves for
exactly this reason. Walk the `#if` guards; 787 species entries are compiled in.

**Re-run the Fairy-coverage check for any change to moves, TMs or learnsets.**
M03c nearly shipped a setting that would have left 22 of the 23 Fairy-typed
roster species unable to attack with their own type. The check is: resolve the
Fairy-typed roster from `species_info/` (note the type macros `CLEFAIRY_FAMILY_TYPES`,
`JIGGLYPUFF_FAMILY_TYPES`, `TOGEPI_FAMILY_TYPE1`, `RALTS_FAMILY_TYPE2`,
`COTTONEE_FAMILY_TYPE2`, which a naive `TYPE_FAIRY` grep misses), then intersect
each species' level-up and teachable movesets with the Fairy attacking moves.

Commands from repository root (toolchain is already installed on this machine):

```sh
python3 tools/gba/audit_config.py > gba/evidence/mechanics-config-inventory.json
python3 tools/gba/build.py
python3 tools/gba/build.py --mechanics
```

These checks do not qualify the deferred 30-box system. Do not run concurrent
builds/tests in `game/`. The test wrapper removes its temporary injected source.

How M03a-M03c were implemented, as the pattern to follow:

1. Scan every selector for the setting and resolve it against the proposed value.
   Trace shared macros separately from inline selectors, and check both
   directions: a generation switch can restore something as well as remove it.
   M03b nearly shipped a wrong summary because only the removals were counted.
2. Check what the setting reaches that is outside the Gen 1-5 roster's own data --
   retained Mega forms, Sylveon, the approved Fairy typing. Confirm each is
   actually compiled in under `include/config/species_enabled.h` before treating
   it as an exception, and pin real exceptions in the data file with a comment
   naming the decision.
3. Update `gba/mechanics-profile.json`, regenerate `gba/mechanics-profile.patch`
   from the submodule diff, and confirm `python3 tools/gba/audit_config.py` passes.
4. Add targeted assertions to `tools/gba/mechanics_test.c`, rebuild, run the
   tests, and write a new `gba/evidence/` record. Do not edit older evidence.

## Settled requirements: do not reopen

- GBA ROM, Gen 3 2D graphics, `rh-hideout/pokeemerald-expansion`; DS is archived
  fallback only. Five regions: Johto, Kanto, Hoenn, Sinnoh, Unova; 20 sanctioned
  badges; story/world roughly ten years later. No new maps/art in this phase.
- Owner handles story, creative direction and review. Agents perform routine
  production, coding, tooling, tests, asset cleanup and revisions.
- Gen 1–5 roster plus explicit Sylveon; existing Pokemon visuals. Canonical Fairy,
  late-game Mega, custom Terra confined to the final gym leader and Shadow to
  Wes's gym. Terra/Shadow are fixed additional type identities, not transformations;
  no invented matchups, third type slots, or unapproved new systems.
- Familiar party/PC interactions, target 30 boxes / 900 slots, ordinary persistent
  saves. Production currently has **14 boxes**, not 30.
- M01: Gen 4–5 per-move physical/special split, pinned `GEN_5`.
- M02: Gen 5 EXP scaling/division, held-item Exp. Share, trainer bonus, no catch
  EXP, no delayed-evolution bonus or whole-party automatic sharing. Applied.
- M03a: Gen 5 species base stats with Sylveon/Mega exceptions. Applied and verified.
  Mega Alakazam is pinned to its canonical 105 Sp. Def; Sylveon needed no change.
- M03b: Gen 5 species abilities with eighteen owner-chosen exceptions. Applied and
  verified. Kept present-day: the four weather setters and their families,
  Koffing/Weezing Neutralizing Gas, Gallade Sharpness. Overridden away from the
  Gen 5 restoration: Gengar Cursed Body, Litwick line Infiltrator. Gen 5 stands
  where it restores and the owner did not override: Zapdos Lightning Rod and the
  legendary beasts' absorbing hidden abilities.
- M03c: ORAS level-up learnsets and Gen 5 move power/accuracy/PP. Applied and
  verified. Learnsets are deliberately **not** Gen 5: that would strand 22 of 23
  Fairy-typed species with no Fairy attacking move. Mr. Mime is given Dazzling
  Gleam at 44. `B_UPDATED_MOVE_FLAGS` is deliberately still inherited.
- M03d: Gen 5 species experience yields. Applied and verified. ~190 roster species
  worth ~10% less; no exception pin was needed.
- M04: tiered move economy. 100 single-use TMs, twenty per region, origin-matched
  and capped at 85 power; signature moves excluded and reserved for origin-locked
  regional tutors gated behind cross-region trade goods. TM half built; tutor
  tiers designed only. See MOVE_ECONOMY.md.

Authoritative decisions: [FOUNDATION_DECISIONS.md](FOUNDATION_DECISIONS.md).
Detailed applied settings and remaining options: [GBA_MECHANICS_AUDIT.md](GBA_MECHANICS_AUDIT.md).

## Completed work and exact evidence

| Work | Result / where to look |
| --- | --- |
| DS deprecation | Original 45 documents preserved with checksums in `archive/gen4/snapshot-manifest.json`; archive index explains selective recovery. `.rgignore` avoids routine context loading. Donor trees retained. Do not preload archive. |
| Toolchain | Pinned expansion `expansion/1.17.0`, commit `e8bd1cd7b03fc032ea37e3ecd38b379b5d01a1e7`; ARM GCC 14.2.1 toolchain and mGBA installed. Reproduction/limits in GBA_BASELINE.md and `tools/gba/toolchain.json`. |
| Roster profile | Later families/unapproved forms disabled; Gen 1–5, Sylveon and retained Mega forms preserved. `gba/roster-profile.patch`. Roster-only benchmark linked ROM ~18.65 MiB, ~13.35 MiB headroom; historical measurement, not a five-region fit guarantee. |
| Ordinary save qualification | All 420 current PC slots, party/story and a fresh-process flash reload passed. This proves current 14-box baseline only. Historical evidence in `gba/evidence/roster-*.json`. |
| Storage prototype | Isolated 900-record page store passed native/GBA tests, 1,408 simulated interruptions plus two controls, ~4,236-byte ARM workspace. Seven changed pages max per atomic transaction; roughly 2-second unoptimized three-page commit. Not integrated. See GBA_STORAGE_PROTOTYPE.md only when this topic returns. |
| Mechanics audit | All config headers except separately qualified species roster inventoried. Initial 12 corrections restore approved scope, including PC healing, trainer-battle restrictions, Fairy chart and no affection bonuses. Human summary in GBA_MECHANICS_AUDIT.md; don't preload the large inventory JSON. |
| M01 category split | Explicitly pinned; ordinary build passed. `gba/evidence/m01-build.json`. |
| M03a base stats | `P_UPDATED_STATS = GEN_5`; ordinary ROM builds and **all ten mechanics tests pass**. `gba/evidence/m03a-build.json` records ROM/source/log hashes and the full selector audit: 76 of 191 selectors moved to the B2W2 value, the 113 `>= GEN_2` selectors kept their post-Gen-1 branch, shared stat macros were traced individually, and all 98 Mega entries were scanned. Mega Alakazam was the only retained Mega the selector reached and is pinned to 105 Sp. Def; Sylveon has no selector. This is a resolved-selector audit plus sampled runtime assertions, not an exhaustive per-species historical database audit. |
| M04 move economy | 100 TMs, twenty per region, origin-matched, single-use; ordinary ROM builds and **all eighteen mechanics tests pass**. `gba/evidence/m04-build.json` and `docs/MOVE_ECONOMY.md`. Records the engine limits found (the `ITEM_TM01`-`ITEM_TM100` ceiling, and the truncating block comment inside `FOREACH_TM`), the measured save cost (SaveBlock1 15,412 -> 15,588 of 15,872), and the retheme of 18 dangling vanilla TM references. |
| M03d experience yields | `P_UPDATED_EXP_YIELDS = GEN_5`; ordinary ROM builds and **all sixteen mechanics tests pass**. `gba/evidence/m03d-build.json`. 514 of 814 selectors unaffected, 300 fall to the B2W2 value, reaching ~190 roster species at a uniform 0.90 ratio. First M03 decision needing no exception pin. |
| M03c learnsets and move data | `P_LVL_UP_LEARNSETS = GEN_6`, `B_UPDATED_MOVE_DATA = GEN_5`; ordinary ROM builds and **all fifteen mechanics tests pass**. `gba/evidence/m03c-build.json` records the Fairy-coverage resolution per candidate learnset file (Gen 5: 22 of 23 stranded; ORAS: 6, all babies or covered by a pre-evolution) and the move-data audit (133 moves, 169 selectors, no move left with zero power/accuracy/PP, no Fairy move touched). |
| M03b abilities | `P_UPDATED_ABILITIES = GEN_5` with eighteen pinned exceptions; ordinary ROM builds and **all twelve mechanics tests pass**. `gba/evidence/m03b-build.json` records the selector audit: 91 of 134 selectors are `>= GEN_4` and unaffected, 25 take the B2W2 set, 18 are owner exceptions. No Mega, Gigantamax or Sylveon entry carries an ability selector. |
| M02 experience | Ordinary ROM built; **all seven mechanics tests pass**, including five experience tests. `gba/evidence/m02-build.json` has ROM/source/log hashes. Tests check catch rewards, level scaling, held-item sharing/nonsharing, exact participant division, trainer bonus without delayed-evolution bonus, plus Fairy and trainer item-theft regressions. |

Current profile checks 25 settings (23 differ from upstream; two retained
Exp. Share settings are checked unchanged). The mechanics patch also carries
non-config engine edits: the M03a/M03b species pins, the M03c Mr. Mime learnset
pin, and the M04 TM list, bag capacity and item entries. `tools/gba/mechanics_test.c` is the
tracked runtime fixture. Initial fixture mistakes were corrected: ordinary
trainer theft must use AI trainer battles, not recorded-link singles; when a
fixture sets Speed explicitly, every Pokemon requires an explicit Speed.
The existing linker RWX warning is recorded; do not claim warning-free or release
certification. No full gameplay/menu playthrough has been performed.

Historical build evidence contains hashes of the sources **at that stage**.
Do not overwrite it to make hashes match later changes. The config inventory is
a current reproducible snapshot, not a substitute for runtime tests.

## Deferred and unresolved work

- **Save/autosave research is explicitly deferred by owner.** The page-store
  prototype's limits are not proven universal GBA limits. No automatic checkpoints,
  custom emulator requirement, or save-behavior change is approved. If revisited,
  desired autosaves rotate separately, preserve the last manual save until manual
  replacement, and complete in under a second. Retention/device details unresolved.
  Do not reopen it merely because another agent starts a session.
- Abilities/Hidden Ability availability; learnsets/move power and later Fairy move
  availability; species EXP yields; exact breeding/item rules and convenience UI.
  Gen 5 graphics/categories/EXP/stats do not approve all of these by implication.
- Exact damage/status/weather generation settings still mostly inherit Gen 9.
  Do not globally redefine `GEN_LATEST`.
- Mega eligibility and story unlock; Terra/Shadow matchups, moves and assignments.
  Disabling form assets does not globally disable Z-Move/Dynamax/Tera activation
  code. A future production eligibility/content audit is still required.
- Solo trade evolution alternatives exist in upstream tables (e.g. Linking Cord),
  but their availability is unapproved. Reusable TMs remain a separate choice.
- Once mechanics choices are settled, plan stable campaign flags/variables,
  20 badges and five-region travel identifiers. Preserve engine flags and optional
  event independence. Save-dependent integration awaits storage qualification.
- Validate map/tool constraints before any visual pilot. Porymap/Poryscript/
  Porytiles/Aseprite-compatible workflows are chosen direction, not proof every
  dependency is installed or every import path is qualified.

## Preserve this workspace

There is substantial uncommitted work from this conversation and preexisting
work. No commit or push was made during this handoff. Inspect status first;
never reset/clean the tree or blanket-stage unrelated paths.

`game/` is a pinned submodule with roster/mechanics edits. The parent patches are
its reproducible source of changes. `roster-profile.patch` covers
`include/config/species_enabled.h` only. `mechanics-profile.patch` covers the
three config headers plus the M03a Mega Alakazam stat pin in
`src/data/pokemon/species_info/` (the M03a Mega Alakazam stat pin and the M03b
ability exceptions, currently in the gen 1, 3 and 5 family files) and
`src/data/pokemon/level_up_learnsets/` (the M03c Mr. Mime pin); regenerate it with
a plain `git -C game diff` over exactly those paths after any mechanics change. On a
fresh clean pin, use:

```sh
python3 tools/gba/profile.py apply
python3 tools/gba/profile.py apply --profile mechanics
```

Do not apply again in this already-patched checkout. Use `git apply --reverse
--check` to verify a patch is present without removing it. Preserve unrelated
dirty `disasm/pokeheartgold`, `tools/omni/`, `tools/omni-editor` and other existing
work. The staged submodule/gitmodules additions predate this handoff. Avoid
committing ROMs, saves, binaries or ignored toolchain/log directories.


## Azalea exterior — 2026-10-18

Owner moved this thread to Azalea; leave Route33 refinement to the other thread.
New exterior engine source: `codex/azalea-town` at `a322750485`, based on
`eb15d89234`; source/evidence entry: [Azalea](../gba/art/azalea-town/README.md).
Hub evidence branches from main, without altering Route33 evidence. Map ID50
appended; no prior IDs or unrelated art changed. HGSS overview registered at
+64,+16; shared Center/Mart/gate/trees/props, native terrain, missing local
Azalea architecture. Porymap/native2112-cell equality, full tree footprints,
headless movement/ledges/barriers/closed approaches and ordinary save/reload/
Continue verified; a copied prior Route33 save remains compatible. Source is
authoritative: never replay first-authoring tools over the committed map.
Interiors, Slowpoke Well descent, Ilex/Route33 connections and campaign actors
remain pending; visual approval stays with the owner.

### Azalea individual house cleanup, 2026-10-18

Engine `codex/azalea-town` commit `76a8e5f16b` refines Kurt’s house and the southeast house separately. Evidence and full commit are in `gba/art/azalea-town/README.md`; per-house before/after images are under its evidence directory. The guarded `tools/gba/maps/azalea_town/house_cleanup.py` is a narrow direct native patch against the preserved a322750485 baseline, not a layout generator. Two redundant house outline shades were consolidated to restore violet window glass without spending another palette. Southeast vents, chimney and stray cutout edges are corrected. Porymap/native RGB match, unchanged collision/elevation, zero changed pixels outside the two house regions, and headless walking/save/cold-reload/Continue pass. Route33 and shared building/tree art are untouched. Exterior only; interiors and adjacent-map integration remain pending.

Kurt-only eave follow-up: `8beab42d99def1e39eb37ba076e837d1be13da31` on codex/azalea-town. Attached log fragments removed and side smoothed; separate logs and owner-approved regular house untouched. See azalea-town/evidence/kurt-edge-before-after.png and guarded kurt_edge_cleanup.py. Native/Porymap and headless save/reload pass.

Kurt structure follow-up: engine `0c0d2cff899438dcf0663762c2b2675e8d6cea5c` restores clipped upper roof and full left column/stone footing. Current comparison: `gba/art/azalea-town/evidence/kurt-structure-original-current.png`. Narrow guarded native patch `kurt_structure_cleanup.py`; no collision or visible outside-house changes. Porymap/native and headless save/reload pass. Regular house remains approved and untouched.

Kurt roof correction supersedes rejected structure patch: `e365b1821260897eea1463485fdadea741658510`. User rejected the additive yellow extension over the old outline. `kurt_roof_rebuild.py` replaces the whole upper section using clean HGSS same-plane thatch donors, excluding canopy colors; retains central ridge and a single outside border. Current comparison `gba/art/azalea-town/evidence/kurt-roof-original-current.png`; owner visual acceptance pending. No visible changes outside the upper roof; Porymap/native and headless save/reload pass.

Kurt texture/contrast pass: engine `d822306675e15abe67c85235d9faf8d6e676d449`. Same roof silhouette, isolated thatch speckle cleanup, original crossed-log gray facets restored with existing native charcoal palette and separated native layers. Source/previous/current close-up `gba/art/azalea-town/evidence/kurt-texture-detail.png`; guarded patch `kurt_roof_texture.py`, baseline e365b18212. No changed palette, collision or visible pixels outside the roof. Porymap/native plus headless save/reload pass. Owner visual approval pending.

Kurt property growth proposal: `38200410b559a842e4b4c7ef17e5dc8e77164f9a` on codex/azalea-town. User refined the initial lower-thatched-wing idea into a kiln/chimney and tight end-facing logs. Current assets: kurt-kiln, kurt-firewood; original house exact. Two whole trees removed and side-yard path connected. Current review `gba/art/azalea-town/evidence/kurt-property-current.png`; before/after and runtime frames alongside. 995 glyphs, 412 metatiles, 13 unchanged palettes; 40 native files reproduce from d822306675. Porymap/native, side-yard/wall/pile/forest collision, save/cold reload/Continue and copied previous save pass. Exterior design only, owner visual review pending. No Route33 changes. Prior thatched-wing proposal and all baseline source are preserved in source/kurt-extension/.

Slowpoke Well/gate repair: engine `d41fc5718c2205cc284792d7c2a5849549ecd73e`, codex/azalea-town. Complete shared R02 structures now use matched 24px outer / tapered lower /16px inner courses, corrected side/corner orientation, complete gray stairs and a lower down-only return. Five full trees behind the gate plus a short lower rail and correct front-wall collision seal both bypasses; approach remains open. Current comparisons in azalea-town/evidence/well-repair-comparison.png and gate-repair-comparison.png. Porymap/native, both stair axes/directions, wall/ledge/barrier checks, saves and copied older save pass;40 native files reproduce. Kurt unchanged. Source/input snapshots and guarded well_gate_art/install.py retained. IMPORTANT: static Azalea now uses all1024 tile slots; both callbacks NULL and events/warps empty. Repack <=1008 before adding animated doors (field_door reserves last16). Interiors remain pending; owner visual acceptance pending.


Current Azalea correction supersedes the rejected d41 well art and its tile-budget note: engine `9de3b41845`, codex/azalea-town. Whole shared16px rock modules replace stretched24px/tapered12/8px faces. Authored relative contour plan and measurements: azalea-town/source/well-elevation-rebuild/elevation-plan.json; visual review: evidence/well-elevation-plan.png and well-elevation-comparison.png. Levels are overview-inferred, not decoded DS data; northern slope is quantized, existing stair placeholders retained. Lossless private-bank packing now987/1008 static glyphs,21 spare plus full16-door reserve. NULL tileset callbacks do not protect field_door’s reserve. No visible changes outside well; gate/Kurt exact. Porymap/native, headless movement/barriers/save/Continue and copied d41 save pass. All42 tracked native source files reproduce. Rejected drafts retained. Owner visual acceptance pending; interiors/connections unwired.


October25, fresh well scene supersedes ALL previous well geometry/positive-level plans: engine **4d8fbbfa033a4703a3df5df4d6751c07fed10f4b**, codex/azalea-town. Authority is now decoded HGSS mesh/materials/permissions, header74 area4, matrix[12,14], native=HGSS+(-1,+7). Town Y1, court Y-2 => relative-3. Original spiral access restored; invented southern stairs removed. Existing Blackthorn/Mahogany directional native rock modules in Johto palette, T01 forest, shared ground/props; original tiny stone decoded. Current review: azalea-town/evidence/well-scene-comparison.png, well-scene-grid.png, well-scene-heights.png, well-scene-corners.png; source/well-scene/ledger.json. All102 wall cells,332 collision cells (three closed well entrance exceptions), native/Porymap/shared assets, roots/canopies, headless spiral both directions/gates/saves/Continue and copied9de save pass. Native art,42 tracked native files and raw HGSS-derived height/material arrays reproduce.992 static tiles,16 spare +16-door reserve,445 metatiles,13 unchanged palettes. Other buildings/Kurt/gate exact; only five engine source files change. Rejected annotation images/layouts remain historical. Interiors/connections unwired; owner visual approval pending.
## 2026-10-15 — Union Cave first floor

Owner moved from Route32 to Union Cave. First-floor reconstruction replaces the small entrance proof room, preserving map/layout IDs and the Route32 exterior. Engine `codex/union-cave-1f`, commit `6abf7e84e27828356c1bb390b048611c1997d4e4`, depends on Route32 PR #8. Evidence/tooling: `codex/union-cave-evidence`; read [the cave review](../gba/art/union-cave-1f/README.md). Hub main has the required all-model map workflow; this task applies it.

Actual HGSS overview registered at 1:1 to 34x60 cells, separate floor/rock/water/void/foreground and foot collision. Original characters/items removed with context-specific wall/shore repairs. Private five-palette tilesets use 1008 static glyphs and 924 metatiles; no shared art/Route32 edits. Complete connected stalagmites retain dark centers; only base rows block, heads draw above the player. Region-map section appended for Union Cave/Johto; existing named location IDs preserved, generated NONE/COUNT terminal sentinels advance.

Local build, actual Porymap pixel equality, Porytiles representative material round-trip, 218 native runtime observations, Route32 entry through both cells and return, full main passage, blocked rock/water/roots, foreground overlap and fresh save/cold reload/title Continue pass. A copy of the preceding Route32 proof save also reloads/continues. Original saves untouched, no ROM/save/tool binaries committed, no desktop game. Material audit exposes 25 RGB-majority disagreements in mixed shore, shadow, prop, staircase and exit cells; do not claim 2040 exact visual matches. Source is visually traced, not DS collision. Prior room and original reference preserved. Source generators are provenance, protected by owned-file guard; do not replay over owner edits.

Review remains with owner. B1F/B2F, Route33 exterior wiring, encounters/campaign actors, dynamic cave water and campaign Surf/field-move qualifications remain pending. Old proof saves inside the replaced 14x12 cave room are not automatically migrated to the new geometry.

Union Cave PR #9: exact landing on `(28,19)` and walking onto `(28,18)` are tested through both Route32 doorway cells; interior exit uses the native south-arrow behavior, not an animated house door. Latest native gameplay evidence includes this correction.

## 2026-10-15 — Union Cave detail refinement and both basements

Owner liked the first pass and requested precise entrances, accurate rock shapes,
wall/ground/water transitions, then both other floors. Engine work is pushed on
`codex/union-cave-1f` at `de6922a964721aceb11147bcac6acadc477d4538`, draft PR #9;
evidence remains `codex/union-cave-evidence`, draft PR #13. Read the current
[shared cave review](../gba/art/union-cave-1f/README.md), with links to B1F/B2F.
This section supersedes the previous first-floor-only limitations above.

Complete foreground rock silhouettes now retain their dark cores instead of
being turned into floor or approximate glyphs. Beige boulders, lighted entrances,
shore/outside boundaries and clean native Emerald ladder art are protected in
packing. Six private palettes per floor; shared Cherrygrove and Route32 unchanged.
All native backgrounds remain opaque; layered Porytiles round-trips pass on each
floor. Background interior texture reuse remains explicit, not pixel-exact art.

Actual original HGSS event records are preserved. The beige formations previously
mistaken for stairs are boulders. The working native pairs are 1F north `(5,5)` ↔
B1F main `(31,35)`, 1F water-separated south `(7,57)` ↔ B1F lower west `(4,48)`,
and B1F lower east `(29,46)` ↔ B2F northwest `(4,5)`. Image scenes are projected and
cropped: DS world X/Z cannot be pasted into the 16px screenshot grid. Registration
uses original warp anchors and actor/item/branch-end landmarks; accepted first-floor
proportions remain. B1F is 36×52; B2F 40×47, with eight bottom padding pixels.
Existing map/layout/named-section IDs remain; B1F/B2F append as group80 maps47/48.

Native water was corrected to collision0/elevation1 with MB_POND_WATER; ordinary
land is elevation3. Earlier walking-only proof did not qualify Surf. Two B2F low
shore lips are walkable banks, preserving actual landing access. 5,792 cells audit
against the reviewed model with no physics/layer errors; actual Porymap exports
match all three floors pixel-for-pixel. 398 native observations across nine phases
cover original walking barriers, all stairs both ways, controlled existing-engine
Surf movement/disembark, and separate normal 128KiB saves/cold reload/title Continue
on every floor. Copies of preceding cave and Route32 proof saves also load and
Continue. Original saves untouched, no desktop game and no ROM/save/tool binaries
committed. Visual acceptance remains with owner.

Preserve `source/previous-6abf7e84/` and `evidence/previous-6abf7e84/`; current
commands are `trace.py`, `trace_basements.py`, `refine.py`, `register_floors.py`,
`runtime_all.py`, `review_all.py`, `publish_all.py`. Old first-pass packer is guarded
against reverting expanded cave work. Fingerprints protect current owned source;
exact preserved baseline can be used only for authorized isolated reproduction.
Do not replay provenance over owner edits.

Still pending: Route33 exterior; upper Alph transit rooms named by DS warps but
not pictured in these references (two B1F markers intentionally unwired); Strength
pushing (barrier retained); water animation; campaign actors/items/Lapras/encounters
and Surf badge/party activation. Proof Surf setup initializes existing engine state
on water; it does not grant campaign progression or claim field unlock coverage.

## Union Cave correction — 2026-10-15, southern rim / stone steps

Engine `ab04d9792ea5c36233a3ef2ff0c410b46b6658b6` on `codex/union-cave-1f`, pushed; draft PR9 remains
against apocrypha with Route32 PR8 as its dependency. Hub evidence stays on
`codex/union-cave-evidence` / draft PR13; never push map work directly to main.
See `gba/art/union-cave-1f/README.md` for current renders and exact commands.

Owner rejected a literal north-to-south entrance paste: the local southern rim
baseline differs by four pixels and the northern west corner turns downward.
The replacement fits the approved light to the southern baseline and rebuilds
straight shoulders/full rim, with no copied back wall, hanging pillar or stacked
border. Northern protected 48x32 threshold artwork stays pixel-identical.
All eight markers now use actual HGSS Union Cave d_level01 stone-step textures,
not Emerald wooden ladder art. Original source textures/provenance are retained.
Rocks/walls receive bounded same-material shading cleanup. Native substitution
is now constrained by exact material masks and shared wall palette ramps.
3,448 wall-containing cells have coordinate-labelled reference/native sheets;
all 23,168 actual background quadrants validate their tile bytes/material masks.
The 5,792 collision/elevation cells, warp IDs, room layout and shared art stay
unchanged. Finite interior texture approximation remains explicit.

Local build, Porymap equality, three Porytiles layered round-trips and 405
native observations pass, including all three stairs both ways, water movement
and disembark, fitted southern threshold/barrier, and separate 128KiB saves / cold
reload / Continue on each floor. Three prior proof-save copies reload/Continue;
originals untouched. Byte-identical repeated packing verified across 117 files.
No desktop game or ROM/save/tool-binary commits. Visual acceptance remains owner
review; CI status must be checked separately, not inferred from the local build.

Preserve all `previous-de6922a/` source/evidence snapshots and older 6abf snapshots.
For isolated reproduction of THIS correction use exact de6922a + polish.py then
refine.py on each floor; do not run the old trace/register sequence afterwards.
Guards reject owner edits. Source native layouts remain the editor authority.
Route33 exterior, unpictured Alph rooms/two unwired markers, Strength pushing,
animated water and campaign content/Surf unlock remain separate pending work.

## Basement finish review and shared cleanup rule — 2026-10-15

Owner approved the first-floor entrance as the quality benchmark and requested
the same visual review for B1F/B2F plus a standing AGENTS.md rule and an outdoor
refinement prompt. Both floors already had the material/palette cleanup; this
follow-up adds 20 focused original/before/native corner regions, 2,109 wall-cell
coverage and 18 fresh controlled native camera sites. Ordinary saves also pass
in the fresh review. Controlled camera placement is not a traversal claim.

The review found remaining trainer pixels in the B1F corner at cells (23,16) /
(23,17): the old raw donor touched an actor boundary. Final repair cleans 29
pixels in unique native glyphs 708/712, preserving the entire face/base ramp.
Current source `988e0287216410698481d313e73d6cf99f650b76` on codex/union-cave-1f; net change
from ab04d979 is only the private B1F secondary tiles.png. B2F and first-floor
source, all layout/collision/elevation entries, palette/metatile IDs and warps
remain unchanged. Build, actual Porymap equality, native material/physics and
B1F Porytiles checks pass; the full 405-observation stair/Surf/per-floor-save
tour was rerun. Three prior proof-save copies still reload/Continue.

Use direct native edits as authority. B1F native-edit-lock blocks replay of the
packer and polish generator. Reproduction: fix_b1f_junction.py on an isolated
exact ab04d979 baseline; previous-ab04d979 preserves editable source. Reproduced
output matches all 117 final native files with palette line endings normalized.
See the updated cave READMEs, finish-review/ findings and exact source/ROM hashes.

The cleanup standard and outdoor prompt are being published as shared hub main
rules (AGENTS.md, GBA_MAP_RECONSTRUCTION.md and GBA_OUTDOOR_REFINEMENT_PROMPT.md),
with the feature branch brought up to date afterward. Preserve existing Grok
rules and owner layouts. Specifically verify donors are actor/item-free across
their full bounds, not only at the sampled center. Owner acceptance for basement
visuals remains pending. Previously documented Route33/Alph/Strength/campaign/
water-animation limits remain. No ROMs, saves or tool binaries committed.

## Owner stair and wall/cap correction — 2026-10-15

Latest source `fc1017fecad147879de460fcb9727ff63862598b`, pushed on codex/union-cave-1f / draft PR9.
The owner rejected the added floor stair squares and the broad simplified
wall/cap shading. All eight floor markers are now removed; restore ordinary
ground there. The ORIGINAL embedded stairwells carry the six wired entries:
1F(4,5) <-> B1F(32,35), 1F(8,57) <-> B1F(3,48), B1F(30,46) <-> B2F(3,5).
Warp pair IDs/destinations and map/layout IDs are stable. Exactly six formerly
blocked cells open for the real stair entries; all other collision/elevation
stays unchanged. Extra represented B1F stairs stay unwired and blocked.

Original textured native HGSS wall/cap appearance is restored from de6922a;
keep its detail and 14-shade wall ramp instead of broad flattened bands. Mixed
wall/ground/water edges share exact wall shades in banks 6-9; bank10 preserves
local original 24x16 upper-tread/head joins. The accepted southern light/rim and
B1F actor-removal fix remain. All prior source/evidence is retained under
previous-988e0287 and older snapshots. Direct native source is authoritative;
never replay the old packers. New guarded isolated provenance is the sequence
restore_reference_finish.py + blend_reference_caps.py + patch_embedded_stair_heads.py
from exact 988e0287 with a read-only de6922a reference. Reproduced output matches
126 owned source files with palette line endings normalized.

Local build, actual Porymap equality, three Porytiles RGB/alpha checks and 420
native observations pass: all stairs both ways, surrounding blocked walls,
unwired stairs, Route32, Surf/disembark, southern threshold and per-floor normal
128KiB save/cold reload/Continue. Three prior proof-save copies still load and
Continue. Fresh controlled native framing covers 18 basement positions; this
is separate from traversal proof. See current cave READMEs and source/ROM hashes.
No desktop game or ROM/save/tool-binary commits. Latest visuals require owner
review; CI is separate from local verification. Route33, remaining transit
destinations, Strength pushing, water animation and campaign/Surf unlock remain
pending. Shared main AGENTS cleanup rule and outdoor prompt are published after
this correction so future instances retain original texture treatment, align
real stair warps and perform local close-up review. Preserve existing Grok rules.

## Route33 detailed first pass — 2026-10-15

Owner accepted current Union Cave for now and requested the next route with all
AGENTS rules applied before presenting a draft. Route33 is built in a new source
worktree/branch `codex/route33-hgss`, head `224ee13c392888780bdcaeb7053487f42a9ab731`,
engine PR10, dependent on UnionCave PR9/Route32 PR8. Preserve all earlier worktrees.
Actual HGSS overview is the geography authority, origin0/0 at16px, native34×29.
Private route art retains original cliff contours/cap texture, accepted Cherrygrove
full trees/ground, coherent grass, native Emerald directional ledges, two boulders,
apricorn silhouettes, fitted cave threshold and rain. Separate material/physics
ledgers and original/native/close-up/gameplay sheets are in gba/art/route33-hgss.
Only UnionCave's unique south threshold behavior and appended warp3 change there;
all cave artwork, layout/collision and existing warp pairs remain untouched.
Native map ID49 is appended. Local build,986-cell Porymap/ledger checks, representative
Porytiles RGB/alpha, headless travel both ways, directional ledges/barriers/grass,
normal saves/cold reload/Continue and a copied prior cave save pass.52 source files
reproduce. No ROM/save/binary commits. CI/visual acceptance remain separate.
Azalea approach stays closed until the town exists. Apricorn harvest, actors,
encounters/sign dialogue/campaign are not introduced. Flower decoration simplified;
eastern inaccessible water framing static. Native source is now the editor authority;
never replay provenance packers over it. Shared main map rules remain in force.

## Route33 rejection, rollback and source-matched correction — 2026-10-16

Owner rejected the broad first correction and explicitly directed a return to the
prior map with tile-by-tile HGSS visual matching. Reverted39cb3e5d/b1c633b9/87934186
at515d80c7. Current source214e38cfb94309965e0cc58d09460e58737e00a6 on
codex/route33-hgss / PR10 preserves224ee13c mountain geometry, cap/wall textures,
collision/elevation and original tree positions. No custom enlarged cap, repeated
extended wall or extra trees from the rejected revision remain. Do not revive them.

Owner supplied hub3d593788873f5e3446e2d032764bc1b43c1ffcbc. Read its AGENTS object
rule and gba/art/johto-common/trees/scenery catalogs. Current route inputs are
unchanged locked T01/T03/T04 and L11/L12/L13 masters from that commit, with local
terrain beneath; two land boulders are clean HGSS source cutouts. Full tree checks
passed in the pinned read-only checkout; local selected-master hashes pass.
Do not restore superseded tree cutouts. RGBA masters remain unchanged;19combined
Apricorn shades merge to15in the route native bank. Existing interaction IDs stay.

Only BG edits: gray in the visible original arch -> black, and actual source
coast/foam pixels in x504:512. reference-scope.json verifies zero native background
changes outside these bounds and zero collision/elevation changes across986cells.
Actual Porymap/native equality, Porytiles RGB/alpha,25native observations and fresh
save/cold reload/Continue pass. Prior224ee13c route-save copy loads/Continues;
original unchanged.11repair files reproduce from224ee13c with guarded
match_reference_cells.py, not the initial map generator. Maxglyph987;414metatiles.
See original/restored/current comparison and specific source/native close-ups.
No ROM/save/tool binaries committed. Azalea, actors/encounters/dialogue/campaign,
Apricorn harvest, flower detail and animated inaccessible sea remain as documented.
This is a corrected proposal, not owner visual acceptance or a CI-green claim.
