---
tags: [asset, vfx, aura]
---
# Drawn meshes of the auras and the aura crates
Back to [[Systems Index]] · used by [[Aura System]]

Python scripts that draw every piece of the 20 auras and the four crates as solid cel-shaded meshes, in the same art style as the fire (`../fire_meshes`).
In the game: `ReplicatedStorage.MoveFX.Aura`, 173 MeshParts, played by `Shared.AuraFX`.

| Script | Draws | File one folder up |
|---|---|---|
| `art1.py` | Zenin and Grade 1 pieces: fists, dogs, crows, sword, palms, bolts, rings | `AuraFx1.glb`, `AuraFx2.glb` |
| `art2.py` | Disaster and Special Grade pieces: insects, roots, fish, lava, hands, souls, wheel, reels, claws, shrine, orbs | `AuraFx3.glb`, `AuraFx4.glb` |
| `art3.py` | the four crates (B = box, L = lid) | `AuraFx5.glb` |
| `art4.py` | **the energy round the whole body** (Flare, Curl, Blaze, Shade, Chunk, Volt, Wisp, Dance, CutCage, Veil) and the big single pieces (Lattice, Film, Plume, RuleRing, Bough, WheelG, Twin) | `AuraFx6.glb`, `AuraFx7.glb`, `AuraFx8.glb` (8 = second version of Shade, and Twin) |
| `art5.py` | Rika's ring and its chain for Queen of Curses (NeckRing, NeckChain), drawn round an R6 body in real size. Export: `export_aura3.py` | `AuraFx9.glb` |
| `icons.py` | the 20 pixel icons in `Shared.Aura.Icons` | |
| `prodicons.py` | the four product icons for the Robux shop | `product_icons/` in this folder |

`auralib.py` = the toolbox (solid shapes, colour bands, ink outlines, preview). `export_aura.py` and `export_aura2.py` write the `.glb` files and the size tables `manifest_aura.json` / `manifest_aura2.json`.

## The trick behind the body energy
Every face of those meshes looks **inwards**. Roblox doesn't draw the back of a face, so the half that is nearest to the camera is never there: you always see the energy *behind* the body, like in the anime, and it can never cover a character.

## Changing a drawing
1. Edit the script, run it (`python3 art4.py`), look at the picture in `out/`.
2. Run the export, upload the `.glb` (Open Cloud, assetType Model), insert it, move the parts into `MoveFX.Aura`.
3. Give every part the attributes `C` (centre) and `S` (size) from the manifest. Without them the piece sits in the wrong place.
4. Needs numpy, scipy, scikit-image, opencv and the two small C libraries (see `../fire_meshes/README.md`).

## Traps
- The importer turns every mesh 180 degrees around Y. `Shared.AuraFX.Kit` undoes it.
- Neon shows colours brighter than they are set. `neon()` in `auralib.py` and `Kit.glow()` in the game hold the measured correction.
- Grey drawings (Shade, Wisp, RuleRing, WheelG, Twin, Burst, Shard, ZBolt) are tinted with Part.Color. All others have their own colours, leave them white.
- `Crown` and `WRing` (the old halos of Queen of Curses) and `ExSword` (Mahoraga's sword) are out of the game since 2026-12-23, copies in `ServerStorage.Backups.BeforeAuraCosmetic_20261223`.
- `FlameA` and `FlameB` are still in `AuraFx4.glb` / `AuraFx5.glb`, the game doesn't use them any more.
- `mesh_ids.txt` = every mesh in use, ready to paste into the game's asset permissions (see [[Bugs]] #89).
