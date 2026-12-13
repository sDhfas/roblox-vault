---
tags: [pipeline, blender, roblox]
---
# Building Revamp Pipeline (reuse for every building)
Back to [[00 Start Here]] · example: [[MainHall Revamp]]

1. **Inspect** in Studio: per-name groups → bbox, count, size, material, colour (one Luau summary, not raw part dumps).
2. **Rebuild in Blender** in its own scene, 1 unit = 1 stud, mapping Roblox (x,y,z) → Blender (x, −(z−Zc), y). **Zc = centre of the body parts**, not the whole bbox.
3. Polish: curved roofs (concave rings + corner uplift + solidify), rafters, brackets, trims, real geometry instead of SurfaceGui decoration.
4. **One mesh per Roblox material**, each < 10k tris; cube-project UVs (size 8).
5. Export FBX → upload (Open Cloud) → insert in ServerStorage → **unlink package first**.
6. **Placement = 3 marker meshes** (MK_0..MK_2, tiny cubes at known world positions, exported with the model). `BuildingSwap.Place(model, {p0,p1,p2})` solves scale + rotation + position exactly (error 0.000). No more guessing orientation.
7. Apply materials/colours; visuals: no collide/query/touch, Box fidelity; keep the old solid parts as **invisible colliders**.
8. Back up the old model to ServerStorage, swap, then **walk test** (stairs, walls, rails) + real-shape overlap check + screenshots.
9. Document here + Changelog; save the place.

## Tools (reuse!)
- **Blender:** helper library `%TEMP%\rbx_buildlib.py` (`init`, `boxA/boxC/boxRot`, `cyl`, `curvedBeam`, `roof` = curved hip/skirt roof, `gable` = curved gable, `finish` = markers + materials + UVs + FBX + preview render). If %TEMP% gets cleared, rebuild it from this note's description.
- **Studio:** `ServerStorage.DevTools.BuildingSwap`
  - `Place(model, targets)`: marker-based exact placement
  - `Swap{old, newModel, mat, collide, keep}`: materials, invisible colliders, keeps GUI/light/script parts, backs up the old model to `ServerStorage.Backups`
  - `Check(hall)`: precise-shape overlap check against everything else
- Require with `require(module:Clone())` from the command bar so edits to the module are picked up.
- Blender adds `.001` suffixes to repeated names; Place() strips them.

## Gotchas
- Roblox Studio only renders while it's the **active window**: cutscenes, screen captures and RenderStepped stall otherwise. Bring Studio to the front via the taskbar (not "open application", which launches a new Studio).
- Default/Box collision shapes give false overlaps for ring-shaped or wide meshes. Use PreciseConvexDecomposition for checks.
- When testing the roll pad twice, end the first roll properly (client fires `RollAction("Exit")`).

## Queue
- [x] MainHall
- [x] Pagoda
- [x] Gatehouse
- [x] WestHall / EastHall
- [x] Kura, Shop
- [x] Walls
- [x] Torii ×2
- [x] Stations (chests, pads, wheel, boards) + Roll Station
- [ ] Next ideas: stone lanterns, Domain island (9.5k parts!)
