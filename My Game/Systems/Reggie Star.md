---
tags: [system, class]
status: waiting for review
updated: 2026-12-21
---
# Reggie Star
Back to [[Systems Index]] · replaced Aoi Todo (user, 2026-12-21, "Project 2"). Rare class, theme 238,176,74.

Contractual Recreation: he burns receipts and the goods appear. All numbers are in `ReplicatedStorage.Shared.ReggieData` (knives in `Config.Combat.Ranged.ReggieStar`).

## Moves
| Key | Move | Cooldown | What happens |
|---|---|---|---|
| M1 | Knives | gaps .42/.42/.44 | One of 5 random knives thrown per hit, 5/5/6/12, range 90, first target only |
| 1 | Rental Agreement | 12 s | Receipt burns .75 s, a truck charges 80 studs down the aim line. 18, stun .5 s |
| 2 | Collateral (hold) | 15 s | Aim up to 3.5 s, radius 13. 5 random objects (3 cars, anvil, barbell), 8 each, max 3 hits per target |
| 3 | Pinch Hitter | 16 s | Rooted, camera pitch locked, left / right mouse turns him (85 deg/s). Ball at 1.35 s, 26 |
| 4 | Final Invoice (hold) | 22 s | Aim up to 4 s, radius 17. Wind-up .9 s, house lands 1.1 s later. 45 in the middle, 26 at the edge |

- **Interrupted** (stun, grab, knockback while aiming or winding up): move stops, 3 s cooldown.
- **Death, reset, class change, leaving:** everything he sent is removed too.
- `BusyUntil` on the character blocks M1s while he casts.

- **Stun chains** are capped (`StatusService.ChainTime`: 3 s held, then 2.5 s free).
- **Cooldowns** survive a reset and a class change.
- **Sounds:** [[SFX Library]].

## Where it is
- Server: `Services.ReggieService` (moves), `CombatService` (knives), `Shared.Projectile` (flight, used by server and clients).
- Client: `Controllers.ReggieAim` (hold to aim, batting camera), `Controllers.ReggieController`, `Shared.ReggieFX`, `Shared.TargetCircle` (reusable: `new` and `Warn`).
- Models: `ReplicatedStorage.ReggieAssets` (17, Blender). Source `Assets/ReggieStar/reggie_models.py`, asset 123673655010230.
- **M1 animations and stance: `Shared.CombatClips` since v319** ([[Combat Animation v5]]).
- Move animations: `Shared.BlenderReggie`. Source `Assets/Animation/reggie_anims.py`, asset 108549668752581 (arms untwisted, v308).

## Notes
- New hold-to-aim move: `Hold = true` in ClassData, `MaxHold` / `Range` / `Radius` in the data, a runner in `ReggieService.HELD`.
- Left in the game but unused: Todo's clips (AnimClips, BlenderClips) and his MoveVFX moves. Delete only after asking the user.
- There was no Phase 0 report for this project in the vault; the live code was reviewed instead.
