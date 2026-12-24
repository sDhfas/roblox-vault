---
tags: [system, vfx, pipeline]
created: 2026-12-24
---
# Drawn effects (Ink)
Back to [[00 Start Here]] · the bar: [[VFX Standard (Fuga style)]]

Every effect of the classes is a small flipbook of drawings, each one a mesh with five flat colours, a dark line round it and a white-hot core. Nothing here decides damage or timing.

## Where things are
- **Drawings:** `ReplicatedStorage.MoveFX.Ink.<Set>.<number>`, 265 sets, 1,527 drawings. A set belongs to a class by the first letters of its name.
- **Player of the drawings:** `Shared.InkMesh`. **Building blocks:** `Shared.InkKit` (`N.shot`, `N.loop`, `N.flash`, `N.impact`, `N.hit`, `N.tail`, `N.fist`, `N.crack`, `N.puff`, `N.slabs`, `N.dim` ...).
- **Colours of a class:** `N.Style.<Name>` in InkKit. **Which sets are loaded for a class:** `Ink.ByClass`. **Drawn punches:** the table `FISTS`.
- **Sources:** `Assets/Night 2026-12-24/ink.zip` (Python, no Blender needed). One file per class, colours in `pal.py`, `export_ink.py <List> out.glb` writes the mesh file and the table for the import (`tools/ink_import.py` in the script repo).

| Class | Sets | What it should look like |
|---|---|---|
| Kamo | Kamo* | thin, hard blood of an archer |
| Mai | Mai* | powder and brass, no magic |
| Reggie | Reg* | paper, receipts, an edge that burns |
| Mechamaru | Mek* | steel, right angles, cyan light. Nothing of Flame Arrow left |
| Yuki | Yuk* | weight: a black disc with a burning edge, stone that falls inwards |
| Kagari | Kag* | ink lines, pink light behind black steel |
| Sorcerer Killer | Kuro* | steel, thin white lines, splinters and chips where he hits. Dagger pale blue silver, staff the colour of dust |
| everybody | KuroPuff, KuroSlabs | smoke and stones without light of their own, in the tone of the floor |

## Rules that cost me time
- **RenderFidelity has to be Precise.** With Automatic, Roblox leaves out triangles a few studs away and thin drawings fall to pieces ([[Bugs]] #101). `CollisionFidelity` Box.
- **Drawings are unlit (Neon) with a tint.** Lit drawings turned into lumps of coal at night.
- Roblox doesn't draw the back of a face. A line round a shape is the same shape a little bigger with its faces turned round.
- **Not a flower.** Points that all start in one spot and spread evenly read as a blossom. Uneven length, uneven angle, a gap in the middle.
- The centre of a drawing is scaled with it, so keep it near the point that has to sit still.
- `N.floor` looks for the floor and leaves out everybody with a Humanoid. Otherwise the stones fly out of a boss's head.
- Every filter over the picture needs an end of its own (`N.dim` closes after 9 s at the latest).
