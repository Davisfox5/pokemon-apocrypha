Current terrain review: [Routes 38/39 from original texture grids](../gba/art/route38-39-native/README.md). Fresh HGSS renders and 8px material registration; accepted Cherrygrove ground and shared terrace kit; source `cbb5a4d0`, PR #41. 798 boundary probes, stairs/ramps/connections and ordinary/legacy saves pass. Terrain only; exterior exits pending. Previous drafts preserved.
Current Olivine work: [native exterior from Gen 3 elements](../gba/art/olivine-elements/README.md), engine branch `claude/olivine-city` on `claude/cianwood-city`. Second pass after the owner's first review (objects without backgrounds, rock corners, Cherrygrove's trees). One 64x64 map on its own primary derived from CherrygrovePrimary, with its own sea animation callback (the town needs about 860 tiles); interiors other than the Center and Mart and connections unbuilt; owner acceptance pending.
Current Cianwood work: [native exterior from Gen 3 elements](../gba/art/cianwood-elements/README.md), engine PR #27, second pass after the owner's first review (buildings at C06's angle, rounded shore corners). One map on CherrygrovePrimary; interiors other than the Center and connections unbuilt; owner acceptance pending.

Current Blackthorn work: [native exterior from Gen 3 elements](../gba/art/blackthorn-city/README.md), engine PR #26. One map on CherrygrovePrimary; Gym, houses and connections unbuilt; owner acceptance pending.
Current Cianwood work: [first native HGSS-based exterior](../gba/art/cianwood-city/README.md), engine PR #25. Exterior and shared Center verified; other interiors/connections and owner acceptance remain pending.
Current Olivine exterior: [native inward-corner and coastal-tier correction](../gba/art/olivine-city/evidence/corner-revision/README.md). Engine `0e47f9cc`, draft PR23. Corrected15 inward joins; removed extra lowest coastal tier; retained approved straight/external faces. Actual Porymap/gameplay/save proof; owner review pending.

Current Goldenrod exterior: [HGSS/native city review](../gba/art/goldenrod-city/README.md). Engine `codex/goldenrod-city` (`eb63c24c`), draft PR #20; native tiles, approved carnival boardwalk, continuous camera views, original-reference grids and gameplay/save evidence. Interiors/adjacent routes/train service remain unwired; hosted CI is blocked because Actions is disabled.

Current Cherrygrove work: [B/C/E detail refinement](../gba/art/cherrygrove-synthesis/README.md). Latest revision centers the Pokemon Center doorway/animation, runs dirt to the dock, and uses tighter wall footprints with native roof overlap.

Accepted New Bark laboratory: [native Johto refinement](../gba/art/johto-native-refinement/README.md). Preserve the lab; the Cherrygrove reference question is resolved by the B/C/E synthesis above.

Current Johto correction: [connected routes, expanded New Bark and terrain cleanup](../gba/art/johto-synthesis/README.md). This supersedes johto-cohesion; retain earlier drafts as references. The latest revision uses standard Emerald directional rock, nearby jump ledges and original gray Mossdeep stairs on Route 31’s divider/southern rim and Route 30 connection. The moved pond and all collision/behavior/ground cells are preserved.

# Read only what the task needs

Startup: root AGENTS.md plus this index. Choose one route below; do not preload
all linked documents. Foundation choices are settled. Historical DS evidence is
optional, never part of routine startup.

| Task | First read | Expand only when needed |
| --- | --- | --- |
| Any map building, reconstruction, extension or refinement — all models | GBA_MAP_RECONSTRUCTION.md | Required original-reference grid, separate material/traversal checks, native visual review; supplements existing Grok rules; owner-accepted rock terrace level method (counted from the original's heights, contour audit, `tools/gba/maps/route32_native/levels.py`) |
| Any map building, reconstruction, extension or refinement — all models | GBA_MAP_RECONSTRUCTION.md | Required original-reference grid, separate material/traversal checks, native visual review; supplements existing Grok rules |
| Complete Routes 38 and 39, fresh rebuild (October 25) | ../gba/art/routes3839-complete/README.md | Original HGSS, full outdoor architecture, private shared native banks; branch codex/routes3839-complete; prior terrain attempts superseded; visual review pending |
| Azalea Town exterior / HGSS reconstruction | ../gba/art/azalea-town/README.md | Separate codex/azalea-town branch from eb15d89234; shared service buildings/trees, local town architecture, native exterior review; interiors and connections pending; Route33 untouched |
| Azalea Town exterior / HGSS reconstruction / fresh decoded HGSS well reconstruction, signed depths and992-tile packing | ../gba/art/azalea-town/README.md | Separate codex/azalea-town branch from eb15d89234; shared service buildings/trees, local town architecture, native exterior review; interiors and connections pending; Route33 untouched |
| Route33 south of Union Cave / exposed cliff and depth review | ../gba/art/route33-hgss/README.md | PR10 at74e91ff1; trees intentionally absent, reserved forest barriers retained; completed ddafe9de masters with24px mountain rises; prior6e4d pass rejected |
| Union Cave interiors / stone stairs, fitted entrances and wall cleanup | ../gba/art/union-cave-1f/README.md | Original references plus DS warp topology; restored textured wall/cap joins, actual embedded stair warps, fitted southern rim, three stair pairs, native Surf and per-floor saves; Alph transit rooms/Route33 pending |
| Outdoor Johto visual refinement / prompt for another Codex instance | GBA_OUTDOOR_REFINEMENT_PROMPT.md | Preserve owner-approved geometry; apply the standing native cleanup rule and original HGSS material/edge review |
| Violet City interiors (November 3) | ../gba/art/violet-interiors/README.md | HGSS rooms rendered from DS data (`tools/gba/maps/violet_interiors`): Sprout Tower 1F-3F, university, lecture hall, five campus homes; private tileset pair per building; PR #39 |
| Routes 30 and 31, Mahogany/Route 43 process (October 25) | ../gba/art/route30-catalog/README.md, ../gba/art/route31-catalog/README.md | HGSS only, built like Route 29: one CherrygrovePrimary copy per route, joint pack with shared seam ids (`tools/gba/maps/route30_catalog/pair_pack.py`), Route 30's two north padding rows, Cherrygrove's cliff turned north into Route 30's west wall and the whole town's cleanup (`tools/gba/maps/cherrygrove_town/`, ../gba/art/cherrygrove-town/README.md), engine primary reload and redraw on crossing; tools `tools/gba/maps/route30_catalog/`, `route31_catalog/`; PR #39 (`claude/routes-30-31-catalog`); owner visual review pending |
| Route 29, Mahogany/Route 43 process (October 25) | ../gba/art/route29-catalog/README.md | Current proposal after owner review, HGSS only (no coast, item-ball Potion): HGSS rendered from its DS data 1:1, non-overlapping tree roots, catalog G15/L11-13/G01a/P14, Cherrygrove painter ground, jump-east/west ledges, seam-safe windows; tools `tools/gba/maps/route29_catalog/`; PR #34 (`claude/route29-hgss-decoded`); owner visual review pending |
| Route 29 rebuilt from the decoded HGSS map (October 24, superseded) | ../gba/art/route29-hgss/README.md | Superseded draft: decoded DS terrain/collision/events as the square-by-square reference, native 2x3 trees, seam-pinned tileset; PR on `apocrypha` (`claude/route29-hgss-decoded`); generator, mGBA checks and evidence in `tools/gba/maps/route29_hgss/`; owner visual review pending |
| Route 29 from HGSS slices (October 12, prior draft) | ../gba/art/apoc-route29/README.md | Superseded by the row above; PR #3 (`claude/route29-hgss-slices`) kept as the earlier draft |
| Lake of Rage, Route 43's process, shared primary with Route 43 (October 24; owner review pending) | ../gba/art/lake-of-rage/README.md | Engine `claude/lake-of-rage` stacked on `claude/route-43`; `tools/gba/maps/lake_of_rage/`: `trace.py`, `assemble.py`, `pack_pair.py` (both maps), `install.py`, `check3.py`, `runtime3.py`, `porymap.py` |
| Route 44, Mahogany's process, packed onto Mahogany's tilesets for the connection (October 25; owner review pending) | ../gba/art/route-44/README.md | Engine `claude/route-44` stacked on `claude/lake-of-rage`; `tools/gba/maps/route44/`: `trace.py`, `assemble.py`, `pack_fixed.py`, `install.py`, `check3.py`, `runtime3.py`, `porymap.py` |
| Route 45, Route 42's method, south of Blackthorn beside Blackthorn's tilesets (October 28; owner-accepted, locked) | ../gba/art/route-45/README.md | Engine `claude/route-45` stacked on `claude/blackthorn-city`; `tools/gba/maps/route45/`: `trace.py`, `assemble.py`, `pack_fixed.py`, `install.py`, `check3.py`, `runtime3.py`, `porymap.py` |
| Ice Path, Dark Cave's method, four floors wired to Route 44 and Blackthorn (November 3; owner review pending) | ../gba/art/ice-path/README.md | Engine `claude/ice-path` (Mahogany and Blackthorn stacks joined); `tools/gba/maps/ice_path/`: `hgss_render.py`, `hgss_events.py`, `assemble.py`, `pack.py`, `install.py`, `check.py`, `runtime.py`, `porymap.py`, `review.py` |
| Mt. Mortar, the cave method, four floors wired to Route 42 (November 5; owner review pending) | ../gba/art/mt-mortar/README.md | Engine `claude/mt-mortar` (on `claude/ice-path`); `tools/gba/maps/mt_mortar/`: `hgss_render.py`, `hgss_events.py`, `assemble.py`, `pack.py`, `install.py`, `check.py`, `runtime.py`, `porymap.py`, `review.py` |
| Dragon's Den, two floors wired to Blackthorn (November 11; owner review pending) | ../gba/art/dragons-den/README.md | Engine `claude/dragons-den` (on `claude/mt-mortar`); `tools/gba/maps/dragons_den/` (`cave.py` and entry scripts) on the kit `tools/gba/maps/johto_caves/` |
| Slowpoke Well, three floors wired to Azalea (November 11; owner review pending) | ../gba/art/slowpoke-well/README.md | Engine `claude/slowpoke-well` (on `codex/azalea-town`); `tools/gba/maps/slowpoke_well/` (`cave.py` and entry scripts) on the kit `tools/gba/maps/johto_caves/` |
| Dark Cave, four maps: both HGSS sides ten years on (the mine), the underwater path and the grotto by Dive, wired to Routes 45 and 46 (November 3; owner-accepted, locked) | ../gba/art/dark-cave/README.md | Engine `claude/dark-cave` stacked on `claude/route-46`; `tools/gba/maps/dark_cave/`: `hgss_render.py`, `hgss_events.py`, `assemble.py`, `decade.py`, `grotto.py`, `underwater.py`, `pack.py`, `install.py`, `check.py`, `runtime.py`, `porymap.py`, `review.py` |
| Route 46, Route 45's method, west of Route 45's foot beside Route 45's tilesets (October 29; owner-accepted, locked) | ../gba/art/route-46/README.md | Engine `claude/route-46` stacked on `claude/route-45`; `tools/gba/maps/route46/`: `trace.py`, `assemble.py`, `pack_fixed.py`, `install.py`, `check3.py`, `runtime3.py`, `porymap.py` |
| Route 42, Route 44's method, west of Mahogany on Mahogany's tilesets (October 25; owner review pending) | ../gba/art/route-42/README.md | Engine `claude/route-42` stacked on `claude/route-44`; `tools/gba/maps/route42/`: `trace.py`, `assemble.py`, `pack_fixed.py`, `install.py`, `check3.py`, `runtime3.py`, `porymap.py` |
| Route 43, Mahogany's process (October 24; owner review pending) | ../gba/art/route-43/README.md | Engine `claude/route-43` stacked on `claude/mahogany-town`; `tools/gba/maps/route43/`: `trace.py`, `assemble.py`, `pack_lossless.py`, `install.py`, `check3.py`, `runtime3.py`, `porymap.py`; wires Mahogany's gate doorway |
| Mahogany Town, reconstruction guide with Blackthorn's rock (October 24; owner-accepted, locked) | ../gba/art/mahogany-town/README.md | Engine PR #28 on `apocrypha` (`claude/mahogany-town`); `trace.py`, `assemble.py`, `pack_lossless.py`, `install_convert.py pack3`, `check3.py`, `runtime3.py`; owner-accepted 2026-10-24, locked |
| Cianwood City from Gen 3 elements (October 23); a coastal town by the Blackthorn method | ../gba/art/cianwood-elements/README.md | PR #27 on `claude/blackthorn-city` (`claude/cianwood-city`); generators in `tools/gba/maps/cianwood_elements/` (`elements.py`, `sprites.py`, `pack.py`, `install_elements.py`) |
| Olivine City from Gen 3 elements (October 23); a port city on a derived primary | ../gba/art/olivine-elements/README.md | engine branch `claude/olivine-city` on `claude/cianwood-city`; generators in `tools/gba/maps/olivine_elements/` (`elements.py`, `sprites.py`, `pack.py`, `install_elements.py`) |
| Blackthorn City from Gen 3 elements (October 22); method for converting any Gen 4 map | ../gba/art/blackthorn-city/README.md, GBA_MAP_RECONSTRUCTION.md#element-conversion-playbook | PR #26 on `apocrypha` (`claude/blackthorn-city`); generators in `tools/gba/maps/blackthorn/` (`elements.py`, `sprites.py`, `pack.py`, `install_elements.py`) |
| Route 29 from HGSS slices / Porymap-native tileset proposal (October 12) | ../gba/art/apoc-route29/README.md | PR on `apocrypha` (`claude/route29-hgss-slices`); generator `tools/gba/maps/apoc_route29/build.py`; owner visual review pending |
| Edit or review the current Johto maps / shared Git source for Porymap, Poryscript, Porytiles, porygon | GBA_SHARED_SOURCE.md | `Davisfox5/pokeemerald-expansion@apocrypha`; `gba/art/johto-synthesis/README.md` for how the art was generated |
| October 9 New Bark / Route 31 art rebuild after rejection | ../gba/art/johto-polish/README.md | Measured silhouettes, complete props, layered cliffs, exact scenery packing; previous previews retained |
| October 8 HGSS New Bark / Route 31 recreation | ../gba/art/hgss-connections/README.md | Native HGSS cutouts and grid geometry following existing Porymap workflows; preserves Claude routes and the earlier campus proposal |
| October 8 New Bark campus / Route 31 and Violet entrance | ../gba/art/johto-connections/README.md | Extends Claude's preserved routes, separate campus tileset, bidirectional camera-window checks, native walking/door/save evidence; isolated art preview, campaign scenes pending |
| DexNav app, hidden-Pokémon grass rustle, Pokégear on the production branch | ../gba/art/dexnav/README.md | Gear save IDs, `tools/gba/dexnav/runtime.py`, upstream hidden-Pokémon fix |
| Pokégear maps, phone services, broadcasts / latest isolated build | ../gba/art/pokegear-services/README.md | Versioned save extension, service fixtures, atlas provenance, opening regression, incremental pokegear-services.patch; chapter content still pending |
| Trees round a gatehouse, gatehouse interiors and their route links | maps/GATEHOUSE_TREES.md | Owner rule of 2026-11-25; `tools/gba/maps/violet_gates/` is the accepted Violet result |
| Which HGSS maps exist, their status, what to build next | maps/HGSS_MAP_INVENTORY.csv | Per-map gates in MAP_CHECKLIST.md (read before any map work); regenerate/check with `tools/gba/maps/inventory/build_inventory.py` |
| Remote Claude/Grok setup / fresh clone | GBA_REMOTE_HANDOFF.md | Source presets, public baseline, Linux and macOS build commands |
| Resume current work / handoff | AGENT_HANDOFF.md | only its next-step references |
| Modern Pokégear / B/W polish with distinct device identity | ../gba/art/pokegear-modern/README.md | Native visual revision, runtime evidence and still-open app services |
| Opening review corrections / Pokégear rebuild | ../gba/art/opening-house-revision/README.md, ../gba/art/pokegear/README.md | Qualified Mom/warps; native gear prototype and explicit full-feature gaps |
| Opening house / native Johto interiors / persistence proof | ../gba/art/opening-house/README.md | Latest isolated opening milestone, source patch, playthrough PNGs, remaining Chapter 1 work |
| Opening chapter campaign assembly / September 27 | GBA_OPENING_CHAPTER_PLAN.md | Chapter 1 scope, distinct local art identities, source assembly and ordinary New Game/save acceptance |
| Cherrygrove small native detail test / after visual rejection | ../gba/art/cherrygrove-detail-sample-v1/README.md | Reference fidelity, actual engine captures, palette clustering, tile-cost limitation; isolated sample only |
| Reviewed five-town Cherrygrove artwork / isolated playable conversion | ../gba/art/cherrygrove-art-study-v1/README.md | Revision-3 reference, native tiles, actual game captures, standalone ROM/save and qualified movement/doors/routes/save |
| Latest Chapter 1 scene refinement | ../gba/art/chapter1-refinement/README.md | Real Route 30 return, battle camera, Kestra paths, safe outdoor fades, isolated ROM and native proof |
| Latest Chapter 1 scene blocking and continuous town tour | ../gba/art/chapter1-staging/README.md | Isolated review ROM, native video/captures, actor facing assertions, full walking route and remaining art limits |
| Base setup, build, capacity | GBA_BASELINE.md | FOUNDATION_DECISIONS.md, pinned upstream install/config files |
| Maps beyond Hoenn / map feasibility | GBA_MAP_QUALIFICATION.md | `gba/evidence/map-qualification.json`; isolated tooling in `tools/gba/maps/` |
| Cherrygrove first town / playable map preview | CHERRYGROVE_GBA.md | `gba/evidence/cherrygrove/build.json`; `gba/maps/cherrygrove/town.json`; relevant Chapter 1 canon |
| Johto aesthetic / house, Center and tree tile samples | ../gba/art/johto-v3/README.md | Latest: single-crown trees, scenery transparency, HGSS geography; v2 preserves accepted buildings, v1 references and originals; runtime evidence and source patches |
| Johto NPC importer / walking town residents | ../gba/art/johto-npc-v1/README.md | Five HGSS sprite imports; three walking residents; dialogue, shop, palette and save verification; NPC patch applies after art v3 |
| Claude's Route 29 and Route 30 / routes out of Claude's Cherrygrove | ../gba/art/claude-routes/README.md | HGSS-layout routes from 1:1 renders, seamless connections (seams.py), encounters, hidden Potion flag, empty-party wild guard, `gba/claude-routes.patch` on top of the refreshed `gba/claude-cherrygrove.patch`, runtime and seam evidence |
| Claude's independent Cherrygrove exterior / playable preview | ../gba/art/claude-cherrygrove/README.md | HGSS-in-2D scenery derived from the HGSS render and DS tree texture, own tilesets, workbench-preset build, `gba/claude-cherrygrove.patch`, runtime, movement and Porymap round-trip evidence |
| Floccesy roofs, fences, park and woodland opening / latest playable revision | ../gba/art/floccesy-polish/README.md | Rebuilt roof patterns and canopy order, fence modules, park props/path and forest opening; native and final runtime proof |
| Floccesy surface cleanup and arena / previous playable revision | ../gba/art/floccesy-cleanup/README.md | Plant-free hard surfaces, building edge repairs, clay court, preserved exploration and final runtime proof |
| Floccesy walls and town materials / previous playable revision | ../gba/art/floccesy-materials/README.md | Directional garden walls, town-wide material textures, preserved exploration properties and runtime evidence; isolated preview |
| Floccesy native clock-garden sample / prior approved textures | ../gba/art/floccesy-clock-sample/README.md | Working sample, exploration properties fixed, paired in-game evidence; includes separate correction of v4 unsupported palettes |
| Floccesy modern nostalgic art direction / September 26 | ../gba/art/floccesy-v5/README.md | New 2026 visual proposal: richer materials, foliage, civic gardens; artwork only, not native tiles or playable evidence |
| Floccesy detailed native tiles / previous isolated revision | ../gba/art/floccesy-v4/README.md | Larger forest canopy, woodland opening, richer details, runtime proof; active Porymap project still has v2 pending editor-state check |
| Floccesy richer native tiles / previous isolated revision | ../gba/art/floccesy-v3/README.md | Larger buildings, richer terrain and park, runtime proof |
| Floccesy native tiles / installed v2 baseline | ../gba/art/floccesy-v2/README.md | Prior native art, tile package and source patch; compiled and statically checked; no v2 runtime tests |
| Floccesy Unova town / eastern Cherrygrove connection | ../gba/art/floccesy-v1/README.md | Original B2W2 reference, custom assets, current three-town preview, runtime proof and floccesy.patch |
| Sandgem original-game reference / connected Sinnoh preview | ../gba/art/sandgem-v1/README.md | Owner image, custom assets, southern path connection to Cherrygrove, native checks, standalone sandgem.patch |
| Fresh custom Cherrygrove / current visual preview | ../gba/art/johto-restart/README.md | Clean Emerald town baseline; approved custom houses/Center, new scenery and layout; twelve walkers; verified ROM/save and standalone source patch |
| Rejected HGSS Cherrygrove reconstruction / historical only | ../gba/art/johto-v4/README.md | Owner rejected repurposed art direction; preserve evidence, do not resume or build on this version |
| Five-region character scale / previous visual preview | ../gba/art/regional-scale-v1/README.md | Smaller custom cast; walking Hoenn, Kanto, Johto, Sinnoh and Unova samples; original vs reduced pixels; verified ROM/save and incremental patch |
| Custom Gold, Silver and Kestra / cleanup preview | ../gba/art/johto-cast-v1/README.md | Native cleanup, all three placed with residents; actual sprite-pixel direction checks; latest playable package and additive source patch |
| Hidden Grottoes: placing a grotto, its contents, the refill rule | HIDDEN_GROTTOES.md | `gba/grottoes/grottoes.json`, `tools/gba/grottoes/`; engine `src/hidden_grotto.c` on the fork |
| Battle rules, experience, evolution, conveniences | GBA_MECHANICS_AUDIT.md | FOUNDATION_DECISIONS.md; one relevant config/source file; machine inventory only for a specific lookup |
| Scope or mechanic exception | FOUNDATION_DECISIONS.md | relevant DESIGN.md gym or progression section |
| Map, tile, character production | AGENT_WORKFLOW.md | DESIGN.md regional identity and the specific location/character; artwork-library/README.md only for an asset lookup |
| Story or dialogue | target DESIGN.md section | matching CHAPTERn_SCENES_SPEC.md; dialogue is reusable, DS IDs/hooks are not |
| Trainer teams and encounters | current owner direction, then relevant chapter section | Existing BATTLES documents are provisional: owner said teams, placement and level curve are not designed; map feasibility comes first |
| TMs, move tutors, move distribution | MOVE_ECONOMY.md, then TUTOR_ROSTERS.md for the tutor lists | GBA_MECHANICS_AUDIT.md M04 section; `gba/evidence/m04-build.json`; `game/include/constants/tms_hms.h` for the built list |
| Breeding, egg moves, reward move gating | GBA_MECHANICS_AUDIT.md egg/breeding section | RESERVED_MOVE_POOL.md; `gba/evidence/egg-move-audit.json` and `reserved-move-pool.json`; `game/src/daycare.c` only for the special-move table |
| Items, rewards, services | relevant region ITEMS document and chapter section | related narrative gates and state identifiers |
| 30-box storage qualification | GBA_STORAGE_PROTOTYPE.md | GBA_STORAGE_QUALIFICATION.md, GBA_BASELINE.md, specific game/ save and storage files |
| Flags, saves, badges, travel | FOUNDATION_DECISIONS.md and AGENT_WORKFLOW.md | relevant active engine definitions once installed; historical ledger only to investigate a specific old failure |
| Old implementation or an asset decoder | ../archive/gen4/README.md | one indexed historical document or exact source file |
| Explicitly authorized DS fallback | ../archive/gen4/README.md | restoration procedure and source-tree manifest |

Paths in the table are relative to docs/ unless otherwise stated. Relevant region
files currently exist for JOHTO, KANTO, and HOENN. Chapter scene documents cover 1-8.
They retain story/data intent; their old engine assumptions do not define the GBA implementation.

## Bounded lookup examples (from repository root)

```sh
rg -n '^## |^### ' DESIGN.md
rg -n 'Kestra|KESTRA|Silver' DESIGN.md
rg -n '^## |^### ' docs/JOHTO_BATTLES.md
```

Then read the specific section with `sed -n 'START,ENDp' FILE`, using discovered
line numbers. Do not `cat` every markdown file, recursively dump disasm/, or
load contact sheets for unrelated regions. Search a named active directory first;
expand to a donor or archive only when the current task provides a reason.

Default `rg` searches exclude archived snapshots and `disasm/` via `.rgignore`.
This does not remove files from Git. To inspect historical code deliberately:

```sh
rg --no-ignore -n 'NUM_FLAGS' disasm/pokeheartgold/include/constants/flags.h
```

Use an exact file or narrowly scoped directory, not `rg --no-ignore` at root.

## Authority and status

1. Current owner instructions.
2. AGENTS.md for agent behavior; FOUNDATION_DECISIONS.md for approved technical scope.
3. DESIGN.md and relevant scene documents for narrative intent; recent owner corrections prevail.
4. Active task specifications and measured implementation records.
5. Archived documents: historical evidence only, including formerly authoritative language.

Approved means chosen; verified means tested. See GBA_BASELINE.md for which
checks actually exist. Do not turn a design target into a completion claim.

- [City production playbook and Goldenrod retrospective](GBA_CITY_BUILDING_PLAYBOOK.md): required city exemplar; reconstruction, individual building polish, transparent asset/context repairs, approved boardwalk redesign and validation.

- [Olivine native exterior review pass](../gba/art/olivine-city/README.md): HGSS terrain, building contexts, city-wide collision/foreground audit, recorded gameplay, source identity and preserved pre-existing remote branch.
