---
tags: [reference, animation, m1]
---
# REF - M1 v4 (Todo + Yuki rework)
Back to [[00 Start Here]] · lessons: [[TRAIN - Animation Lessons (read before animating)]] · replaces [[REF - Video M1 Copies 2 (Todo cyan, Yuki purple)]]

The user asked Claude to rebuild the M1s itself, not copy video frames: "try to invision what gets the person there and create the fluid movements" (2026-12-09).

![[M1v4 preview.png]]

## How every hit is built
1. **Load:** a moving hold. The torso keeps coiling slightly so the pose never freezes.
2. **Release:** the hips turn first.
3. **Strike:** 2 frames, arriving at full speed ("sharp" key). The arm lags the torso by 0.025 s and the head by 0.05 s.
4. **Overshoot:** the body carries past the target.
5. **Settle**, then a slow drift. That drift **is the next hit's load** (Rule 13), so nothing resets.

Other rules for every hit:
- The feet are planted IK targets. The lead foot steps in on contact and the back foot gathers in the follow-through. The body sinks on its own when the stance widens.
- The free arm pulls back to the hip. Guards stay low (no raised hands).

## Aoi Todo (heavy brawler)
| # | Move | Contact (s into clip) | Clip / gap (s) |
|---|------|---|---|
| 1 | Right hook: the arm swings out wide and crashes into the target in front | 0.23 | 0.53 / 0.48 |
| 2 | Left hook, already loaded by hit 1's follow-through | 0.13 | 0.50 / 0.45 |
| 3 | Right uppercut: sinks out of the left hook, then drives up through the legs | 0.20 | 0.53 / 0.48 |
| 4 | Heavy **left straight** finisher: long readable coil, big step-in, held impact. No kick | 0.33 | 1.17 |

## Yuki Tsukumo (fast)
| # | Move | Contact (s into clip) | Clip / gap (s) |
|---|------|---|---|
| 1 | Left straight, chambered at the hip | 0.20 | 0.47 / 0.42 |
| 2 | Right body hook: sinks and rips into the body | 0.17 | 0.47 / 0.42 |
| 3 | Left **uppercut**: deepest dip, then rises and leans back | 0.17 | 0.50 / 0.45 |
| 4 | **Spinning back kick** (details below) | 0.17 | 0.83 |

How the spinning back kick works:
- She turns right and pivots on her left foot.
- Her body leans away from the target and her right heel drives straight back into it, at waist height, about 2.2 studs in front of her hips.
- She holds the kick, then the spin carries on to face front.

## Files and how to change them
- `Assets/Animation/combos4.py`: the key poses (read the header for the pose format).
- `Assets/Animation/r6_ik.py`: the IK solver, the spline and the overlap.
- `Assets/Animation/v4tools.py`: contact sheets.
- Re-bake in Blender:

  ```python
  import sys
  sys.path.insert(0, ANIM_DIR)
  import combos4
  combos4.export(ANIM_DIR + "/baked_v4.json")
  ```

  Then paste the two `RAW` entries into `ReplicatedStorage.Shared.BlenderClips`. Check the sum of all numbers × 100 before and after pasting.
- If a clip length changes, also update `Config.Combat.ClassGap` (gap = clip length - 0.05).
- `SWING_LIMB`:
  - Todo: R Arm, L Arm, R Arm, L Arm.
  - Yuki: L Arm, R Arm, L Arm, R Leg.

## Bugs found while building
- [[Bugs]] #18: arm Euler flip.
- [[Bugs]] #19: the back kick leaned into the target.

## User verdict on v4 (2026-12-09 18:32)
- Yuki's spin kick: good. Add a **hand plant** for weight, and fix the double 180 at the end ([[Bugs]] #20).
- A missed finisher did a stomp ([[Bugs]] #21).
- **The punches look like swings and must be rubber bands** (Rule 17):

  > "you start down, tilt the hand pull back whilst the body follows to insure it looks like a heavy punch, once in the "loaded position" aka as far back as the will go before releasing the punch you let go of all that tension and release it forward like a cannon with the body following suit. the other hand should look like momentum for the punch. This is a very important lesson we are close to m1s but far"

## v5 (session 35, v114): what changed
- `combos5.py`: the `punch(side, kind, (start, load, creep, contact))` builder makes every punch a rubber band (kinds: straight, body, upper, heavy).
- **Todo:** R straight, L straight, R uppercut, heavy L straight.
- **Yuki:** L straight, R body shot, L uppercut, then spin, dive, **hands planted**, mule kick, push up, face front.
- Clips: Todo 0.53 / 0.50 / 0.53 / 1.20 s. Yuki 0.47 / 0.47 / 0.47 / 0.87 s.
- Contact: about 0.23 s into the clip for Todo, about 0.2 s for Yuki.

## User verdict on v5
_(pending)_
