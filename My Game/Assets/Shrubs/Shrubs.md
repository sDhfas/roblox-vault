---
tags: [3d, blender, roblox, asset, foliage, archive]
status: in-roblox
asset_id: 120992776461717
date: 2026-12-07
---
# Shrubs (14 variations)
Back to [[Assets Index]] · [[00 Start Here]] · matches: [[Tree Variants]]

![[Shrubs_v1.png]]

## The 14 types (templates: `ServerStorage.ShrubTemplates`)
| # | Name | Size (studs) | Use |
|---|---|---|---|
| 1 | RoundSmall | 2.8 × 2.3 | foot of trees |
| 2 | RoundMedium | 3.8 × 3.4 | everywhere |
| 3 | RoundLarge | 6.0 × 5.0 | building corners, forest |
| 4 | HedgeShort | 6.5 × 2.8 | along walls |
| 5 | HedgeLong | 9.0 × 2.9 | along walls |
| 6 | TallA | 3.5 × 7.0 | columns by walls/buildings |
| 7 | TallB | 3.6 × 8.4 | forest |
| 8 | CloudPineA | 5.5 × 4.7 | cloud-pruned (karikomi) garden accent |
| 9 | CloudPineB | 5.5 × 5.6 | same, taller |
| 10 | AzaleaPink | 4.3 × 3.0 | flowering accent |
| 11 | AzaleaRed | 4.3 × 3.0 | flowering accent |
| 12 | FlowerWhite | 4.6 × 3.2 | flowering accent |
| 13 | Fern | 4.3 × 2.7 | foot of trees |
| 14 | Boxwood | 2.4 × 1.8 | building bases, small gaps |

- Low-poly ico-sphere blobs, ~3k tris for all 14 combined (~100–500 each). Flat colours (SmoothPlastic, no textures): leaf greens matched to the darker trees.
- One FBX upload, split in Studio by name prefix (S01…S14). Pivot = bottom centre.

## Placement (209 in `Workspace.Shrubs`)
- **Courtyard (111):** hedges/columns along the inside of the walls (aligned to the wall), accents around every building base, small shrubs at the foot of courtyard trees.
- **Outside (98):** clusters next to forest trees, slightly bigger (×1.1–1.6).
- Rules: grass/terrain only, slope ≤ ~32°, ≥3 studs off the stone plaza, ≥7 from signs, clear of spawn/shop/roll/Hakari/gate zones, **0 overlaps** (precise shapes) with buildings, trees, decor, other shrubs.
- Settings: no collision/touch/query (walk through them). Courtyard shrubs cast shadows; outside ones don't and use Performance render + streaming imposters.

## Lessons
- Placement checks must use **real shapes**: the cheap Box collision on walls/trees made the whole courtyard look "occupied" (first try placed only 13).
- Wrap temporary query/fidelity changes in `pcall` + restore, or save originals as attributes; a crash mid-script once left 2,000 parts queryable (fixed with Studio undo).

## Files
`Assets/Shrubs/Shrubs.blend`, `Shrubs_v1.png`.
