---
tags: [system, class]
status: waiting for review
updated: 2026-12-24
---
# Noritoshi Kamo
Back to [[Systems Index]] · blood archer, reworked in v308 (user's "Project 2", phases 5-6). See also [[Reggie Star]], [[SFX Library]].

All move numbers are in `ReplicatedStorage.Shared.KamoData`, bow M1 numbers in `Config.Combat.Ranged.NoritoshiKamo`, cooldowns in `ClassData` (must match KamoData).

## Moves
Numbers of 24 December, 23:55: longer cooldowns like everybody ([[Boss Balance]]), more damage because he did a little over half of what the others do.

| Key | Move | Cooldown | What happens |
|---|---|---|---|
| M1 | Bow | gaps .38/.38/.42 | Real arrows, range 110, 9/9/11/19 (6/6/7/13 until 24 Dec). 5 s reload after the 4th |
| 1 | Piercing Blood | 15 s | .85 s charge, turns with the aim. Beam arrow, range 150, goes through targets: 34, then x .8 each |
| 2 | Blood Edge | 18 s | .5 s wind-up, 5 hardened blades, 11 each, max 3 hits per target |
| 3 | Crimson Snare | 22 s | .42 s cast + .7 s warning seal, radius 7. 16 damage, 2 s very slow (boss 1.4 s), then immune 6 s. Walk out of the seal to dodge it |
| 4 | Flowing Red Scale | 27 s | .45 s, then 7 s at x1.3 speed with a blood aura |

- **Interrupted** (stun, grab, knockback in the wind-up): move stops, 4 s cooldown.
- **Death, reset, class change, leaving:** everything he made is removed. Cooldowns stay.

## Where it is
- Server: `Services.KamoService`, built on `Services.CasterKit` (reusable skeleton: cooldowns, interruption, cleanup). Use CasterKit for the next class.
- Client: `Controllers.KamoController` (aim while charging), `Shared.KamoFX`, `Shared.KamoBow` (string and nocked arrow).
- Models: `ReplicatedStorage.KamoAssets` (7, Blender). Source `Assets/KamoBow/kamo_models.py`, asset 132536291229079.
- **Animations: `Shared.CombatClips` since v319**, source `Assets/Animation/combat_clips.py` ([[Combat Animation v5]]). `Shared.BlenderKamo` (the version the user called dancing) is only the fallback.
- **Stance:** side-on, bow in hand, as long as he is in a fight (6 s after his last attack). Bow tilt per shot: `KamoData.Cant`.

## Notes
- Event times in the clips equal the wind-ups in KamoData. Change both together.
- Left in the game but unused: old Kamo moves in MoveVFX, `Weapons.KamoBow` / `KamoArrow`, his hand-keyed clips. Delete only after asking the user.
- Rarity is still Common.
