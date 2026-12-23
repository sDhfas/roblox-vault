---
tags: [system, animation]
status: v8, in the game since place version 364
updated: 2026-12-22
---
# Blender Animation Pipeline
Back to [[00 Start Here]] · Rule 14 and 19 · principles: [[ANIMATION_PRINCIPLES]] · checks: [[ANIMATION_QUALITY_CHECKLIST]] · the user's text: [[PROMPT - Animation Engine (2026-12-22)]]

> [!important] Newest folder: `Assets/Animation/v8/` (2026-12-22, in the game). Same rig and rules as v7, plus:
> - `air8.py`: flips, spins and arms in the air (the body may turn over completely, limbs are keyed as seen from the body).
> - `sukuna8.py` (M1s, 4th = backflipping slash), `dismantle8.py`, `cleave8.py`, `held8.py` (the one in his hand), `getup8.py`.
> - `look8.py <clip> sheet.jpg` = pictures and numbers, `pair8.py` = Sukuna and his victim together, `build8.py` = all `.blend` files, `export8.py` = the three Lua modules (`CombatClips`, `SukunaClips`, `GetUpClip`).
> - How it plays in the game: [[Sukuna Cuts]].
> - **New 2026-12-22, late:** `fuga8.py` (Flame Arrow, `build8.py Flame` builds only that one) and three checks that go before every sheet:
>   - `legs8.py`: how deep the legs sit inside the torso. Aim for under 0.15.
>   - `balance8.py`: is his weight between his feet. Aim for more than 0.12 studs of room.
>   - `dance8.py`: how often he bobs, rocks, nods, steps (Rule 21).
> - `Take.hips` in `air8.py` now moves the hips to where both legs fit at full length. Get him low by putting the feet wide apart, not with crouch. `TURN = 8` lets the legs turn with the chest.
> - **`legfit.py` (2026-12-23) does the same for a finished clip:** `with legfit.on(): t = module.make()`, then `legfit.feet_turn(t)`. It finds one smooth little shift of the hips for the whole clip, so nothing jerks. Turns of body, head and arms, hits and flips stay as they are. A landing and the crouch before a jump may still push the legs in a little, that is where the weight comes from. `legs8fix.py` did it for six clips, results in `v8/legs fixed/`, **not in the game yet**.

> [!important] Newer still: `Assets/Animation/v9/` (2026-12-23, the 34 clips of [[Four New Classes]]). Same rig and rules as v8, complete in itself:
> - `ryu9.py`, `kashimo9.py`, `choso9.py`, `mecha9.py`: one function per clip. Copy one of them for a new character.
> - `python3 run9.py <file> [clip]` builds in Blender, saves `clips/<Clip>.blend`, runs all checks and makes the picture sheet. `python3 export9.py <file> <ModuleName> "<Person>" <folder>` writes the Lua module.
> - Helpers in `ryu9.py`: `N` (the normal stance every clip starts and ends in), `shiver` (small shaking while he holds something back), `mix`.
> - M1 combos: each clip starts in the pose the one before has after 0.45 s, or the chain jerks. `chain9.py` measures that for every combo (a jump of 0.8 studs hid in the fade between two hits of Choso).
> - `slap9.py`: is it a punch or a slap (Rule 17)? A straight punch waits cocked behind the shoulder, already pointing at the enemy, and `("line", .30), "drive"` sends it out along the arm.
> - `stances9.py`: loops for standing in a fight, not in the game yet.
> - `Assets/Animation/v8/stiff8.py`: does everything start and stop at the same moment? That is what "stiff" means.

## The three problems that were found and fixed (2026-12-22)
| Problem | Proof | Fix |
|---|---|---|
| **1. Whole-body snapshots.** About 30 poses, every part keyed on the same frame, then smoothed by a formula | chest turned 113 to 189 degrees per hit, contact visible for 0 to 1 frame | every control has its own keys on its own frames |
| **2. Blender was only a dump.** One linear key per frame | 89,040 keys, all linear, nothing to edit by hand | real Bezier curves, the `.blend` is the original and gets read back |
| **3. Nobody was looking.** The old checks only knew floor and foot sliding | the old combos fail 14 of 30 checks each | 33 checks, picture sheets, real Blender renders |

![[m1v7_sukuna_blender.jpg]]
![[m1v7_yuki_blender.jpg]]
*Before and after as a video: `Assets/Animation/v7/M1_before_after.mp4`*

## Where everything is: `Assets/Animation/v7/`
| File | What it does |
|---|---|
| `clips/SukunaM1.blend`, `clips/YukiM1.blend` | **the originals.** Open, move the controls, save |
| `clips/_NEW_CLIP_start_here.blend` | empty clip with the rig ready |
| `r6lib.py` | builds the rig, writes the curves, reads the rig back |
| `rig_skin.py` | look of the rig: `default` (plain Roblox R6, regular smile, always use this) or `letters` (FRONT / R / L) |
| `sukuna7.py`, `yuki7.py` | key lists the clips were first made from |
| `look7.py` | checks plus picture sheet of a clip |
| `inspect7.py`, `rig_view.py` | the checks and the fast pictures |
| `tune7.py` | finds the smoothest key between load and hit, without changing the punch |
| `render7.py` | real Blender renders of chosen frames |
| `versus.py` | old against new as a video |
| `export7.py` | reads the `.blend` files, writes `CombatClips_v7.lua` |
| `CombatClips_v7.lua` | ready for Roblox, all other clips unchanged |

Needs `pip install bpy opencv-python-headless numpy` outside of Blender. The `.blend` files open in normal Blender 5.3.

## The rig
- Looks like the default Roblox R6 with the regular smile (user, 2026-12-22, said twice). The original six joints (`J_root`, `J_neck`, `J_rarm`, `J_larm`, `J_rleg`, `J_lleg`) are unchanged and hang on the controls.
- Controls: `C_hips`, `C_handR`, `C_handL`, `C_footR`, `C_footL`, `C_head`.
- Z rotation of a hand control twists that arm round its own length.
- Hands and feet are points in the room. The arm or leg aims at its point and slides in the joint. A planted foot stays planted by itself.
- Blender axes: x right, y towards the enemy, z up, floor = 0, 60 fps.

## Making a clip
1. Plan: what is the action, who starts, what stays quiet, which picture is the strongest.
2. Key in this order: `foot`, `chest`, `hips`, `foot` again (legs in the air), `hand`, `head`.
3. `python look7.py <clip> sheet.jpg`. Read the checks, then LOOK at the sheet.
4. Name the three worst things, fix them, look again.
   - A straight punch = `load` key with the arm slid back (elbow behind the ribs, fist pointing at the target), `("line", .3)` with `drive`, then `hit`. Put its number into `PUNCH` so the slap check looks at it.
5. `python build7.py <clip>` makes the `.blend`. From now on edit only the `.blend`.
6. `python export7.py` writes the Lua file. It compares file and Blender: stay under 1 degree.
7. **Only when the user says go:** put it into `Shared.CombatClips`, set the hit times in the same step, test in Play.

## Still open
- [x] v7 combos into the game (version 364)
- [x] Sukuna's Dismantle, Lunge and Cleave are new (v8)
- [ ] Reggie, Kamo and the stances are still v5 / v6 clips
- [ ] Clips for landing, stopping and starting (see [[REFERENCE_BREAKDOWNS]] 1)

## Older pipelines (history)
- **v5 and v6:** `fight_core.py`, `combat_clips.py`, `export_clips.py`, see [[Combat Animation v5]]. Reggie, Kamo and the stances still use them.
- **v1 to v4:** `r6_anim.py`, `combos*.py`, `r6_ik.py`, baked to `Shared.BlenderClips`. The angle conversion is the same: Roblox (x, y, z) is Blender (x, -z, y), `CFrame.Angles` is Euler `ZYX`.
- Reference: [[REF - JJS R6 M1 Animation Tutorial]].
