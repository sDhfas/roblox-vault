---
tags: [reference, animation, combat, r6, training]
source: user-written master instruction (pasted 2026-12-10)
added: 2026-12-10
---

# TRAIN - R6 Animation Master Standard

Back to [[References Index]] · read with [[00 Start Here]] (rules 11-15) and [[TRAIN - Animation Lessons (read before animating)]] · pipeline: [[Blender Animation Pipeline]]

## What it is
The user's master instruction for how Claude must animate: act as animator + combat choreographer + R6 technical specialist, and judge the **movement between poses** as much as the poses. One line: *animation is one continuous physical performance, not poses connected by tweens.*

## Structure
| # | Section | What it demands |
|---|---|---|
| 1 | R6 skeleton | 6 parts + root only; fake elbows/knees/spine with torso rotation, shoulder pose, root/hip motion |
| 2 | Fundamentals | Anticipation, squash/stretch (posture only), timing & spacing, follow-through, overlap, arcs, secondary motion |
| 3 | Biomechanics | Weight, balance, momentum, counter-rotation, ground contact; no floating/sliding feet |
| 4 | Combat | Distinct movement language per attack type; combo continuity; clear impact |
| 5 | Reference analysis | Break references into phases; never invent unseen details |
| 6 | Anti-robotic | No snapping, rigid-body feel, uniform speed, abrupt stops, random rotations |
| 7 | Interpolation | Easing per phase (linear/quad/cubic/sine/back); elastic/bounce rarely |
| 8 | Technical R6 | Correct Motor6Ds, C0/C1/Transform, KeyframeSequence, priorities; be honest if no playable asset is produced |
| 9 | QC | Movement / mechanics / combat / technical / presentation review; revise if failing |
| 10 | Workflow | understand → research → key poses → transitions → implement → review |
| 11 | Standard | Deliberate, cohesive, directed; fewer smart keys beat many weak ones |

## Key requirements, distilled
1. Every action chain starts at the **hips/weight**, then torso, shoulder, arm, with the head reacting last. Overlap them; never fire everything on one frame.
2. **Non-uniform timing:** slower anticipation, fast attack (peak speed near contact), decelerating follow-through, slower settling recovery.
3. **Light vs heavy must read differently** (short load + quick vs long load + hard follow-through/recovery).
4. **Combos are one phrase:** end pose of hit N is the start of hit N+1; no reset to neutral until the last hit.
5. **Easing is picked per phase** and judged by the resulting motion.
6. **R6-only joints:** Root/RootJoint, Neck, Left/Right Shoulder, Left/Right Hip.
7. **Be honest about assets:** a description or procedural script is not a published playable animation.

## How it maps to this game's rules
| Master standard | Already in [[00 Start Here]] |
|---|---|
| Fluid, anticipation, follow-through, easing | Rule 11 ALWAYS FLUID ANIMATIONS, R6 only |
| Study references | Rule 12 take influence from JJS |
| Combo continuity | Rule 13 M1s flow into one another |
| Technical delivery | Rule 14 animate with Blender, bake to `BlenderClips`, played by `RigAnimator` (no uploaded animations) |
| Body parts flow together | Rule 15 |

So the master standard is the **quality bar**; the Blender → `BlenderClips` → `RigAnimator` pipeline is the **delivery route**. Section 8's "KeyframeSequence / Animation Editor / published asset" workflow is **not** how this project ships animation.

## Contradictions / tensions to resolve
- **"Fewer keys" vs "as many as necessary":** key only what changes the motion's intent; add breakdown keys for arcs, overlap, weight shifts.
- **Squash/stretch vs "don't scale parts":** posture only (torso lean, crouch, root offset) unless the ability is explicitly stylized.
- **Quality vs speed:** quality wins; budget a review/refine pass per animation.
- **No reference supplied:** work from biomechanics knowledge and label it "from knowledge, not from reference".

## Per-attack design template
```
Name:            Intent/weight: light | medium | heavy | special
Phases + frames: anticipation / accel / contact / follow-through / recovery
Weight path:     where the center of mass goes and when
Overlap order:   hips -> torso -> shoulder -> arm -> head
Easing per phase:           Arc of hit limb:
Foot contact:               Combo link: end pose -> next start pose
R6 joints used:
```

## QC checklist
- [ ] Movement fluid; intentional acceleration/deceleration
- [ ] Balance and weight believable; torso contributes; feet grounded
- [ ] Anticipation fits weight class; clear contact pose; follow-through; sensible recovery
- [ ] R6 joints only; no accumulated transforms; no snapping; compatible with `RigAnimator` priorities
- [ ] Reads well looped in a real fight

## Starting timings (my proposal, not from the user's text; tune in play; 60 fps)
| Type | Anticipation | Attack | Recovery |
|---|---|---|---|
| Light jab | 2-3 f | 2-3 f | 6-8 f |
| Medium strike | 4-5 f | 3-4 f | 9-12 f |
| Heavy / launcher | 8-12 f | 3-5 f | 14-20 f |
| Supernatural ability | long charge | short release | long settle |

## Takeaways for the game
- Use this as the review rubric before showing the user any new move (Sukuna, sorcerer kits, ultimates).
- Run the QC checklist on the current Todo/Yuki M1s (the user is not happy with them yet; see [[REF - M1 v4 (Todo + Yuki rework)]]) and note which items fail.
- Next animation to try under this standard: Sukuna light combo (3 hits), keyed in Blender per Rule 14.
- Ask the user for a reference (video/GIF) per ability where possible; label work done without one.
