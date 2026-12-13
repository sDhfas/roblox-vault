---
tags: [reference, training, video, animation, m1, combo, blender]
date: 2026-12-09
source: user training video "important_combo_research (2)" (17:53, 1920x1080, 60 fps). Narrated real-time Blender session by a Roblox dev (Studio watermark "bizfr"), ends with a promo for their Marvel-inspired game
---
# REF - TRAIN Combo Research 2 (Blender punch combo walkthrough)
Back to [[TRAIN - Animation Lessons (read before animating)]] · [[References Index]] · [[00 Start Here]]

The user's label: **"important combo research"** (second file). File: `Media/Training/TRAIN important combo research 2.mp4` (222 MB).

## What it is
A long, narrated, start-to-finish session: **animating a 2-punch fist M1 chain on an R6 character in Blender**, exporting it, testing it in Roblox Studio, and showing it in a game.

![[TRAIN_combo2_overview_1.png]]
![[TRAIN_combo2_overview_2.png]]
![[TRAIN_combo2_blender_frames.png]]

## Setup seen on screen
- Blender, Animation workspace, **60 fps**, frame range 0-351.
- The rig comes from the **"Rbx Animations" add-on** panel: Rebuild rig, Create IK, Import FBX, Map keyframes, Apply armature, Export.
- **Bones:** MasterControl, Torso, Head, Left/Right UpperArm, Left/Right UpperLeg, and **LeftLeg-IKTarget / RightLeg-IKTarget**.
  - **The legs are on IK.** The feet stay planted where you put them while the torso twists and dips. That is how the whole body can move without the legs flying around.
- The character mesh is the dev's own avatar, imported for real-scale posing.
- Auto Keying is on. The Dope Sheet shows dense keys at the start of each punch and spread-out keys after.
- **Export:** the Blender add-on exports, then the Roblox "Blender rig exporter / animation importer" plugin imports into Studio (14:08-16:16). The Studio Animation Workspace lists clips such as **FistM1-1 … FistM1-5**, "Cap Shield Kick" and "Fixed Running Posing".
- **In-game test** from 16:24 (blue-shirt avatar), then promo clips of their game ("combat clash … Marvel inspired").

## His workflow (narration transcribed offline and rough; key ideas checked against the screen)
1. **First pose, then one frame later a slightly bigger windup.** That is the anticipation: "a slight more winding up … the anticipation of the punch".
2. The punch **happens faster at the end**: the strike frames are close together.
3. **You can't stop dead on the strike pose.** "You can just stop immediately … that's not how that works." Add an **exaggeration frame a little past the strike (forward more), then move back into place.** This is overshoot and settle.
4. **Order of work: torso first, then arms, then the head last.** He calls the head "kind of what makes the whole thing". The head's follow-through (it moves back after the torso) is the final touch.
5. **The other arm:** in a boxing style "your arm is always pretty much up" as a guard. This is a stylistic choice; our user dislikes random raised hands, so a guard must be a clear, consistent pose, not a drift.
6. **Body shots** use the same workflow with a downward angle: anticipation, exaggeration, ease back into the original pose.
7. **Chaining punch 2:** it starts about 11 frames after punch 1's start, from punch 1's in-between pose. He **deleted a key that made the transition too long**, so punch 1 eases straight into punch 2.
8. **In-betweens** are where the smoothness comes from. He mentions a separate video on in-betweens.

## Takeaways for our game
- **IK legs are the missing piece in our Blender rig** (`r6_anim.py` is pure FK, and our legs are aimed by direction). With IK targets the feet stay on the floor while the torso twists, dips and lunges. That is "weight". Plan: add `LeftLeg-IKTarget` / `RightLeg-IKTarget` to our rig and solve the leg angles from foot positions, like the R6 IK + FK rig on the DevForum: https://devforum.roblox.com/t/r6-ik-fk-blender-rig/3586405
- **Order:** torso, then arms, then head. **Anticipation, then a fast strike, then an overshoot frame, then settle.**
- **Chain from the in-between, not from a reset.** Delete keys that slow the hand-off (Rule 13).
- **60 fps keys** for punches. Our 30 fps bakes lose the 1-2 frame overshoot; consider baking at 60.
