---
tags: [reference, training, video, animation, m1, combo, tutorial]
date: 2026-12-09
source: user training video "important_combo_research" (3:21, 1280x720, 50 fps). Roblox Studio file "battlegrounds m1 combo tutorial", Studio user "distovi", reference clip "Yakuza 0/Kiwami: Style Switching Combos/Montage"
---
# REF - TRAIN Combo Research 1 (battlegrounds M1 tutorial)
Back to [[TRAIN - Animation Lessons (read before animating)]] · [[References Index]] · [[00 Start Here]]

The user's label: **"important combo research"**. File: `Media/Training/TRAIN important combo research 1.mp4`.

## What it is
A narrated tutorial: **how to animate a battlegrounds-style M1 combo** in the Roblox Animation Editor and plug it into a combo system. The reference is **Kiryu's Brawler style from Yakuza 0 / Kiwami**.

![[TRAIN_combo1_overview.png]]
![[TRAIN_combo1_yakuza_reference.png]]

## The method, step by step
The narration was transcribed with offline speech recognition, which is rough. Wording below is paraphrased and checked against the screen.
1. **Start from a reference of a real fighting game** (Yakuza, 0:10-0:22). In the reference punch, the lead leg lunges, the back leg is fully extended, the torso is turned into the punch, and the rear arm is pulled back.
2. **Only two poses matter first: the WINDUP pose and the STRIKE pose** (on-screen "#1. WINDUP POSE"). Pose the windup, copy its keyframes (Ctrl+C), go **a few frames** later and paste (Ctrl+V), then turn that copy into the strike pose.
3. **Hold:** the character holds for a moment before or during the attack (a short hold on the windup and on the strike).
4. **Momentum direction:** "the momentum is carried from right to left, so when I alter the torso I want to alter it toward the direction of the swing." **The torso leads the swing direction.**
5. **Follow-through poses:** do the same for the poses after the strike.
6. **Curves:** open the curve editor. **"The curves are very linear"**, so reshape them (ease) on the torso and every other part until it feels right.
7. **Next attack in the combo = take the end (follow-through) pose of attack 1 and use it as the WINDUP of attack 2**, then adjust it so it doesn't look awkward. This is exactly our **Rule 13**.
8. In the shown editor (30 fps timeline), one M1 is about **19 frames (0.63 s)**: keys at 0, 4, 5, 6, 7, 8 (dense around the strike), 14 (hold) and 19 (recover).

![[TRAIN_combo1_animation_editor.png]]

## The combo settings (on screen at 3:08)
![[TRAIN_combo1_settings_text.png]]

| Setting | Meaning |
|---|---|
| `anim_id` | the attack's animation |
| `can_cancel_at` | **when you can cancel this attack into the next one** in the combo |
| `walkspeed` | walk speed while doing the attack |
| `cancel_into` | name of the next attack in the combo |
| `recover_into` | which attack the combo resets to |
| `force_power_climax` | a forward force applied during the attack, if above 0 |

All defaults live in `ReplicatedStorage > Modules > ToolManager > ProcessSettings`. The tools shown are Brawler, BrawlerV2 and Katana.

## Result (2:27-2:40)
![[TRAIN_combo1_result.png]]
- About 0.35-0.45 s per hit.
- Feet step into every hit, hips twist hard, there is a kick in the chain, and white swing arcs trail the fists.

## Takeaways for our game
- **Windup pose + strike pose first, everything else after.** Key density is highest around the strike.
- **The torso turns in the direction of the swing.** That is the fix for "only my arms move".
- **Never leave curves linear.** Ease every part.
- **End pose of hit N = windup of hit N+1** (Rule 13, confirmed by this tutorial).
- Our `AnimClips` M1 entries should get `canCancelAt` (seconds into the clip when the next press may start), `walkspeed` and `force` fields, like `ProcessSettings`. That would replace the guessed `Config.Combat.ClassGap`.
