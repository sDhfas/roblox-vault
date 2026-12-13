---
tags: [reference, animation, combat, jjs]
source: user-supplied video "videoplayback.mp4" (YouTube, Moon Animator tutorial, 16:37)
added: 2026-12-08
---
# REF - JJS R6 M1 Animation Tutorial
Back to [[References Index]] · used by [[Changelog]] (session 28) · rules 11-13 in [[00 Start Here]]

## What it is
A Roblox **Moon Animator** tutorial ("In this video we learn: r6 stuff!") that builds a **JJS (Jujutsu Shenanigans)-style R6 M1 combo** from scratch on a plain baseplate, keyframe by keyframe, with playback previews between steps. The finished combo plays at full speed in the intro (0:03-0:08) and again during the final polish pass (14:24-16:32).

## Timeline (what happens when)
| Time | Section |
|---|---|
| 0:00-0:03 | Title card "In this video we learn - r6 stuff!" |
| 0:03-0:08 | **Finished combo, full speed** (best reference: see breakdown below) |
| 0:08-0:50 | Setting up the rig in Moon Animator; posing the **fighting idle** |
| 0:50-2:30 | **M1 #1 (right straight)**: wind-up, impact pose, leg kicked back; preview at ~2:16-2:28 |
| 2:30-4:00 | Polishing #1 (torso twist, arm tuck), previews 3:24-3:56 |
| 4:00-5:15 | Keyframing the hold/drift after impact; "Example:" inset at 5:00-5:04 shows the target pose |
| 5:15-7:40 | **M1 #2 (left straight)**, mirror of #1 with the other leg kicked back; previews 6:16, 6:36-6:44 |
| 7:40-8:15 | Playback of #1 -> #2 chained (8:03-8:11) |
| 8:15-10:20 | **M1 #3**: arm/leg timing passes |
| 10:20-10:36 | **M1 #3 result: deep low lunging body blow** (front leg far forward, rear leg straight back, torso pitched way forward, fist at chest/stomach height) |
| 10:36-12:36 | Refining #3 and the transition out of it |
| 12:36-12:47 | **M1 #4 heavy**: arm raised high behind the head, body leans back, then the overhand whips over and down |
| 12:48-13:05 | **Charge pose**: hunched deep crouch, both forearms crossed in front of the face (text: "Forgot to animate the right arm here lol, correction later") |
| 13:05-14:20 | Fixing the charge/heavy and the recovery |
| 14:24-16:32 | Final review + polish: playbacks of the whole chain, the charge pose held (15:23-15:36), punches (15:47, 15:57, 16:02-16:10), overhead (16:15) |

## Frame-by-frame breakdown of the finished combo (0:03.6-0:07.5, at 10 fps)
- **Fighting idle (3.6-4.2):** crouched low, legs wide and staggered, torso a bit forward, **both fists up by the face**, small bounce; arms open out to shoulder height as it bounces.
- **M1 #1, right straight (snaps in at 4.3):** goes from guard to FULL extension in about **1 frame (~0.1 s)**.
  - Punching arm dead straight at shoulder height; torso turned about 45° into it and pitched forward.
  - **Rear leg kicked way back, about 60° (almost horizontal)**; front leg forward.
  - Off arm tucked back by the body.
  - **HELD with a slow drift from 4.3 to 4.8 (~0.5 s)**. This hold is what makes it feel heavy.
- **Rebound (4.9-5.6):** the body comes back up into the open-arm guard bounce. It does NOT reset to a neutral idle; it bounces through the guard.
- **M1 #2, left straight (5.7-6.1):** the wind-up raises the punching arm up by the head, then the same snap + held impact with the other leg kicked back.
- **Into the heavy (6.2-6.7):** straight from the #2 hold into a **hunched deep crouch with both arms crossed in front of the face** (the charge), then an explosive release (6.8-7.1) and recovery to guard (7.2-7.5).

## Animation principles to copy (JJS feel)
1. **Snap, don't ease, into the hit**: 1-2 frames from wind-up to full extension.
2. **Hold + drift on impact**: keep the impact pose and keep pushing it slightly further for 0.15-0.5 s.
3. **Whole body**: the torso twists 40-60° and pitches forward 20-35°, the body drops low, and the rear leg kicks far back (~60°).
4. **The off arm tucks back** (counter-balance); it doesn't stay in guard.
5. **Wind-up raises the punching hand by the head** (cocked high), not by the hip.
6. **Bounce through an open guard between hits**: never back to a neutral idle (matches Rule 13).
7. **Heavy = charge then explode**: a hunched crouch with forearms crossed over the face, a beat of stillness, then release.
8. **The low hit**: a deep lunge where the front leg goes far forward, the rear leg straight back and the body nearly level, punching at stomach height.

## How it was applied (session 28, `AnimClips` "M1 v5" block)
The 3-punch structure + charge-to-finisher is adapted per character. **Noritoshi is untouched** (bow shots, per the user).
- **Aoi Todo** (Rare, disruption / close-range brawler): right straight, left straight, low lunging body blow, then **charge (arms crossed) into a front push-kick** (the finishing kick that stuns stays, per the user's earlier rule). Full-power holds.
- **Yuki Tsukumo** (Legendary, heavy hitter, mass / stagger): slower and deeper.
  - Heavy right straight, then an **overhand hammer** (the tutorial's 12:36 heavy: arm cocked high behind the head, whipping down), then the deepest low lunge.
  - **Charge into an axe kick.** Longest holds and the biggest drops.
- **Mechamaru** (Uncommon, ranged / zoning puppet): mechanical precision, so snappier, shorter holds, less lean, crisp symmetric guard.
  - Right straight, left straight, a **low lunging double palm**, then **charge into a thruster side kick**.

## Takeaways for the game
- The ~0.5 s hold in the tutorial is a showcase length; in game the hold is ~0.15 s (combo cadence 0.34-0.4 s) and the hit-stop makes up the rest.
- We can't use the creator's animation file (Roblox only plays animations owned by the game's creator); these are recreations in our procedural RigAnimator.
