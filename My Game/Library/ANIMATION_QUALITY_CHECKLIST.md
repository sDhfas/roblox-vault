---
tags: [library, animation, checklist]
updated: 2026-12-22
---
# ANIMATION QUALITY CHECKLIST
Back to [[00 Start Here]] · why: [[ANIMATION_PRINCIPLES]] · tools: [[Blender Animation Pipeline]]

Not finished until every line is yes, or the reason is written down.

## A. The computer checks (`python look7.py <clip>`)
| Check | Limit |
|---|---|
| Chest turn within one hit | 75 degrees (spins excepted) |
| Body moves before the limb | 1 to 6 frames |
| Parts at top speed on the same frame | 3 at most |
| Speed on the contact frame | at least half of the top speed |
| Contact pose visible | 5 frames or more |
| **Straight punch, not a slap:** fist path against the arm / against the straight line | 30 degrees / 0.15 studs (a slap has 60 and more) |
| Fastest joint | 48 degrees per frame |
| Hardest jerk | 1.6 studs per frame squared |
| Body moves | 0.30 studs per frame, 1.2 from its spot |
| Last pose against first pose | 6 degrees |
| Under the floor / foot sliding | 0.06 studs / 0.03 per frame |
| Leg out of the body / hand inside the body | 0.35 / 0.25 studs |
| Bobbing and swaying | 9 turns per second |
| Curves | all Bezier |

The punch checks are for punches and kicks. They do not fit Kamo's bow.

## B. Look at the pictures
- [ ] Black silhouette: is the hit clear without any detail?
- [ ] Player camera (from behind): can you see which hand hits?
- [ ] The path of the fist is one clean curve, dots get wider towards the hit
- [ ] Load, drive, contact, follow-through and recovery are five different pictures
- [ ] Other hand does something useful, both arms never mirror each other
- [ ] Every held pose drifts a little, nothing freezes
- [ ] The force starts at the foot: foot, chest, shoulder, arm
- [ ] The travel between two strong poses is 2 to 4 frames
- [ ] Could you tell which character it is without the skin?
- [ ] Name the three worst things. Fix them. Look again.

## C. In the game (only after the user says so)
- [ ] Full speed and slowed down
- [ ] First hit only, then stop: goes back to the stance cleanly
- [ ] While walking, stunned in the middle, class change
- [ ] With hit-stop, sound and effect on the same frame
- [ ] Phone

## D. Score card
Every score needs a reason. Not looked at = "not checked", never a guess.

**Combos v7, 2026-12-22. Judged from single frames in Blender, not at full speed and not in Roblox.**
| | Target | Sukuna | Yuki | Why |
|---|---|---|---|---|
| Pose readability | 9 | 8 | 8 | limb clear of the body in every contact silhouette; from behind, straight punches are half hidden |
| Timing and spacing | 9 | 9 | 8 | contact at 99 to 100 % (Sukuna) and 80 to 100 % (Yuki) of top speed, visible 6 to 13 frames |
| Weight and balance | 9 | 7 | 8 | he stays upright on purpose; she sinks and steps into it |
| Impact | 9 | 7 | 8 | poses only, hit-stop and effects not seen together |
| Motion continuity | 9 | 9 | 8 | one steady climb into every hit, no jump above 46 degrees; her get-up after the kick is still the busiest part |
| R6 compatibility | 10 | not checked | not checked | file matches Blender within 0.7 degrees, never played in Roblox |
| Personality | 9 | 8 | 8 | he barely loads, she throws her weight |
| Transitions | 9 | not checked | not checked | starts 5 and 10 degrees from the game's stance; blending only happens in the game |

Checks passed: Sukuna 33 of 33 (old combo 16 of 30), Yuki 31 of 33 (old 16 of 30). Yuki's two misses are at most 0.02 studs over the limit.
