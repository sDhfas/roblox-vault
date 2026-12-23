---
tags: [reference, vfx, yuki]
source: user screenshots (2026-12-13)
added: 2026-12-13
---
# REF - Yuki Gravity Field
Back to [[References Index]] · [[00 Start Here]] · [[Changelog]]

![[REF_YukiGravity_1.png]]
![[REF_YukiGravity_2.png]]

## What it shows
A gravity / "mass" field seen from above: the floor is cracked into a **ring of big uplifted slabs** round the edge, **dark thin vertical streaks** stand/fall all over the field, **glowing pink-white flares** pop out of the ground, and the caster in the middle glows purple.

## The user's request with it
- Field VFX like this; a little bigger.
- Anyone inside is slowed; a player inside gets a **darker screen + slight camera shake**.
- Yuki inside her own field: **faster M1s** and **-15% cooldowns**.

## How it was built (v249)
YukiFX gravityOn: slab ring in the floor's own material (22 outer + 10 inner, outBack rise, sink at the end), 18 pooled dark streaks, flares every 0.09 s, aura on Yuki while MassHasteUntil is set; victims: Lighting ColorCorrection + Humanoid.CameraOffset jitter while GravityUntil is set.
