# Johto map merge, 2026-11-30

Every open Johto map PR was merged into the fork's `apocrypha` branch in one pass (fork PR #59), and the
matching docs and evidence PRs here. Owner approval: 2026-11-30, "Merge Johto maps, then grottoes".

Conflict choices on the fork:
- Route 32, its Pokemon Center and the `route32` primary: kept #57's version. The codex Route 32 was dropped.
- Route 32's drawn Union Cave mouth had no warp. That cell is now a passable cave door with warp 1 to Union Cave.
- Shared registries are unions of both sides.

Not merged here: hub #12 (evidence for the dropped codex Route 32) and hub #19 (evidence for a codex Olivine that
is not in the game; the game uses #29's Olivine). Fork #57's last commit (1122ae51) arrived after the merge and is
still on its PR.

Checks on the merged build:
- Full build passes; grotto runtime test passes.
- Every warp on the 94 changed maps lands on an existing warp.
- `walk-results.json`: headless mGBA, 400 stops (each warp cell and one central cell of each changed map). Every
  stop loads the right map and takes a step. `walk-sheet.png` shows the central stop of each map (night tint from
  the game clock).
