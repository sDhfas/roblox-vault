---
tags: [3d, blender, roblox, asset, tree]
status: in-roblox
engine: Blender 5.3
roblox_asset_id: 127266947056866
---

# Green Tree Model

Regular broadleaf green tree for the JJK lobby. Started as a cherry-blossom greybox (4 reference photos), recolored to plain green on request.

## Method
1. **Greybox** – trunk, roots, branches, twigs and 14 canopy blobs in flat grey; silhouette only.
2. **Procedural materials** – `Tree_Bark_Proc`, `Tree_Leaves_Proc` (green ramps + light dot layer).
3. **Optimize** – canopy decimated 24,640 → 6,500 tris, smart-UV re-unwrapped. Always optimize 
4. **Bake** – Cycles DIFFUSE, color pass only, 1024² each, packed.
5. **Fit** – canopy object scale set to 2.6× (3× was too big); all 174 branch tips sit inside it. Always use this method
## Final stats
| Part        | Tris      | Material          | Texture                 |
| ----------- | --------- | ----------------- | ----------------------- |
| Tree_Trunk  | ~616      | Tree_Bark_Baked   | Sakura_Bark_Color 1024² |
| Tree_Canopy | 6,500     | Tree_Leaves_Baked | Tree_Leaves_Color 1024² |
| **Total**   | **~7.1k** |                   |                         |

## Animation (tried, reverted)
A 120-frame gust sway (trunk lean + lagging canopy squash/rustle) was built in Blender, then removed. Lesson: Roblox does not import object-level animation; sway should be a Luau script. Reverting also reset the canopy scale wrongly once (must be uniform scale, not 1).

## Roblox
- FBX exported to `%TEMP%\GreenTreeExport\GreenTree.fbx` (embedded textures), uploaded via Open Cloud as a Model.
- **Asset ID: 127266947056866** (account 3350812505).
- Imports ~100× too large; scaled in Studio to ~40 studs tall (~31×30 across). Placed at ~(-40, -300) on the lawn as `Workspace.GreenTree`.
- Removed old trees: `Lobby.Forest`, `Lobby.Trees`, `Lobby.NewTrees`, `Lobby.Outskirts` tree parts, and `Lobby.Brush`.
- Studio MCP upload needs the folder added under Assistant Settings → MCP Permissions → Open Cloud upload directories.

## Next steps
- [ ] Save the place (Ctrl+S; MCP save was failing)
- [ ] Scatter copies of `GreenTree` around campus and hills
- [ ] Luau wind-sway script for canopy
- [ ] Save the .blend (Ctrl+S in Blender)
