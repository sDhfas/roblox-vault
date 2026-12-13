---
tags: [reference, video, animation, m1]
date: 2026-12-08
---
# REF - Video M1 Copies 2 (Todo cyan, Yuki purple)
Back to [[References Index]] · [[00 Start Here]] · earlier pair: [[REF - Video M1 Copies (A and B)]] · pipeline: [[Blender Animation Pipeline]]

The user sent two clips on 2026-12-08 at 23:36. Their instruction: *"analyze these videos and write what you have noted in obsidian. Break these down frame by frame and copy them. The purple trail should be yukis m1s and the blue should be todos. Copy these to a tea and add them to the game use blender."* Just before that they said: *"these still look bad"* and *"i dont want slams i want punches"*.

| Clip | File | Trail | Who | Angles in the clip |
|---|---|---|---|---|
| c1 | `Media/2026-12-08_23-33-09 Todo cyan M1s.mp4` (4K, 60 fps, 36 s) | cyan | **Aoi Todo** | front 0-3 s, **top-down 3-12 s**, behind 13-18 s, side 20-30 s, **front 30-36 s** |
| c2 | `Media/2026-12-08_23-34-22 Yuki purple M1s.mp4` (4K, 60 fps, 28 s) | purple | **Yuki Tsukumo** (Garuda out) | **front 0-6 s**, side 6-11 s, behind 11-18 s, 3/4 18-22 s, top-down 23-28 s |

Frame numbers below are the **video's own 60 fps frames**. Keys in Blender sit on exactly these frames (`refcombos2.F(n) = n/60`).

## What JJS does that we didn't (the big lessons)
1. **The hitting limb glows.** The whole arm turns into a solid neon block (cyan or purple) from the first frame of the swing to the end of the follow-through. A wide arc trail sweeps behind it during the 2-4 strike frames.
2. **The swing starts with a 1-frame snap.** For example, c1 front 1927 → 1928, and top 228 → 229: idle on one frame, and the arm is already out on the next.
3. **Then a real wind-up.** The torso twists away and the arm pulls back out at shoulder height for about 0.2 s.
4. **Then a 2-4 frame whip** across the front, a held follow-through, and a guard pose. These are **hooks and straight punches. No overhead smashes** (the user said the same thing).
5. **Hit to hit is about 0.58 s** (Todo top view: presses at 229 / 264 / 300 / 336). The finisher holds its follow-through for about 0.45 s.
6. **The head stays on the target** while the torso twists 60-80°.

## Aoi Todo (cyan) frame by frame (top view c1 226-399, cross-checked with front 1920-2154)
Seen from straight above, his front faces the bottom of the screen and his right arm is on screen-left.

| Hit | Frames | What happens |
|---|---|---|
| 1. **Right hook** | 229 snap · 230-236 wind-up · 238-241 hold · 242 release · 243-246 whip · 247-251 follow-through · 252-261 guard | 229: the right arm glows, hanging slightly out. 230-236: the torso twists right about 35° and the arm swings back and out to shoulder height (behind-right). 242-246: it whips across the front with an arc trail, and the torso turns left about 70°. 247: the arm points to his LEFT side, level (front view 1928: arm horizontal across, right foot pushed back and out). 252-261: guard, both fists low in front with the right forearm raised. |
| 2. **Left hook** | 264-298 | An exact **mirror** of hit 1, 35 frames later. |
| 3. **Wide left sweep** | 300 snap · 305-313 arm held straight out to the LEFT side, level · 315-318 big sweep · 322-334 guard | The body spins about 80° right as the arm crosses. Front view 2046-2054: a hard lean to his right, and the arm ends low in front. |
| 4. **Right hook finisher** | 336-399 | Same as hit 1, but the follow-through is **held until about 382** with a deeper lean (front view 2092-2142, big "Z" trail). Slow recovery, idle at 399. |

## Yuki Tsukumo (purple) frame by frame (front view c2 60-303)
The camera is in front, so her right arm is on screen-left. In the video the presses are spaced out with idle in between. In the game the hits are chained (Rule 13).

| Hit | Frames | What happens |
|---|---|---|
| 1. **Left overhand straight** | 71 snap · 72-80 wind-up · 82 release · **84 contact** · 84-91 hold · 92-99 recover | 73-80: the torso winds **left** about 55°, the left fist cocks up behind her head and the right arm drops forward. 82-84: the torso unwinds and **both fists drive at the target at chest height** (both white hand ends face the camera). 92-97: arms lower, still forward. |
| 2. **Right low hook** | 121 snap · 123-130 deep twisting crouch · 131-134 rip up · **134** · 136-142 follow across · 144-155 recover | 128: the torso is folded about 50° and twisted right, head down. 134: the right fist comes up from low, and the left arm comes up high as a guard. 138: the fist carries across to her left. |
| 3. **Left low punch** | 181 snap · 183-189 fold forward + twist · 190-194 unwind · **195** contact · 195-201 hold · 202-209 recover | 188: folded about 45°, both arms low and back. 195: the left fist drives **low at the target**, the right fist up at chest height, lunging on the left foot. |
| 4. **Finisher: spinning back kick** (corrected by the user: *"yukis is a spinning back kick ... on the last m1"*) | 241 snap · 244-247 right knee chambers, arms wide · 249-255 hop-spin to the right until her **back faces the target** · **259 contact**: torso tips away, right leg drives straight back into the target · 259-293 **long held kick** · 296-305 finishes the turn and stands | At 256-266 the big purple block close to the camera is her **foot**, not a fist (I first misread it as an overhead hammer punch). |

## How it's built (Rule 14: Blender)
- **Script:** `Assets/Animation/refcombos2.py`. Limbs are WORLD directions read off the footage (`W(forward, right, up)`) and the rig solves the joint angles. Head: `H(pitch, yaw)` stays on the target.
- **Rule 13 in the game:** `chain()` puts each hit's snap 3 video frames after the previous hit's recovery pose. The guard flows straight into the next wind-up; it never goes back to idle mid-combo.
- **Bake:** `bake()` samples 30 fps to `baked_v2_AoiTodo.json` and `baked_v2_YukiTsukumo.json`, which go into `ReplicatedStorage.Shared.BlenderClips` (checksummed on insert).

| | Clip lengths (s) | Hit at (s into clip) | Gap per press (`Config.Combat.ClassGap`) |
|---|---|---|---|
| Todo | 0.57 / 0.60 / 0.60 / 1.10 | 0.30 each | 0.52 / 0.55 / 0.55 |
| Yuki | 0.50 / 0.53 / 0.43 / 1.10 | 0.27 / 0.30 / 0.27 / 0.33 | 0.45 / 0.48 / 0.38 |

- **Glow:** `CombatController.M1_GLOW`: Todo cyan (95, 225, 220), Yuki magenta (240, 80, 235). A `Highlight` on the swinging limb, plus a wider trail (lifetime 0.2 s).
- **Trail limb per hit (`SWING_LIMB`):**
  - Todo: R, L, L, R.
  - Yuki: L arm, R arm, L arm, **R leg** (the back kick).

## Bug found and fixed while doing this ([[Bugs]] #16)
RigAnimator blended clip keys as raw Euler numbers. When an angle crossed ±180 (for example 144 → -176), the arm spun almost a full turn in one frame. Baked clips now blend as **rotations (CFrame slerp)**, so fast spins (Yuki's spinning back kick) and big whips are safe. In the test, the worst joint step over a full Todo combo was 79° in one 60 fps frame. That is the authored 2-frame whip, not a glitch.

## Self-critique (honest)
- **My mistake, caught by the user:** I read Yuki's last M1 as a knee, a spin and an overhead hammer punch. It is a **spinning back kick**. The purple block close to the camera at 256-266 is her foot. Re-keyed in Blender and re-baked before import (v109).
- The poses were read by eye from 4K frames, from the best angle per character (top for Todo, front for Yuki). Elevations (how high an arm is) are the least certain, especially Todo's guard pose and Yuki hit 2's crouch depth.
- Todo hit 2 is a straight mirror of hit 1, which is what the top view shows.
- The in-game stills match the video closely: Yuki hit 1 has both fists at the target, Yuki's back-kick hold matches, and Todo's hook follow-through has the arm level across the body.
- If any hit looks off, tell me the **video time** and I'll re-key that hit from that exact frame.

## User review of v109 (2026-12-09 00:00) — in their words
> "We need the torso/whole body to turn with the hits like they have some weight just my arms are moving and it makes it look stiff. also yukis last m1 is completely broken its returning to a weird position. 3rd yuki m1 needs to be a uppercut. ALWAYS MAKE THE MOVEMENTS FLOW WITH OTHER BODY PARTS ADD TO OBSIDIAN. The hands are also randomly raising up for no reason. Todo's entire m1s are broken number 1 looks more like a slap let the arm swing out and crash into the target infront of him same with 2 and 3. 4 of todo looks like it wants to be a punch but turns into a floruish downslam kick."

| Problem the user saw | Why it happened | What v3 changed |
|---|---|---|
| Only the arms move, stiff | R6 legs stayed facing forward while the torso twisted; no step, no weight shift | Legs twist with the torso (`hip` 0.8), step in + sink on contact, weight back on the wind-up |
| Todo 1-3 look like slaps | The fist swept past the target to the side (follow-through pointed at his left) | The fist now lands **in front**, on the target, with a small overshoot |
| Todo 4 turns into a flourish kick | Long hold with a big leg pose and deep lean | Heavy full-body punch, legs stay in a lunge, no kick |
| Yuki 3 | Was a low punch | Now a **left uppercut**: dip and coil, drive up through the legs, body rises |
| Yuki 4 returns to a weird position | Torso turned 180 for the back kick, legs did not ([[Bugs]] #17) | The whole body spins (`hip` 1.0) and keeps turning to face front |
| Hands raise for no reason | Raised guard poses and a fist cocked behind the head | Low guard only; the other arm pulls back to the hip at contact |

- Script: `Assets/Animation/refcombos3.py`. Bakes: `baked_v3_AoiTodo.json`, `baked_v3_YukiTsukumo.json`. Saved as **v110**.
- **Status: not play-tested, and the user is still not happy with the M1s.** They are training Claude on animation from 2026-12-09 (see the training notes in [[References Index]]). Do not call these M1s finished.
- New rule from this review: **Rule 15** in [[00 Start Here]].

## Media
- In-game stills: ![[M1v2_ingame.jpg]]
- Blender vs video (Yuki, front): ![[M1v2_yuki_front_compare.png]] (its last row is the old hammer version)
- Blender vs video (Yuki back kick, final): ![[M1v2_yuki_backkick_compare.png]]
- Blender vs video (Todo, top): ![[M1v2_todo_top_compare.png]]
- Videos: `Media/2026-12-08_23-33-09 Todo cyan M1s.mp4`, `Media/2026-12-08_23-34-22 Yuki purple M1s.mp4`
- Frame sheets (60 fps): `sheet_top_a/b/c` (Todo top), `sheet_c1_front_*` (Todo front), `sheet_y60_1/3`, `sheet_yf2/4`, `sheet_y_front` (Yuki front).

## Takeaways for the game
- JJS M1s are **punches with a glowing limb**: snap, wind-up twist, 2-4 frame whip, hold, guard. Use this template for every future class's M1s.
- Read hooks from the **top view** and heights from the **front view**. One angle alone always leaves one axis wrong.
