---
tags: [3d, blender, roblox, asset, tree, archive]
status: exported-not-uploaded
engine: Blender 5.3
date: 2026-12-07
base: "[[Green Tree Model]]"
---
# Tree Variants (7 + Umbrella) — JJK lobby
Back to [[Assets Index]] · [[00 Start Here]] · base tree: [[Green Tree Model]]

7 variations of the green lobby tree. Same bark and leaf materials (`Tree_Bark_Baked`, `Tree_Leaves_Baked`), so the colors match exactly. Only the shape changes.

![[tree_variants_optimized_preview.png]]
*Optimized (current)* · before: ![[tree_variants_preview.png|300]]
*Left to right: Original, Tall, Wide, Leaning, Young, Lumpy, TwoTier, Ancient*

## The variants
| Variant | Height (Blender units) | Tris | What's different |
|---|---|---|---|
| TreeTall | 15.9 | ~3.15k | Thin trunk ×1.35 tall, narrow upright canopy |
| TreeWide | 9.6 | ~3.15k | Short thick trunk, wide flat canopy |
| TreeLeaning | 13.0 | ~3.15k | Trunk bent 0.4 rad, canopy follows + ×1.15 to cover branches |
| TreeYoung | 7.0 | ~3.15k | Whole tree ×0.65, sapling look |
| TreeLumpy | 12.3 | ~3.15k | Strong noise on canopy, very bumpy silhouette |
| TreeTwoTier | 15.2 | ~3.15k | Second smaller canopy on top, decimated back to 6.5k |
| TreeAncient | 16.6 | ~3.15k | ×1.3 overall, trunk ×1.35 thicker, slight bend |
Each also has its own Z rotation and noise seed so no two look the same.

## TreeUmbrella (new shape, from [[REF - Umbrella Blossom Tree]])
![[tree_umbrella_preview.png]]
- Shape from the reference, our green colors. Twisted S-curve trunk with a flared base and 4 roots, 6 main limbs + sub-branches spreading wide, and a **flat umbrella canopy (~19 × 19 wide, ~6 tall)** made of 36 flattened blobs.
- Built procedurally: curve trunk (bevel + radius taper) → mesh; ico-sphere blobs → joined, displaced, decimated.
- **Tris:** canopy 2,800 + trunk 350 = **~3,150** (matches the optimized variants).
- **UV fix:** smart-project UVs landed on empty parts of the baked texture, which showed as black patches. Fixed by mapping each face onto a spot that's already painted in the original tree's UVs. **Use this method for any new tree that reuses the baked textures.**
- File: `FBX/TreeUmbrella.fbx`, in the same .blend (`TreeUmbrella` collection).
- Best used as a landmark (1–2 per area), not filler.

## Optimization pass (2026-12-07)
| Part | Before | After |
|---|---|---|
| Canopy | 6,500 | **2,800** |
| Trunk | 616 | **350** |
| **Per tree** | ~7,100 | **~3,150** (−56%) |
- Decimate (collapse) on every mesh, then the FBX files were re-exported.
- Unused noise textures and orphan meshes removed from the .blend.
- Textures unchanged (1024², shared bark + leaves, so all trees reuse 2 textures).
- Looks nearly identical at play distance (see preview).
- Pre-optimization backup: `GreenTree_Variants_backup_7k.blend`
- **New target for future trees: ~3k tris** (canopy 2,800 / trunk 350).

## Method (repeatable)
1. Copy `Tree_Trunk` + `Tree_Canopy` (separate mesh data).
2. Scale trunk per variant; optional **SimpleDeform Bend** (Y axis) applied.
3. Move canopy by how far the trunk top moved, then scale the canopy.
4. **Displace** (Clouds texture, global coords, new seed) for canopy lumps, applied.
5. **Optimize**: decimate canopy to 2,800 tris and trunk to 350 (rule from [[Green Tree Model]]).
6. **Check visually** that every branch tip is inside the canopy (an automatic inside test doesn't work on the blob canopy).
7. Export each as FBX (embedded textures), pivot at trunk base.

## Files (archive)
- Blender: `Assets/Trees/GreenTree_Variants.blend` (original tree + `TreeVariants` collection; first time the .blend has been saved)
- FBX: `Assets/Trees/FBX/Tree<Name>.fbx` ×7
- Preview: `Assets/Trees/tree_variants_preview.png`

## Low-poly LODs + dark textures (2026-12-07)
Low versions (700-tri canopy + 120-tri trunk) for everything outside the walls. See [[Performance]].
| Tree | Low asset ID |
|---|---|
| TreeTall | 103719865815476 |
| TreeWide | 127466317050930 |
| TreeLeaning | 108728551203922 |
| TreeYoung | 98782322853085 |
| TreeLumpy | 75793487040912 |
| TreeTwoTier | 135876424484231 |
| TreeAncient | 109490244752786 |
| TreeUmbrella | 92087937767633 |
Dark textures: leaves `115154593556417`, bark `73790368547352` (512², set via TextureID).

## Roblox (uploaded 2026-12-07)
| Tree | Asset ID |
|---|---|
| TreeTall | 70604394890587 |
| TreeWide | 119066868653668 |
| TreeLeaning | 71209372001091 |
| TreeYoung | 131696991903589 |
| TreeLumpy | 77415434170829 |
| TreeTwoTier | 108589200188297 |
| TreeAncient | 98338284023572 |
| TreeUmbrella | 76896435235194 |
- Import scale: FBX comes in ~101.8 studs per Blender unit → scale by **3.25/101.8** (≈3.25 studs per Blender unit, matching GreenTree's 40 studs).
- Templates (scaled, anchored): `ServerStorage.TreeTemplates`. They're packages; modifying them disabled auto-update (fine).
- Placed: `Workspace.ScatteredTrees` (44). Random yaw, ±10–15% size, trunk sunk 0.4 studs into the ground.
- Placement script logic: raycast for ground (grass/gravel/terrain only, never paths), keep-clear radii around spawn/shop/roll/Hakari/gate, then GetPartsInPart on every part vs everything except the tree itself and ground → reject on any hit.

- [x] Uploaded, scaled, scattered
- [ ] Wind-sway Luau script for all canopies
