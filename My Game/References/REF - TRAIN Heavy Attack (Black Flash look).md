---
tags: [reference, training, video, animation, heavy-attack, vfx]
date: 2026-12-09
source: user training video "heavy_attack_black_flash_looking_move" (5.8 s, 360x360, 30 fps, watermark "CREATOR WESLEY")
---
# REF - TRAIN Heavy Attack (Black Flash look)
Back to [[TRAIN - Animation Lessons (read before animating)]] · [[References Index]] · [[00 Start Here]]

The user's label: *"heavy attack black flash looking move"*. File: `Media/Training/TRAIN heavy attack black flash looking move.mp4`.

## What it is
A looping showcase of one **charged heavy punch** on an R6 character, made by another creator (watermark "CREATOR WESLEY"). It plays about 6 times.
- Frames 0-90: a 3/4 back view.
- Frames 91-172: a front/side view.
- One cycle is **about 30 frames (1.0 s)**.

![[TRAIN_heavy_cycle_frames6-29.png]]

## Frame by frame (one cycle, 30 fps)
| Frames | Time | What happens |
|---|---|---|
| 0-8 | 0-0.27 s | **Charge stance.** Both fists glow with a **thick orange outline** (a Highlight-style edge, not a fill). Fists are held up in front of the face, elbows in, knees bent in a wide, low stance. |
| 9-14 | 0.3-0.47 s | **Coil.** The punching fist drops and pulls back to the hip while the torso turns away. The head stays forward on the target and the body sinks. |
| 15 | 0.5 s | **Release + spark.** The torso snaps round. A **white spiky starburst** flashes behind the head and fist for 1-2 frames: an anime "impact anticipation" spark. |
| 16-17 | 0.53-0.57 s | **Strike, 2 frames.** The arm shoots fully straight at the target. A white **spiked cone** wraps the arm, with concentric rings at the fist. The punching arm **changes colour** from orange-outlined to **white/purple** on contact. |
| 18-22 | 0.6-0.73 s | **Shockwave.** A large thin **white ring** stands vertically around the body and expands and fades over 5 frames. The arm stays locked out and the rear arm is pulled back behind (counter-motion). |
| 23-28 | 0.77-0.93 s | **Hold.** The full extension is held with the whole body leaning into the punch. |
| 29 | 0.97 s | Snaps back to the charge stance. This only happens because it is a showcase loop. |

The second view (frames 91-172) shows the same thing from the side. The hold after impact lasts about 11 frames (0.37 s): the punch is held longer than any other phase.

## How it would work in Roblox (our game)
- **Animation (Blender, Rule 14):** charge 0.45 s (coil + sink), 2-frame strike, 0.35 s hold, then recover. The legs, hips and head all move (Rule 15).
- **Glow:** a `Highlight` on both arms while charging (FillTransparency 1, Outline orange, about 2 px). On contact, switch the punching arm to a white/purple fill for 0.1 s.
- **Starburst:** a camera-facing `BillboardGui` or a ParticleEmitter with one spiky white flipbook frame, 2 frames long, at the head/fist on release.
- **Cone + rings:** a cone mesh along the arm (scale out over 2 frames), plus 2-3 thin ring meshes at the fist.
- **Shockwave ring:** one thin torus mesh, vertical, centred on the torso. Scale it 1 to 3 times over 0.17 s while transparency goes 0 to 1.
- **Hitstop:** freeze both rigs for about 0.06-0.08 s on the contact frame. This is what makes it read as a "Black Flash".
- Mobile: every piece is 1 mesh or 1 emitter with a short life. Pool them.

## Takeaways for our game
- **Heavy = long readable charge + very short strike + long hold.** The time ratio is about 15 : 2 : 11 frames.
- **Colour tells the state:** orange outline while charging, white/purple flash on impact.
- **One giant ring** sells the impact more than lots of particles.
- Good template for **Todo's Black Flash move** and any class's heavy attack.
