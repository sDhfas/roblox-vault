---
tags: [system, shikigami, blender]
---
# Garuda (Yuki's shikigami)
Back to [[00 Start Here]] · [[Blender Animation Pipeline]] · [[Changelog]]

![[Assets/Garuda/Garuda_circling_preview.gif]]

**What it is:** Yuki Tsukumo's shikigami. A bone serpent circles her like a dragon, close in (radius about 5.5 studs), weaving up and down and rippling like a wave.

**Built and animated in Blender (Rule 14):** `Assets/Garuda/garuda.py`, scene **"Garuda"** in `Garuda.blend`.

## The model (from the user's 9 reference images)
- **Head:** a bulb skull with a smooth lobed crown.
  - One **black eye with an orange pupil** on each side.
  - **Two long flat prongs** out of the snout, stacked and opening slightly like tweezers.
- **Body:** 34 plated vertebrae (rounded spool, raised spine ridge, flared front rim overlapping the next plate).
  - Thin neck, full chest, long taper to the tail.
- **Blades:** pale lavender **crystal blades** fanning off the spine (swept back) on 10 of the vertebrae.
- **Tail:** forked prong tip.
- **Mesh budget:** 13 unique meshes, about **3.8k tris** for the whole Garuda. Only the head casts shadows.
- **Colour:** ONE palette texture (256 px, 4x4 colour cells). UVs point at the cells, so each piece is a single MeshPart.

## The motion (identical in Blender and in Roblox)
1. **Head path:** the head glides at constant speed around a closed loop (7 s per lap).
   - Radius 5.5 ± 0.85 (2 bulges per lap) ± 0.3 (5 ripples).
   - Height root +1.0 ± 1.35 (rises and dips 3 times per lap) ± 0.3.
2. **Following:** every vertebra sits a fixed **arc distance behind the head**, so every curve the head draws flows down the body.
   - Spacing shrinks with vertebra size, so the plates always overlap and there are no gaps.
3. **Wave:** a **travelling wave** runs head to tail on top (lateral 0.24, vertical 0.16), and it grows toward the tail (whip).
4. **Banking and head:** the body **banks into the turn** (up to 30°), and the head glances slightly in toward her.
5. **Following the player:** the loop is world-aligned (doesn't spin when she turns). It is centred on a **smoothed copy of her root**, so Garuda trails a beat behind when she runs. It snaps if she teleports more than 30 studs.

## In game
- **Model:** `ReplicatedStorage.Shikigami.Garuda`.
  - Model asset `106415719568052`. Palette image `88523304511401` (decal `84842177676120`).
  - Every part has CanCollide, CanTouch and CanQuery off, so **no collision**.
  - Each mesh has `Offset` and `BaseSize` attributes. Roblox centres an imported mesh on its bounding box, so the offset puts it back on the spine.
- **`Shared.GarudaPath`** (GENERATED from `garuda_bake.json`): the arc-length loop table (240 points), piece offsets, meshes, scales, and wave and bank settings. **Re-bake, never hand-edit.**
- **`Shared.GarudaFollower`** (client, visual only).
  - It replays the Blender math each RenderStepped and moves all 36 parts with one `BulkMoveTo`.
  - Cost: **0.037 ms per frame per Garuda**.
  - LOD: hidden beyond 180 studs, half update rate beyond 70.
  - API: `Attach`, `Detach`, `Away(character, seconds)`, `Has`, `Freeze`.
- **`Controllers.GarudaController`:** every player whose `Class` attribute is **YukiTsukumo** gets one. It goes away when she changes class, dies or leaves, and fades in when she spawns.
- **Moves:** *Garuda: Crushing Strike* and *Garuda: Binding Assault* call `Away` (0.95 s / 2.3 s), so the companion vanishes while the gold attack-Garuda is out, then drifts back.

## Verified in play (session 31)
- All 36 pieces present, textured, and moving: the head travelled about 70° in 1.5 s and the wave dipped about 1 stud.
- The closest piece stays about 4.6 studs from her (no clipping into her).
- The move hook fades out in 0.1 s and is back by about 1.5 s.
- Changing class removes it.

## v2 (2026-12-10)
- New model: smooth skull, curved prongs, red-dot-in-black-circle eyes as a separate neon piece `GarudaEyes`. 20% smaller (`GS = 0.8` in `GarudaFollower`). Assets: model `97832906058944`, eyes `82650488746225`, palette image `84905264084307`. Old model: `ServerStorage.Garuda_v1_backup`.
- Pose layer in `GarudaFollower`: `SetPose(character, "ball" | "whip" | "coil", params, blendIn)` and `ReleasePose(character, secs)`. `HeadPosition(character)` gives the head for VFX.
- Moves are server-driven: `Services/YukiService` + `Shared.YukiData` (numbers) + `Shared.YukiFX` (visuals). See [[Changelog]] 2026-12-10.
- Old `Away` moves (Crushing Strike, Binding Assault) were removed from the kit.

## v3 motion (2026-12-21, v319, model unchanged)
- **Alive while he circles** (`alive` in GarudaFollower): hovers, looks at the nearest fighter / where Yuki faces / Yuki (head first, neck follows), every 5 to 11 s slows down, draws in and surges on, tail swishes.
- **Ball:** `GarudaFollower.Ball(character, params, foldSeconds)`. He flinches back, dives round Yuki and winds himself up behind his own head. Blades lie down, head tucks into the middle (`applyShape`). Leaves the ball by unwinding.
- **Kick:** the ball slides to her foot while she winds up, is squeezed, wound against the kick, flattened by the foot, shoots out stretched, rolls the way it flies, comes back in an arc.
- **Whip / constriction:** plates grow as long as the gaps, so he is one solid body.
- **Voxel version:** not made (he is a character from the show). An original voxel serpent was offered.

## To change it
1. Edit `garuda.py`.
2. In Blender, run `build_scene()`, `player_dummy()` and `animate()`, then render to check.
3. For mesh changes: `export_fbx()`, upload the model, then set the Offset/BaseSize attributes.
4. For motion changes: `bake_data()` to `garuda_bake.json`, then regenerate `Shared.GarudaPath`.
