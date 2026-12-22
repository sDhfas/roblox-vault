---
tags: [system, animation]
---
# Blender Animation Pipeline
Back to [[00 Start Here]] · Rule 14: always animate with Blender unless the user says otherwise.

Files are in `Assets/Animation/`.

> [!tip] New combat clips: use `fight_core.py` (planted feet, sliding arms, hands placed on points), see [[Combat Animation v5]]. The text below is the older pipeline.

## How it works
1. **`r6_anim.py`**: `build()` makes the "R6Anim" scene, an R6 rig of empties (J_root, J_neck, J_rarm, J_larm, J_rleg, J_lleg) with coloured parts, at 30 fps.
   - Poses use the **same convention as RigAnimator**: parent-space degrees, plus a root position `p`. Legs are relative to the upright body.
   - Conversion: Roblox (x,y,z) maps to Blender (x,-z,y). Roblox `CFrame.Angles` is the same as Blender Euler `ZYX`.
   - `key(frame, pose, ease)` sets the easing per key: `snap` (expo out), `drift` (sine out), `bounce` (back out), `smooth`, `in`, `out`, `lin`.
   - `sample(frame)` reads any frame back as a Roblox pose. `render_strip()` renders the preview frames.
2. **`combos.py`**: one function per class (`todo()`, `yuki()`, `mech()`). Each builds the whole 4-hit chain as ONE action and returns `cuts` (the clip boundaries) and `hits` (the impact frames).
   - Per hit: wind-up, then SNAP (2 frames) to impact, then HOLD + DRIFT (5 frames), then bounce into the guard. Then the next wind-up.
   - The finisher goes: charge, then the beat of stillness, then the chamber, then the kick.
3. **Bake**: every frame is sampled and written to `baked.json`. The JSON becomes the Luau module `ReplicatedStorage.Shared.BlenderClips` (a copy is in `BlenderClips.lua`).
   - Clip k runs from `cuts[k]` to `cuts[k+1]`. The hit event fires at `hits[k]`. Keys are linear, every frame.
4. `AnimClips` puts these clips in place for every class except NoritoshiKamo.

## To change an animation
Edit the poses in `combos.py`, then rebuild the action in Blender, check the render strip, re-bake, and paste the result into `BlenderClips`. Never hand-edit BlenderClips.

## Notes
- The arm `p` offsets from M1 v5 aren't in the rig yet (rotations plus root position only).
- Reference: [[REF - JJS R6 M1 Animation Tutorial]].
