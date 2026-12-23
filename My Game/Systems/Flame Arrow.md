---
tags: [system, sukuna, vfx]
status: done
updated: 2026-12-22
---
# Flame Arrow (Fuga)
Back to [[Systems Index]] · sounds: [[SFX Library]] · animation: [[Blender Animation Pipeline]]

Sukuna's move 3. Written down from the live game (scripts + test casts, place version 346), because the source files were not in this vault yet. They are now, see [[#Source files]].

![[flame_arrow_release.jpg]]
![[flame_arrow_draw.jpg]]
![[flame_arrow_pillar.jpg]]

> [!tip] This move is the quality bar for every effect: [[VFX Standard (Fuga style)]]

## New wind-up (2026-12-23, 00:20), in the place since version 377
> [!note] Third version of the body, after "He still looks very stiff in that animation" and "i like how the forming looks". Everything below this section describes version 364. Damage, range and cooldown are the same.

- **Time:** 7.2 s until he lets go (6.1 s the evening before, 2.1 s in the beginning). One number: `KaiData.Flame.Windup`. Animation, fire and sounds stretch with it.
- **Off again:** `KaiData.Flame.New = false`, or place version 364.
- **Look:** `KaiData.Flame.Look = "clear"` (see-through fire, the outline of an arrow inside flames, the one the user liked). `"solid"` is the lava look. `Clear = 0.46` is how thin the fire is.
- **What makes him less stiff:** the order of the body. Feet, then hips, then chest, then arms, then hands; the spine bends one way while he gathers and the other way when he crushes the ball; he breathes with it. No joint starts together with another one. Checked with `stiff8.py`.
- The beats are the same as before: fist, ribbon, second arm, palm on the fire, giant ball, crushed to a point, rope, arrow, aim, release.
- **Tested by numbers** (2026-12-23, 06:05, the PC's screen was off): 38 damage from 40 and from 6 studs away, also at 1.4x size. Stunned after 0.5, 2, 4, 5.5 and 6.9 s, role taken away, killed: no damage, he can walk again at once, no errors.
- **Not seen yet:** how a broken-off cast looks, 1.4x size close up.

- **How it hooks in** (no file of Ac3sz is edited): `Shared.FugaForge` replaces `FugaFX.Draw` when the game starts, `KaiData.FlameTimes` writes the new times into `SukunaData.Flame` on the server and on every screen. The caption uses `Shared.SukunaChant`.
- **Files:** `Assets/Animation/v8/fuga10.py` (first tries: `fuga8.py`) + `clips/Flame.blend`, `Assets/Animation/v8/game scripts/FugaForge.lua`, `Assets/VFX/Fuga Orb/`.
- **References:** [[REFERENCE_BREAKDOWNS]] 10 to 12.

## What it does
| | |
|---|---|
| Cooldown | 15 s |
| Wind-up | 2.10 s, can't walk or jump. A stun cancels it |
| Aim | mouse left / right only, always flies level. Locks 0.12 s before the release |
| Arrow | 106 studs/s, 138 studs range, stops at walls and at the first thing it hits |
| Fuse | 0.32 s between landing and blast |
| Blast | 26 studs radius: 38 damage within 4 studs, falling evenly to 13 at the edge |
| Also | 0.45 s stun, knock-back away from the centre. Walls block the blast |

Damage is before the boss multiplier (`EventConfig.BossDamageMultiplier`). Phase 2 does not change this move.

## What you see
| Time | Beat |
|---|---|
| 0.00 | fire creeps over his left fist |
| 0.33 | it bursts alight, he sweeps it across his waist, a ribbon of fire loops round him |
| 0.85 | both hands pull it into a braided rope of fire |
| 1.20 | the right hand hooks it off his fingertips |
| 1.27 | it swells and collapses into the arrow: archer stance, fires catch round his feet |
| 1.33 | voice "Fuga" + subtitle with the kanji 開 |
| 2.10 | release: one white frame, wind rings, the arrow leaves small fires on the ground it passes |
| impact | fire rushes back into one point and the colours drain (0.32 s) |
| blast | star, black/white flash frames, broken ground, then one straight pillar of fire (21 studs radius) for 1.6 s; it pinches to a red line, smoke rolls out |

The fire is **solid cel-shaded meshes played like a flipbook**, not particles (only the smoke is particles).

## Where it is in the game
- **Numbers, timing, sounds:** `ReplicatedStorage.Shared.SukunaData`, `D.Flame`
- **Damage and flight (server):** `ServerScriptService.Services.SukunaService`, `runFlame`
- **Aim while drawing:** `Controllers.MoveController`
- **Look:** `Shared.FugaFX`, helped by `Shared.FireMesh` (plays the drawings) and `Shared.CastKit` (camera, glow, flash frames)
- **Sound + subtitle:** `Shared.SukunaFX`, section FLAME ARROW
- **Animation:** `Shared.BlenderBossCasts`, `Flame` rows, 60 fps
- **Fire drawings:** `ReplicatedStorage.MoveFX.Fire` (108 drawings in 21 sets, shared with World Cutting Slash)

## Source files
Missing here until 2026-12-22, 22:23, because the sync from Ac3sz's PC was stuck. Now in the vault:
- **Animation:** `Assets/Animation/flame_core.py` (poses and timing, v3), `flame_export.py`, and the finished export `SukunaFlameArrow.lua`. `SukunaWalk_R6.py` builds them into `SukunaWalk_R6.blend`, action `SukunaFlameArrow_R6`. The `.blend` still holds an older version: run the script in Blender once.
- **Fire drawings:** `Assets/VFX/Flame/fire_meshes/`. Start with the `README.md` there. `choreo.py` is in the same folder.
- **References:** [[REF - Fuga and WCS overhaul (2 videos)]]

Numbers, timing, sounds and colours can be changed in the game without any of these. Redrawing the fire needs them.

## Checked 2026-12-22
Cast three times in the lobby with the dev kit: draw, voice subtitle, release and pillar all play, console clean. The shots did not go at the dummy, so damage was read from the code, not measured again.
