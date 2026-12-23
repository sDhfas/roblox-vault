---
tags: [system, animation, combat]
status: waiting for review
updated: 2026-12-22
---
# Combat Animation v5
Back to [[Systems Index]] · [[Blender Animation Pipeline]] · [[TRAIN - Animation Lessons (read before animating)]] · since v319

![[combat_v5_m1.jpg]]
![[combat_v5_moves.jpg]]

> [!important] v6 (2026-12-21, place version 346) replaced Yuki's and Sukuna's combos
> - **Yuki** (`yuki_m1.py`): straight .20, straight .20, hook .23, **hand-plant back kick** .23. Never give her a raised guard: an R6 arm has no elbow, so it looks like a plank.
> - **Sukuna** (`sukuna_m1.py`): straight .24, overhand .23, rising hook .27, front kick .40.
> - **Life:** `flow` = arms, head and body are springs chasing their keys (they drag and swing past); `tight` = exactly on the key at the hit.
> - **`au` = 1:** the hips ride on the legs. Get low with a wide stance, not by sliding the legs up into the body: they stick out through clothes. `poke.py` measures it, `film.py` draws film strips.
> - `clip.stepLead`: how long before the hit the shove comes (back kick 0.2 s, so her hands don't slide).
> - Blender file: `Combat_v6.blend`. The table below is v5 for those two.

## What uses it
| Who | M1 (hit times) | Other clips | Stance |
|---|---|---|---|
| Yuki | jab .20, cross .20, hook .23, uppercut .23 | (moves stay in BlenderYuki) | heavy boxer |
| Kamo | standing .22, quick low .22, high .23, long draw .46 | Pierce, Blades, Snare, Scale, reload | archer, bow in hand |
| Reggie | overhand .20, sidearm .20, from the hip .21, step-in .36 | (moves stay in BlenderReggie) | loose hands |
| Sukuna | lead .24, cross .23, hook .27, front kick .40 | Dismantle, Lunge, Cleave | relaxed, always on |

Times = seconds from the click. The server reads the same `hit` events, so damage lands when the fist does.

## Where it is
- Data: `ReplicatedStorage.Shared.CombatClips` (generated, never hand-edit). Copy: `Assets/Animation/CombatClips.lua` (identical).
- `AnimClips` puts the M1s and Kamo's moves in place, `BlenderBossCasts` hands out Sukuna's three casts.
- `RigAnimator`: stances, `bodyScale` (feet stay planted on the 1.4x boss), blending, walking legs under an attack.
- `CombatController`: `SWING_LIMB` (which limb glows), `stepIn` (the shove with the strike).

## RigAnimator, new
- **Stance:** on in a match, or `CombatTime` (6 s) after the last clip. Class to stance: `STANCE_OF`. The character attribute `CombatStance` tells other scripts (this client only).
- **`clip.exit`:** a hit that is not followed up turns back to the stance from here. `action.chain` = the next click is already queued, keep loading.
- **`clip.lockLegs`:** the clip keeps its own legs while walking (kicks).

## To change a clip
1. Edit the keys in `Assets/Animation/combat_clips.py` (Yuki: `yuki_m1.py`). A pose = root turn, body offset, two foot spots, two arm directions + slide, head.
2. `python combat_clips.py` prints turn per frame, floor contact and foot slide. `combat_look.py` draws picture strips.
3. `python export_clips.py --blend` keys the Blender rig (`Combat_v5.blend`, one take, a marker per clip) and writes `CombatClips.lua`.
4. Put the text into `Shared.CombatClips`.

**Keep:** planted foot moves 0.000, nothing under the floor, no joint above about 40 degrees per frame.

## Not done
- Flame Arrow, World Cutting Slash, Mai, Yuki's and Reggie's moves keep their animations.
- The user's prompt was cut off at "4.2 Sukuna".
