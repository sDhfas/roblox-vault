---
tags: [3d, blender, roblox, asset, environment, archive]
status: in-roblox
asset_id: 77461740443708
date: 2026-12-07
---
# Rocks (13 variations)
Back to [[Assets Index]] · [[00 Start Here]] · see also [[Shrubs]] · [[Tree Variants]]

![[Rocks_v1.png]]

## Types (`ServerStorage.RockTemplates`)
Pebbles · SmallBoulder · MediumBoulder · LargeBoulder · MossyBoulderA · MossyBoulderB · FlatSlab · SteppingStone · StandingStoneA · StandingStoneB · ClusterA (3 rocks) · ClusterB (5 rocks, mossy) · FeatureStone (tall jagged garden stone + companion)

- Made from noise-displaced icospheres with flattened bottoms (faceted, low-poly), ~1.9k tris for all 13.
- Materials: Roblox **Rock** (light + dark grey), moss = **Grass** green. Moss caps are copies of each rock's upward-facing faces, pushed out slightly (v1 moss was hidden inside the rock; v2 fixed).
- Asset 77461740443708 (v2). v1 77… (Rocks_v1) is unused.

## Placement (159 in `Workspace.Rocks`)
- **Courtyard (38):** garden accents near every building (feature stones, mossy boulders, standing stones, slabs, stepping stones), pebbles and small rocks by trees, clusters along the walls.
- **Outside (121):** boulders and clusters on the hills (bigger further out, ×1–2.9), on slopes up to ~45°.
- Each rock: tilted ~60% toward the slope, random yaw, sunk 15–25% of its height into the ground.
- Rules as usual: grass/terrain only, off the plaza/paths, away from signs and zones, **0 overlaps** (precise shapes).
- Collision: courtyard rocks ≥ 2.4 studs tall are **solid** (15, Hull); smaller ones and all outside rocks are walk-through. Outside: no shadows, Performance render, streaming imposters.
