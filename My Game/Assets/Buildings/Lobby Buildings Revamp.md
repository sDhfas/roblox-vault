---
tags: [3d, blender, roblox, building, archive]
status: in-roblox
date: 2026-12-07
place_version: 53
---
# Lobby Buildings Revamp (all buildings + torii)
Back to [[Assets Index]] · [[00 Start Here]] · method: [[Building Revamp Pipeline]] · first one: [[MainHall Revamp]]

Style: same Japanese temple look, polished. Same footprints. Each building = one mesh per Roblox material (no textures) + invisible colliders copied from the old solid parts.

| Building | Before | After | What's new | Asset ID |
|---|---|---|---|---|
| MainHall | 533 parts + 70 GUIs | 45 | curved roofs, rafters, brackets, lattice shoji | 111305278941513 |
| Pagoda | 78 + 20 GUIs | 32 | 5 curved skirt roofs, lattice shoji, rafters, gold spire with rings | 129687290396719 |
| Gatehouse | 28 | 30 | round columns on stone feet, framed plaster walls, iron-banded doors with rivets, hip roof | 104984871510295 |
| WestHall | 61 + 8 GUIs | 28 | veranda, lattice shoji, nuki bands, hip roof, rafters | 97226670355718 |
| EastHall | 76 + 11 GUIs | 31 | same design, mirrored | 102716150448785 |
| Kura | 6 | 14 | namako-kabe tile pattern, iron door, shuttered windows, heavy roof | 134346625035558 |
| Shop | 63 | 33 | curved gable roof, noren, panelled counter, stocked shelves | 74838587781859 |
| Walls | 74 | 39 | stone base, plaster bays between posts, curved tiled cap (caps unified to slate blue) | 88754474671938 |
| Torii ×2 | 22 | 22 | tapered pillars, upswept kasagi, wedged nuki (one model, placed twice; small one = 0.8 scale) | 80879880959943 |
| **Total** | **941 parts + 109 GUIs** | **274 parts** | | |

Kept as original parts (they carry UI/lights): Shop paper lanterns + lantern caps, Shop `SignAnchor` (SHOP billboard), torii 呪 plaques. The shoji SurfaceGuis were only decoration, so they're replaced by real lattice geometry.

## Tests (all passed)
- Gate still blocks leaving · walls block · climb Pagoda base and both hall verandas · walk through the big torii · Kura blocks.
- Roll pad → cutscene → domain ✓ · shop UI ✓ · shop sign + 2 lights intact ✓.
- Overlaps (precise shapes): only intended joints (gate ↔ walls, steps ↔ path stones). 2 trees nudged 3–5 studs off the new wall cap; all 241 trees 0 overlaps.

## Backups
Originals in `ServerStorage.Backups` (MainHall_OLD_Backup, Pagoda_OLD, Gatehouse_OLD, WestHall_OLD, EastHall_OLD, Kura_OLD, Shop_OLD, Walls_OLD, Torii_OLD ×2).

## Files
Renders: `Assets/Buildings/*_v1.png`. Blender scenes are built by script (helper library), see [[Building Revamp Pipeline]].
