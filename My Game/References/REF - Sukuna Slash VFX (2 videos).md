---
tags: [reference, video, vfx, sukuna, slash]
date: 2026-12-13
source: user videos "videoplayback.mp4" (anime compilation, 4:26, 640x360, 24 fps) and "videoplayback_1.mp4" (Roblox Studio slash showcase, 7.6 s, 30 fps)
---
# REF - Sukuna Slash VFX (2 videos)
Back to [[References Index]] · [[00 Start Here]] · [[Changelog]]

The user asked to rework Sukuna's slash VFX (Dismantle, hit slices, Cleave) **using these two videos as actual references**, keeping the old identity (black ink stroke + white rim). Implemented in v246, `ReplicatedStorage.Shared.SukunaFX`. Backup of the old module: `ServerStorage.Backups.SukunaPreRazorPass`.

## Video 2: Roblox showcase (dark baseplate, red/white slashes)
![[REF_sukuna_slash_showcase.png]]
| Component | What it does |
|---|---|
| Cast burst | **One frame** of red radial spikes with a white core and one long horizontal streak, at the hand. Gone the next frame. |
| Projectile | Comet/needle: fat bright head, long tapered tail. **Thins as it flies**, last frame is a hairline, then gone. |
| Colour | Whole slash **flickers white <-> red** on alternate frames for the first 2-3 frames. |
| Cleave X / V | Two crossing needles appear at **full length on frame 1**, glow, then **shrink toward their centre** (not a fade). ~0.25 s total. |
| Secondary | Crisp **4-point star glints** (white or red) pop around the target for 1-3 frames; tiny **red ember dots**. |
| Restraint | Nothing lingers. No smoke. Dark background makes the red/white read instantly. |

## Video 1: anime (Sukuna vs Mahoraga compilation)
![[REF_sukuna_slash_anime.png]]
| Time | What to take |
|---|---|
| 0:01.3 | Cleave as a **web of straight black strokes**, wedge-ended, crossing the whole frame. |
| 0:08.6 | Dismantle cuts left in the air as **thin crescent hairlines**. |
| 0:20.7 | **Impact frame** (washed-out monochrome) + a **star glint on the cut point**. |
| 1:24.8 | **Black core + white rim** needles in crossing bundles, often **two parallel lines**. |
| 1:27.0 | **Thin red glowing slits** in the dark after the cut. |
| 1:29.0 | World cut: thick ragged black slash on a white negative frame. |

## What changed in our VFX (v246)
![[Sukuna_slash_before_after.png]]
- **Blade** (new primitive, `blade()`): asymmetric needle (long tail, widest near the lead tip), deep-red haze + white rim + black ink core. Appears at full length, lands 25% fat and settles, **flickers white -> red -> ink** (0-34 ms, 34-70 ms), holds, then **snaps thin while the tail slides into the lead tip** (ease-in, ~58% shrink, 7% follow-through). Minimum width grows with camera distance so it reads from far away.
- **Echo hairline** beside every cut (anime double line).
- **Red slit** (`slit()`) that glows ~0.45-0.6 s after the blade is gone; Cleave's 8 slits build a web.
- **Starburst** (`flare()`, 1 frame) on release / hit / grip / finisher, **4-point glints** (`glint()`), **red embers** (`bloodSparks()`, one emitter burst).
- **Dismantle**: near-straight needle (was a wide "C" crescent), thins in flight, hairline echo, **cut scar on the floor** (ink + cooling red seam) instead of the dust clouds; small bite burst where a wall stops it.
- **Impact frame** (`impactFrame()`, 2 frames of desaturated contrast) only for the victim of a Dismantle hit and near a Cleave finisher.
- Removed: the 9-stroke random scribble on every hit, the pale-blue rims, the big lane dust.
- Tried and dropped: tip trails (made a white "bracket" box), a comet Trail (rendered as a flat bar), PointLights on bursts (Future lighting smears them over 3+ frames as a pink floor wash).

## Checks
Solo playtest on the lobby training dummy: Dismantle x2 + hits, Cleave grip/8 cuts/throw, wall-stopped Dismantle, ~90-stud camera. Peak 33 effect anchors, **0 left afterwards**, console clean. Server logic, damage, hitboxes, cooldowns untouched. World Cutting Slash only picks up the new `slice()` for its one apex cut; the rest of it is unchanged.
