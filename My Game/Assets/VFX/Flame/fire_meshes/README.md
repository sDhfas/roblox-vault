---
tags: [asset, vfx, sukuna]
---
# Drawn fire and ink (Fuga + World Cutting Slash)
Back to [[00 Start Here]] · used by [[Changelog]] v345 · reference notes: [[REF - Fuga and WCS overhaul (2 videos)]]

Python scripts that draw the flames, the column and the ink shapes as solid cel-shaded meshes, one mesh per animation drawing.
In the game they are played like a flipbook by `Shared.FireMesh`.

## Which script draws what
| Script | Sets in `ReplicatedStorage.MoveFX.Fire` |
|---|---|
| `a_hand.py` | Hand (fire on his fist) |
| `a_rest.py` | Braid, Ground, Stream |
| `a_arrow.py` | Arrow |
| `a_whip.py` | Whip (the ribbon of the sweep) |
| `a_burst3.py` | Burst, BurstB |
| `a_beam.py` | Beam (the pillar, 1-4 bright, 5-8 dark), Lines, Foot |
| `a_foot.py` | Skirt, Rays |
| `a_wcs.py` | Star, Shard, Blade, Rift, Spire, Wind, Slash, Dots |

`strand.py` = the brush-stroke toolbox (colour bands as nested shells), `firelib.py` = preview renderer, GLB writer, mesh simplifier.
`export_all.py`, `export2.py`, `export3.py`, `export6.py` write the `.glb` files one folder up (the newest version of a set wins). `a_column.py`, `a_rays.py`, `smoke_sim.py` are earlier versions, kept because the exports still load them. `previs.py` and `choreo.py` pose his R6 body with the fire, without Roblox.

## Changing a drawing
1. Edit its script, look at the preview, run the export.
2. Needs Python with numpy, scipy, scikit-image, opencv, and two small C libraries built once: `gcc -O3 -shared -fPIC sim.c -o libsim.so`, `g++ -O3 -shared -fPIC qem.cpp -o libqem.so` (on Windows run it in WSL or change the endings).
3. Upload the `.glb` (Open Cloud, assetType Model), insert it, move the parts into `ReplicatedStorage.MoveFX.Fire.<Set>.<number>`.

## Traps
- **The importer turns every mesh 180 degrees around Y** and forgets where it sat. Every GLB carries a `REF` box; from it each part gets attribute `C` (centre as drawn) and `S` (size as drawn). `FireMesh` needs both.
- **Neon shows brighter than the colour you give it.** `NE` in `export_all.py` holds the inputs that come out right. Part.Color multiplies the drawing's own colours: use it to tint, never full white on the spires (they glow their ink lines away, `PAPER` in `WorldCutFX`).
- `RND_FireTest.glb`, `FugaFire3.glb` and `FugaFire7.glb` one folder up are not used by the game any more. Safe to delete.
- `mesh_ids.txt` = every mesh in use, ready to paste into the game's asset permissions (see [[Bugs]] #85).
