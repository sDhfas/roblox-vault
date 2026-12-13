---
tags: [reference, animation, wip]
---
# REF - Video M1 Copies (A and B)
Back to [[00 Start Here]] · [[Blender Animation Pipeline]] · [[REF - JJS R6 M1 Animation Tutorial]]

The user sent two clips on 2026-12-08 and asked for them to be "copied directly in Blender".
- Source A: `4ac5f3e3-2026-12-08_20-20-48.mp4`
- Source B: `7ab5d627-2026-12-08_20-21-13.mp4`
- Both are 60 fps with a high camera in front of the character (about 50° down), so the character faces the camera.

**Status (paused when the user asked for Garuda): IN PROGRESS.**
- Video B is on its third comparison pass.
- Video A is authored but has not been compared yet.
- Nothing is wired into the game yet.

## Video B: one flowing 4-hit chain (cyan glow on the hitting limb)
| Hit | Time (s) | What happens |
|---|---|---|
| 1 | 0.85 – 1.42 | **Left overhand down-strike.** The left arm cocks up and back by the head while the right arm drops forward as a guard. At 1.05 the body folds forward hard (you see the top of the head) and the left fist drives down-forward. Hold and drift until 1.15, then an open-arm recovery. |
| 2 | 1.45 – 1.98 | **Right overhand + sweep.** The right arm winds over and behind the head while the body folds and turns right. It snaps to point at the target (1.66), hits down-forward (1.69), then **keeps sweeping horizontally across the waist** to the left (1.72 – 1.80). |
| 3 | 2.00 – 2.45 | **Left windmill.** The left arm goes up, then **over the head** to the right side (2.08 – 2.15). It whips down to the target in about 2 video frames (2.185) and lands low-forward at 2.22. Then a **rising backhand** goes up across to the right (2.32). |
| 4 | 2.48 – 3.45 | **Finisher.** The right arm is cocked up-forward-out and HELD for about 0.15 s (anticipation), then drops (2.68). A **horizontal hook sweeps across the waist and FREEZES about 0.45 s** (2.75 – 3.20): torso turned about 90° left, face still on the target, right leg braced wide, left arm flung back. |

## Video A: 4 separate presses, each settling toward idle (no glow)
| Hit | Time (s) | What happens |
|---|---|---|
| 1 | 2.03 – 2.67 | **Right windmill smash.** The arm goes out, up, and back over the top in a full circle, then smashes down-forward at 2.28. The body folds very deep (only the hat top shows). Hold until 2.43, then an arms-spread recovery. |
| 2 | 2.77 – 3.40 | The same smash with the **left** arm (impact 3.017). |
| 3 | 3.57 – 4.13 | A windmill over the top, then a **low horizontal sweep** across the front (3.77). It ends folded and crouched, then rises. |
| 4 | 4.37 – 5.65 | **Finisher.** Coils right (back half-turned to the target), then unwinds left with a low-to-high sweeping right arm. Lunges forward and **freezes about 0.7 s** side-on with the right arm raised out past the target. |

## How it is being copied
- `Assets/Animation/refcombos.py` keys each pose at the video's own timestamps.
- Limbs are given as **world directions read off the footage** (`W(toward target, char right, up)`), and the rig solves the joint angles exactly.
- `vidcmp.py` renders the rig from the video's camera, and the renders are compared side by side with the video frames.

## Self-critique log
- **Pass 1:** off-hand arms were on the wrong side or too high, the windmill was keyed too early, and timing was rounded to 30 fps.
- **Pass 2:** I found that guessing local angles fails under a big torso bend and twist. Fix: world-direction limbs plus a solver.
- **Pass 3:** I found a **rig bug**: quaternion keys flipped hemisphere, which made limbs swing the long way round. Fixed in `r6_anim.key` (hemisphere continuity). Also deepened the head and torso fold on impacts to match the hat-top view.

## Still to do
- Re-check pass 3 against the video.
- Compare video A.
- Ask which characters get A and B.
- Bake to BlenderClips and test in game.
