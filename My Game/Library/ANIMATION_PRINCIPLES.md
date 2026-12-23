---
tags: [library, animation, rules]
updated: 2026-12-22
---
# ANIMATION PRINCIPLES
Back to [[00 Start Here]] · checks: [[ANIMATION_QUALITY_CHECKLIST]] · where it comes from: [[REFERENCE_BREAKDOWNS]] · how to build it: [[Blender Animation Pipeline]]

> [!important] The central note for all animation work. Read it before animating. New lessons go HERE, not in a new note.
> Older sources that still count: [[TRAIN - Animation Lessons (read before animating)]] (the user's lessons, rubber-band punches) and [[TRAIN - R6 Animation Master Standard]].

## 1. The principles
| # | Principle | Why it works | Do it like this (60 fps) |
|---|---|---|---|
| 1 | **Parts take turns** | One frame where everything moves reads as a machine | feet settle, chest turns, arm 1 to 4 frames later, head last. Never key the whole body on one frame |
| 2 | **Lean first, step second** | The eye needs to see where the weight goes | the body tips 5 to 7 frames before the leg is out |
| 3 | **Load far, but short** | The load shows the direction; a long one looks like dancing | 4 to 7 frames, rests a moment, leaves slowly |
| 4 | **Arrive at full speed** | A fist that slows down before contact looks weak | no easing into the hit: top speed on the last frame |
| 5 | **Let the contact be seen** | One frame is 17 ms, nobody sees it | the pose holds or drifts for 6 to 12 frames |
| 6 | **Quiet body** | Big turns read as spinning | chest turns 40 to 70 degrees per hit. More only when the move IS a spin |
| 7 | **The end of a hit is the next load** | No reset, no dead moment (Rule 13) | the arm that swung back is already loaded |
| 8 | **Every hit has its own path** | Four same arcs feel like one move | up from the hip, straight from the ribs, rising or hook, kick |
| 9 | **Arms are late to stop** | Loose weight | about 6 to 8 frames after the body has stopped |
| 10 | **The head stays on the enemy** | Anchor for the eye | 0 to 5 degrees of play, except in spins |
| 11 | **A punch flies along the arm** | The front end of the arm hits. If the arm swings round and its side comes first, it is a slap (the user has said it more than once) | elbow behind the ribs, fist pointing at the target, then a straight line. Under 30 degrees between fist path and arm |
| 12 | **Hold, snap, hold** | People remember poses, not the way between them | strong pose, 2 to 4 frames of travel, strong pose. In a cutscene hold 0.4 to 0.7 s, in a fight 6 to 12 frames (Fire Guy 15.5, 18.0, 19.6 s) |
| 13 | **A held pose drifts** | A frozen body looks like lag | a second key 2 to 4 degrees further at the end of every hold |
| 14 | **Force climbs from the floor** | A swing without a foot has no weight | foot down, chest turns, shoulder, arm, weapon. Never start a heavy hit in the hand (Excalibur 12.8 to 16.0 s). Starting to run is the other way round, see 2 |
| 15 | **Big things bounce late** | The delay is the weight | hands or feet land, the body goes up once about 9 frames later, then 30 frames of settling (Beam 4.86 and 5.02 s) |
| 16 | **Press before the blast** | Waiting makes the hit bigger | last hit of an ultimate: contact held for up to 0.7 s, then the explosion (Fire Guy 30.5 s) |
| 17 | **Tip into the run, keep the head level** | Speed shows in the body, the face stays readable | sideways: 14 degrees after 8 frames, 20 to 25 after 30, back in 27. Head only 5 to 10 |

## 2. Timing table (60 fps)
| Move | Load | Drive to contact | Contact visible | Back to ready | From |
|---|---|---|---|---|---|
| Fast M1 (Sukuna) | 7 to 9 | 6 to 7 | 7 to 13 | next hit after 14 to 16 | own clips v7 |
| Heavy M1 (Yuki) | 6 to 7 | 5 to 7 | 6 to 10 | next hit after 15 to 16 | own clips v7 |
| Finisher kick | 9 to 14 | 4 to 9 | 9 to 13 | about 38 | own clips v7 |
| Start running | lean 6, first leg 4 later | - | - | full stride after about 24 | Movement System 17.3 s |
| Stop running | brake step | - | - | 24 to settle | Movement System 16.5 s |
| Landing | - | 6 down | - | 18 up, arms 6 later | Movement System 52.8 s |
| Sprint | one step every 14, whole cycle 28 | | | | Movement System 11 to 12 s |
| Walk | whole cycle 58 | | | | Movement System 26 to 28 s |
| Crouch walk | whole cycle 66 to 72 | | | | Movement System 101 to 107 s |
| Drop into a stance | - | 16 | held 24, drifting | - | Fire Guy 0.07 to 0.85 s |
| Kick into the camera | leg up 8 | held 24, then 4 to contact | - | - | Fire Guy 15.5 to 16.1 s |
| Combo in the air | - | - | - | hits after 21 and 30, then one every 5 | Fire Guy 21.1 to 23.0 s |

These are starting points. Damage times in the game stay where they are.

## 3. R6 only
- **No elbows, no knees.** A leg "bends" by sliding up into the hip, an arm by sliding into the shoulder. The Movement System video does exactly the same.
- **Cocking a fist:** slide the arm back into the shoulder (0.6 to 0.7 studs) with the fist forward. The end that sticks out behind reads as the elbow. Keep the fist a bit higher than the elbow.
- **The other hand loads itself:** while one fist lands, the other one is pulled back to the ribs. The next punch is ready without an extra wind-up.
- **Land on one leg:** one leg slides in, the other stays long. Both together looks like a lift.
- **Planted feet:** the foot stays on its spot and only pivots. The body moves over it.
- **Low comes from a wide stance.** Pushing the hips down makes the legs come out of the back. Limit: 0.35 studs.
- **Sukuna** wears stiff trousers: keep his legs under him.
- **Straight up is a bad angle for an arm** (it spins round itself). Go round the side.
- **Point the hitting limb at the camera** in arrivals and finishers. A straight block looks boring from the side and huge from the front.

## 4. Curves
`Take` in `r6lib.py` has six kinds of key. Pick one on purpose:
| Key | What the curve does | Use |
|---|---|---|
| `load` | comes to rest, leaves slowly, speeds up | last frame of a wind-up |
| `drive` | the speed climbs steadily from the load, through this key, to the contact | the ONE key between load and hit |
| `hit` | arrives at full speed, then drifts | contact |
| `hold` | rests on both sides | follow-through, planted foot |
| `go` | passes through fast | a point on the way |
| `auto` | eased, never swings past by itself | everything else |

- `("line", .3)` puts the key between load and hit exactly on the straight line. Use it for every straight punch.
- Overshoot is keyed on purpose, never left to a formula.
- `lead=(lean, turn, tilt)` shifts one axis by a frame or two: turn early, tilt late.
- **The key between load and hit sits early on the path** (about a third of the way, two or three frames before contact). In the middle it makes the arm stutter: fast, slow, fast.
- **A block that spins round its own length** looks broken although the hand is right. The arm has a twist control for it.
- Few keys. Sukuna's whole combo is 379 keys, before it was about 6,400.

## 5. Mistakes we made, and the fix
| Mistake | How it looked | Fix |
|---|---|---|
| 30 whole-body snapshots smoothed by a formula (v5, v6) | robotic, dance-like | every part has its own keys |
| Chest turned 113 to 189 degrees per hit | spinning | 40 to 73 now |
| 2nd M1: arm swung 108 to 138 degrees round to the front | a slap | cocked at the ribs, straight line, arm turns about 40 |
| Contact visible for 0 or 1 frame | punches without impact | 6 to 13 frames |
| Arm speed went 38, 21, 30, 39 degrees per frame into the hit | a tiny stutter | 15, 18, 35, 45, 45 with a `drive` key |
| Blender got one linear key per frame | nothing to edit | real curves, the .blend is the original |
| Only floor and sliding were checked | nobody noticed the above | 33 checks plus picture sheets |
| Hips pushed too low in Yuki's spin | legs through the body | height follows the legs |

## 6. Where sources disagree, and what we do
- **"Load to the limit" (Rule 17) or "no big wind-up" (master prompt):** load FAR but SHORT.
- **"Legs turn with the torso" (Rule 15) or "feet stay planted" (master prompt):** the foot pivots on its spot, about half as far as the chest.
- **Long holds in tutorials (0.5 s) or our combo speed:** 0.1 to 0.2 s, hit-stop does the rest.
