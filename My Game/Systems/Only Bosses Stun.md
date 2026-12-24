---
tags: [system, combat, rule]
created: 2026-12-24
---
# Only bosses stun
Back to [[00 Start Here]] · see also [[Boss Balance]]

> [!important] The user's rule (2026-12-24, 09:48)
> "nobody should stun except bosses there should be slowing moves like garuda construction but make him slower not stopped"

A normal player never stops anybody. What he hits gets **slower**, can still walk, hit and use his moves, and nothing he has begun breaks off.

## Where it lives
One place: `ServerScriptService.Services.StatusService`.

| Function | What it does | Who uses it |
|---|---|---|
| `StatusService.Slow(humanoid, name, time)` | speed x 0.6 | every hit of a normal player that used to stun, the 4th punch (`Config.Combat.SlowTime`, 1.2 s), the whip |
| `StatusService.Drag(humanoid, name, time)` | speed x 0.3 and no jumping | moves that are made for holding somebody |
| `CasterKit.stun(...)` | calls `Slow` | all classes. The numbers `Stun = ...` in their data files are now how long the slow lasts |
| `CasterKit.bossStun(...)` | a real stun | only Kagari. Sukuna has his own |

`StunnedUntil` on a character = a real stun. Only bosses and films may set it.

## The two holding moves
- **Garuda: Constriction** (Yuki, 4): 2 s (was 1.5 s without moving at all), the same 20 damage in 4 parts.
- **Crimson Snare** (Kamo, 3): 2 s, on a boss 1.4 s (was 1.4 / 0.8 without moving).

These were slows already and stay as they are: Star Rage: Gravity (Yuki 2), Electrolysis (Kashimo 4), Supernova (Choso 3), Granite Blast (Ryu 4).

## No endless slowing
A boss alone against many: at most 2.5 s of small slows in a row, then 2.5 s without. Drag: at most 2 s, then 5 s without. Everybody else 3 s, then 2 / 3 s.

## What a boss's stun does
It breaks what somebody is winding up, with a short cooldown (`InterruptCd`). Since tonight this is true for **Yuki and Mai** too, before that a stun did not stop them. What Mai calls while she is stunned comes the moment she can move again.
A boss is pushed by knockback, but it no longer breaks off his moves.

## Tested
Every move and the four punches of 8 classes on dummies: `StunnedUntil` was set 0 times, speed 16 -> 9.6 (Slow) or 4.8 (Drag) and back to 16 every time.
