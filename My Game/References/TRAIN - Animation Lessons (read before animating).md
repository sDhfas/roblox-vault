---
tags: [training, animation, rules, home]
date: 2026-12-09
---
# TRAIN - Animation Lessons (read before animating)
Back to [[00 Start Here]] · [[References Index]] · [[Tips and Tricks]] · [[Blender Animation Pipeline]]

> [!tip] The central note is now [[ANIMATION_PRINCIPLES]] (2026-12-22). New lessons go there. This note keeps the older videos and stays valid.

> [!important] Claude: read this before making or changing ANY animation.
> The user put these training videos together on 2026-12-09 because the Todo/Yuki M1s were stiff and arm-only. See [[REF - Video M1 Copies 2 (Todo cyan, Yuki purple)]].

## The training videos (all files in `References/Media/Training/`)
| Note | Video | What it teaches |
|---|---|---|
| [[REF - TRAIN Combo Research 1 (battlegrounds M1 tutorial)]] | `TRAIN important combo research 1.mp4` (3:21) | **Marked important.** Windup pose + strike pose first, the torso turns toward the swing, ease the curves, end pose of hit N = windup of hit N+1, combo settings (`can_cancel_at` etc.) |
| [[REF - TRAIN Combo Research 2 (Blender punch combo walkthrough)]] | `TRAIN important combo research 2.mp4` (17:53) | **Marked important.** Real Blender workflow: **IK legs**, 60 fps, anticipation, fast strike, overshoot frame, settle; torso first, then arms, then head last; chain from the in-between |
| [[REF - TRAIN General Animation (12 principles, Devgrams)]] | `TRAIN general animation training.mp4` (8:53) | The 12 principles on an R6 rig: anticipation, slow in/out, overshoot, timing, overlap; copy real movement; basics first |
| [[REF - TRAIN Heavy Attack (Black Flash look)]] | `TRAIN heavy attack black flash looking move.mp4` (5.8 s) | Charged heavy punch: 15-frame charge, 2-frame strike, 11-frame hold, orange outline glow, starburst, giant shockwave ring |
| [[REF - TRAIN Combat System Inspiration (Arczi)]] | `TRAIN combat system inspiration.mp4` (49 s) | Systems: sprint, stamina-gated M1s/heavies, block + guard break, M1 clash with a mash bar |
| [[REF - TRAIN Weird Cutscene Move (iai slash)]] | `TRAIN weird cutscene move inspiration.mp4` (20 s) | Cutscene pacing, an iai stance, **monochrome impact frames**, a delayed "falls apart" reaction |

The narration in the long videos was transcribed offline (pocketsphinx). The transcripts are rough but saved: `Media/Training/TRAIN transcripts (rough).txt`.

## THE LESSONS (apply all of them, every time)
### 0. PUNCHES ARE RUBBER BANDS (the user, 2026-12-09, marked "very important")
> "you start down, tilt the hand pull back whilst the body follows to insure it looks like a heavy punch, once in the "loaded position" aka as far back as the will go before releasing the punch you let go of all that tension and release it forward like a cannon with the body following suit. the other hand should look like momentum for the punch. This is a very important lesson we are close to m1s but far"

- Punches are **not swings**. A wide sideways arc reads as a slap or swing (v4 feedback).
- **The order of a punch:**
  1. **Start down.** The arm hangs.
  2. **Tilt** the hand back.
  3. **Pull back** while the body follows (the torso coils after the arm, and the weight rocks onto the back foot).
  4. **Loaded:** as far back as it will go. Hold a few frames of creep (tension).
  5. **Release like a cannon:** 2 frames, straight at the target in the side plane, with the body following (unwind and lunge).
  6. Overshoot, then settle.
- **The other hand is the momentum:** it comes forward while the punch loads, then **yanks back to the hip** as the punch fires.
- In code: `combos5.punch()`. The arm leads the torso by 0.02 s here (`ARM_LAG = -0.02`). Every release has a mid key so no joint turns more than ~110 degrees in a frame.
- **Weight on big moves:** for Yuki's spinning back kick the user wanted her to **plant both hands on the floor** and kick from there (a mule kick), so the move has weight.

### 1. Whole body, in this order
- **Torso first, then arms, then head last.** The arms and head arrive a few frames after the torso (overlap). (Combo 2, General)
- **The torso turns in the direction of the swing.** Momentum goes right to left, so the torso goes right to left. (Combo 1)
- **The legs stay planted with IK** while the hips twist, dip and lunge. The lead foot steps on big hits, and the back leg extends (Yakuza reference). Our FK legs were the main reason it looked stiff. **Next build step: IK leg targets in the Blender rig.** (Combo 2)
- **The rear arm pulls back** as the punch goes out (counter-motion). It is either a clear guard or pulled back; never a random drift upwards. (Heavy, Combo 1, user's Rule 15)

### 2. The shape of every hit
1. **Windup pose** (the key pose): a small pull back. This is anticipation. One frame later, a bit **more** windup.
2. **Strike**: very fast, **2-4 frames**, with keys bunched near the end.
3. **Overshoot frame**: slightly past the strike pose ("you can't stop immediately").
4. **Settle / hold**: ease back to the strike or follow-through pose. Hold longer on heavies.
5. **Follow-through**: the torso drifts back a bit, then the head moves last.
- Ratios seen: M1 about 19 frames at 30 fps (keys 0, 4, 5, 6, 7, 8, 14, 19). Heavy is charge 15 : strike 2 : hold 11.
- **Never leave curves linear.** Slow in / slow out on every channel. (Combo 1, General)

### 3. Chaining a combo (Rule 13)
- **The end pose of hit N is the windup of hit N+1.** Adjust it so it doesn't look awkward. (Combo 1)
- **Chain from the in-between.** Delete any key that makes the hand-off slow. (Combo 2)
- Each attack carries data: `can_cancel_at`, `walkspeed`, `cancel_into`, `recover_into`, `force` (Combo 1 settings). This replaces guessed press gaps.

### 4. Feel and effects
- **Hitstop** on contact, **arm glow/outline** on the striking limb, **white swing arcs**, and **one big shockwave ring** for heavies.
- **Stillness before a big move** (iai stance), then the hit, then a delayed reaction.
- **Monochrome impact frames** (black/white silhouettes) for finishers and ultimates.

### 4b. What makes a fighter look like he is DANCING (user about Kamo, 2026-12-21: "unacceptable")
- **What he did:** the torso swung 60 to 90 degrees on every shot, the feet were re-placed each time, the free arm was flung in big arcs, he sank and sprang up between shots.
- **What fixed it:** one stance for the whole combo. Feet planted. Torso turns 5 to 25 degrees. Only the working hand travels, and in a straight line.
- **Still distinct:** shots differ in height, draw length and weight shift, not in choreography.
- **Rule of thumb:** if a part moves and it does not load, throw or balance the attack, take the movement out.
- **R6 trick:** arms can't bend, so pull the arm back along itself and shoot it out. Legs can't bend either: get low by standing WIDE. (The old advice here, sliding the legs up into the hips, is wrong. User, 2026-12-22: "the legs are looking goofy they are like clipping within the body".)
- **Second time, same complaint (Sukuna's Flame Arrow, 2026-12-22, his words: "a weird little leprecaun dance").** Now Rule 21 in [[00 Start Here]]. What did it this time:
    - his hands rolled round and round each other while he formed the fire (looks like "wheels on the bus");
    - his body sank and rose on every press, three times in two seconds, and his chest rocked from side to side with it;
    - his head nodded on every beat; two extra steps in the middle.
- **What fixed it:** one step, then planted. Palm over palm, hands only move apart. One dip on the slam, one on the crush, otherwise he rises slowly. Head level, eyes on the enemy. Twice as slow. The growing fire does the work.
- **`dance8.py` counts it:** how often the chest goes up and down, tilts left and right, how often the head nods, how many steps. Run it on every clip.

### 5. How to keep improving (from the Devgrams + Draco talk)
- Study **real references** (fighting games, movies, sports, real life). Copy the posing and timing, then make it your own.
- **Basics first.** Get one clean, heavy punch right before fancy combos.
- Watch your animation **slowed down** many times.

## Systems ideas to build later (from Arczi's kit)
Stamina (M1/heavy/sprint/block cost, regen), guard break (white flash + stagger), M1 clash (lock + "spam" bar), sprint animation. Talk to the user before building any of these.

## Checklist before showing the user an animation
- [ ] Hips/legs turn with the torso; feet planted (IK) or stepping on purpose
- [ ] Anticipation, fast strike, overshoot, settle on every hit
- [ ] Torso first, then arms, then head (overlap visible in the Blender renders)
- [ ] Rear arm pulls back or holds a clear guard; no random raises
- [ ] Curves eased, no linear in-betweens
- [ ] Hit N's end = hit N+1's windup; no reset to idle mid-combo
- [ ] Watched in Play at normal speed AND slowed down, with screenshots
