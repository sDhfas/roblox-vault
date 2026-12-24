---
tags: [system, balance, combat]
created: 2026-12-24
---
# Boss Balance: 20,000 health and the size of the team
Part of [[Master Overhaul - Progress]] (phase 1). Numbers live in `Shared.EventConfig.Boss` (Health, Team, Damage), the health itself in `Config.Boss.MaxHealth`.

## The rule
**Every boss has exactly 20,000 health.** It never changes any more: not with the number of players, not when somebody leaves.

What a survivor's hit does to the boss = the hit's own number x **(20 / n) ^ 1.15**

`n` = survivors who are fighting + half of everyone who is down, stands around (30 s without dealing or taking damage) or has left after taking part. Never less than 1.

- At a full team of 20 every hit does exactly its own number. A smaller team hits harder.
- Why 1.15 and not 1: with 1 the whole team would always do the same damage per second. The extra 0.15 lets small teams finish a little faster, because they have fewer lives to lose.
- Why half: a fallen friend makes the others a little stronger, but the team as a whole weaker, so a kill still pays for the boss. **Hiding, dying or leaving on purpose never pays**: the team's damage per second always drops (true for every exponent under 2, `EventConfig.Validate` checks it).
- Whoever hits counts from that very hit on, so nobody can wait idle and then hit with a small team's strength.

| n | multiplier | light punch (7) | finisher (14) | big move (45) | boss's own hits | average fight (simulated) | fight that is won | survivors win | good players: fight won after |
|---|---|---|---|---|---|---|---|---|---|
| 1 | x31.35 | 219 | 439 | 1,411 | x0.50 | 42 s | 120 s | 5 % | 98 s (22 %) |
| 2 | x14.13 | 99 | 198 | 636 | x0.70 | 75 s | 120 s | 14 % | 95 s (50 %) |
| 3 | x8.86 | 62 | 124 | 399 | x0.90 | 102 s | 126 s | 28 % | 94 s (70 %) |
| 5 | x4.92 | 34 | 69 | 222 | x1.20 | 131 s | 137 s | 44 % | 100 s (89 %) |
| 8 | x2.87 | 20 | 40 | 129 | x1.32 | 149 s | 147 s | 69 % | 104 s |
| 10 | x2.22 | 16 | 31 | 100 | x1.40 | 154 s | 151 s | 83 % | 107 s |
| 15 | x1.39 | 10 | 19 | 63 | x1.60 | 173 s | 172 s | 95 % | 121 s |
| 20 | x1.00 | 7 | 14 | 45 | x1.60 | 190 s | 189 s | 98 % | 135 s |

Before (same simulation): 5 players 120 s, 10 players 95 s, 20 players 78 s: the more people, the faster he melted. Now a big team takes longer than a small one.

## Boss side
- His hits: `1 + 0.04 per survivor`, at most 1.6, as before. New: with fewer than five survivors they are gentler (0.5 / 0.7 / 0.9 / 1.05), otherwise one player alone had no chance at all.
- *(Since 2026-12-24, 09:48: players do not stun anybody any more, they slow. See [[Only Bosses Stun]]. The next point is the state before.)*
- **Stuns:** every punch combo ends in a 1.6 s stun, and ten people punching could have held him still for good. He can now be stunned for 1.7 s, then nothing stuns him for 5 s (`StatusService.ChainTime`). Survivors keep the old limit (3 s, then 2.5 s free).
- *(Since 2026-12-24, 16:17 there is no phase 2. The table above was simulated with it: in the second half the boss had 0.7 x cooldowns and 1.15 x damage. Without it the survivors win more often than the table says. Not simulated again.)*
- Phase 2 at 50 %, his moves, speeds and cooldowns are untouched, so he still feels like himself.

## Where it happens
- `DamageService.Deal`: own number -> auras (AuraService) -> **team multiplier, once, last** -> health. One function only may set it (`SetTeamScale`), so it can't be applied twice. It counts for every way of doing damage (M1, moves, burning, lightning, bullets), because all of them go through `Deal`.
- `EncounterService.teamSize()` counts; attributes `EncounterTeam` and `EncounterScale` on ReplicatedStorage show it live.
- Bars that fill with damage (aura meter, the healing of auras, Kashimo's awakening) use the hit's own number (listeners get it as the 6th argument `raw`), so they fill at the same speed in every team.
- `HitNumberService` + `Controllers/HitNumbers`: your own damage as a number beside the target. It is what the health bar really lost (white, gold for heavy hits, red for the boss). Hits within 0.7 s are added up.
- Reward threshold "took part" is now 200 damage (1 %) instead of 50.
- Found on the way: a killing blow was counted with everything it did past zero (`Health` can go below 0). Fixed in DamageService.

## Tested
- 5 simulated players (real server, real clients): health 20,000 on server and screens; a hit of 10 did 63.7 with four survivors; the same number on the attacker's screen; 20 hits in one frame; one down -> 3.5; one kicked -> 3; one idle 33 s -> 2.5; back with his first hit -> 3; no healing; stun limit; aura bar +5 % per 10 as before.
- **Simulated, not played:** 1, 10 and 20 players (table above: 600 fights each, every class's real damage and cooldowns, people who differ in skill). The boss is a real person in this game, so real fights will spread more. Every round prints a line `[Encounter] ... ended: ... after N s ... before the team multiplier`: with those numbers the table can be checked against reality.

## Turning it
Fights too long or too short for everybody: change `Team.Exponent` last and `Team.Full` first (higher = everybody hits harder). Only small teams too weak: raise `Exponent`. Boss too strong against few: `Damage.Small`.
