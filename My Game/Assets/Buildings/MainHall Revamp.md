---
tags: [3d, blender, roblox, asset, building, archive]
status: in-roblox
asset_id: 111305278941513
date: 2026-12-07
---
# MainHall Revamp
Back to [[Assets Index]] · [[00 Start Here]] · next: [[Building Revamp Pipeline]]

![[MainHall_v2_front.png]]

## Before → after
| | Old | New |
|---|---|---|
| Parts | 533 parts + 70 SurfaceGuis (444 Frames for shoji lattice) | **45** (10 meshes + 35 invisible colliders) |
| Triangles | ~6.4k (but 533 draw objects) | ~27.5k in 10 meshes |
| Look | blocky, flat roofs (unions) | curved upturned roofs, rafter tails, two-step bracket corbels, beam rings, real lattice shoji, stair cheek walls |
| Footprint | x ±38, y 1–60.5, z −515.3…−457.2 | **identical** (body centred at z = −490) |

## Meshes (one per Roblox material)
StoneDark (Granite, Dark stone grey) · StoneLight (Granite, Smoky grey) · Deck (WoodPlanks, Bronze) · WoodDark / Lattice / Rafter (Wood, Cocoa) · Plank (WoodPlanks, Earth orange) · Plaster (Limestone, Cloudy grey) · Shoji (Neon, Light orange brown) · Roof (Slate, Earth blue).
No textures: Roblox materials + colors (cheapest, matches the old look). Shoji/Lattice/Rafter don't cast shadows.

## Collision
Visual meshes: CanCollide/Query/Touch off, Box fidelity. Players collide with **invisible copies of the old hall's solid parts** in `MainHall.Colliders` (podiums, steps, decks, cores, doors, roof unions, rail tops raised to full height).
Tests: walked up the stairs to the door ✓, stopped at the wall face (no clipping) ✓, balcony rail holds ✓. Overlap check (real shapes): only ground contact with the curb/path stones at the foot of the steps (the old hall had the same).

## Files
- Blender: `Assets/Buildings/MainHall_Revamp.blend` (scene **MainHall**; the tree file is separate)
- Renders: `MainHall_v1_front.png` (first pass), `MainHall_v2_front.png`
- Roblox: asset 111305278941513 (v2). v1 97150346844701 had the body 2.8 studs too far forward, so don't use it.
- Old hall backup: `ServerStorage.MainHall_OLD_Backup`

## Lesson
The old hall's bounding-box centre (z −487.2) includes the stairs; the **body** is centred at z −490. Always centre the body on the old body parts (decks/cores), not the whole model's bounding box. The walk test caught this.
