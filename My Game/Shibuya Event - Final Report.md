---
tags: [report, shibuya-event]
updated: 2026-12-13
place_version: 233
---
# Shibuya Sukuna Event: Final Report (Phase 9)
Back to [[00 Start Here]] · [[Changelog]] · [[Bugs]]

> [!warning] Not finished
> Everything that one player can test in Studio was tested end to end, and it passes. The parts that need
> **several real players** (sorcerer win, reward payouts, defeat / results screens, Sukuna replacement,
> sorcerer-leave rescaling) have **not** been run yet: they need Studio's Test > Clients and Servers (2-3 players).
> Two spec items are also not met yet: the arena is ~2.3x the lobby footprint (spec: ~4x), and the buildings are
> 4,475 separate parts. See "Remaining bugs / limitations".

## 1. Files created (Studio)
| Where | What | Phase |
|---|---|---|
| ServerScriptService.Services.MatchProgressService | completed-match points, crediting once per player per match | 1 |
| ServerScriptService.Services.EventService | server-side roll (Sukuna spin + Shibuya chance), cooldowns | 2 |
| ServerScriptService.Services.RoleService | roles, costume (Meguna V2 set, skin #FFDBAC), halo, arrival walk through the veil | 3 / 6 |
| ServerScriptService.Services.SpawnService | validated spawns + safe placement | 6 |
| ServerScriptService.Services.SukunaService | Sukuna's kit (other session; phase 2 + warnings added) | 7 |
| ServerScriptService.Services.BossPhaseService | two phases, phase 2 beat, aggression, regen off, cooldown cleanup | 7 / 9 |
| ServerScriptService.Services.DamageService | the one damage path (tracked) | 8 (other session) |
| ServerScriptService.Services.EncounterService | HP scaling, tallies, defeat, Sukuna disconnect, end sequence | 8 (other session) |
| ServerScriptService.Services.RewardService | configurable participation rewards | 8 (other session) |
| StarterPlayerScripts.Controllers.SukunaArrival / VeilInk / VeilActor | title card, walk-out through the veil, veil ink | 3+ |
| StarterPlayerScripts.Controllers.EventSpinUI / EventController / RoleRevealUI | spin + reveal UI | 2 / 3 |
| StarterPlayerScripts.Controllers.BossHUDController | boss health bar, intro beat, phase 2 beat, ground warnings | 7 |
| StarterPlayerScripts.Controllers.EncounterController | defeated card + spectate, results screen | 8 (other session) |
| StarterPlayerScripts.MatchTransition / DevForceStart | black transition into rounds; dev Force Start button | 6 / tools |
| ReplicatedStorage.Shared.EventConfig | every tunable (chance, roles, boss, encounter, rewards, spawns) | 1-9 |
| ReplicatedStorage.Shared.SukunaData / SukunaFX / SukunaM1 / BlenderSukuna / SukunaWalkCycle | boss numbers, VFX, M1s, Blender clips | 3-7 |
| ReplicatedStorage.SukunaAssets.Halo | BugMan halo (Blender) used as the wheel | 3 |
| ServerStorage.Maps.ShibuyaArena (CityVeil, VeilApproach, BossSpawn, TeamSpawns) | the arena + veil | 4 / 5 |

## 2. Existing files modified
Main (SERVICE_ORDER), Client (CONTROLLER_ORDER), Remotes (pre-created remotes), MatchService (round flow, spawns, Force Start, end), CombatService (DamageService, Sukuna M1s), StatusService (effects), AvatarService (no re-dress of Sukuna), ClassService (DevAction ForceStart), CombatController (quiet stun: no dizzy stars in the intro), MaiService / YukiService (DamageService).

## 3. Probability (EventService + EventConfig.Chance)
`chance = clamp(Base + MaxBonus * (1 - e^(-avg/Softness)) * min(1, n/FullPopulation), 0, Max)` with avg = total completed-match points / eligible players n.
Base 5%, MaxBonus 25%, Softness 8, FullPopulation 8, Max 35%. Blocked below 5 eligible players, during cooldown (20 min AND 2 normal rounds), or when an event is already running. One roll per intermission.
Measured (8 players): 0 pts 5.0% · 8 pts 7.9% · 40 pts 16.6% · 160 pts 28.0% · 800+ pts 30.0%.
Same 40 points, more players: n=5 14.9% · n=8 16.6% · n=12 13.5% · n=20 10.5%.
**Note:** Base + MaxBonus = 30%, so the 35% Max cap is never reached.

## 4. Boss role assignment
Every round, 10 s before it starts, the server draws Sukuna by weight = 1 + 0.5 x matches in this server without being Sukuna (cap 20); last round's Sukuna gets 0 if anyone else is present. One Sukuna by default (`Roles.SukunaCount`), extra only with >= 4 sorcerers each. Everyone else is a Sorcerer and keeps their own class. Server-authoritative; a Sukuna who leaves before the round is redrawn.

## 5. Arena and Veil
ShibuyaArena: 733 x 733 studs, one crossing where four streets meet, buildings, neon / signs, 97 lights (no light shadows), night lighting (ClockTime 21). Cloned into Workspace per round, destroyed after. Streaming on.
Veil (CityVeil, 400 solid parts, up to 361 studs): **tested sealed**: 216 sideways rays at 3 heights hit the wall (324-360 studs out), 305 upward + 144 diagonal rays: 0 escaped; 421 ground samples: 0 holes (2.7-stud solid ground). Removed with the arena after the round (server diff 0).
Spawns (Phase 6): Sukuna on the arena's BossSpawn just inside the veil (walks in through it); sorcerers spread around the crossing; every spot checked for ground / roof / clearance / spacing; safe placement with retries -> spare spot -> lobby.

## 6. Boss mechanics
- Health: `clamp(2500 + 450 * sorcerers^0.85, 3000, 20000)`, rescaled (HP % kept) when sorcerers leave. No passive regen.
- Health bar for everyone: name, title, HP / max, damage trail, 50% marker, PHASE I / II.
- Intro: 8:31 P.M. title card -> walk-out through the veil (Blender clip) -> red flash + bar slams in.
- Kit: Dismantle (line slash, ground warning), Cleave (targeted rush + throw), Flame Arrow (aimed blast), World Cutting Slash (ultimate, wind-up warning, ignores walls), own 4-hit M1 combo.
- Phase 2 at 50%: 1.6 s beat (invulnerable, camera on him, PHASE II), then cooldowns x0.7, damage x1.15, Dismantle = 3-way fan, World Cutting Slash = X.
- Damage x `Boss.Damage` multiplier (1.0 + 0.04 per sorcerer, max 1.6). All hits server-side through DamageService.

## 7. Rewards (EventConfig.Rewards, RewardService)
Only for players who meaningfully took part (sorcerer: >= 50 damage on Sukuna or 45 s active; Sukuna: >= 100 damage or 45 s active), paid once per match (saved).
Participation 50 cash / 40 XP · Sorcerer win 150 / 1 spin / 150 XP + title Sukuna Slayer · top damage +100 / 75 XP + Black Flash · damage share up to +150 cash / +150 XP · Sukuna win 250 / 1 spin / 250 XP + King of Curses + Malevolent Shrine Aura · flawless (never below 50%) +100 / 100 XP + Sukuna's Markings.
`PayInNormalRounds = false`: rewards only in Shibuya Incident rounds.

## 8. Testing performed (solo Studio, Force Start) and actual results
| Test | Result |
|---|---|
| Spin maths (increase with matches, split by players, cap, <5 players, cooldown) | pass (numbers above); cap 35% unreachable |
| Duplicate activation / rejoin crediting | guarded in code (one roll per intermission, RecentMatchIds saved); not exploited live |
| Role draw, solo | Sukuna assigned every forced round |
| Spawns | 80 valid street spots, 0 rejected; 12-player plan min gap 17.6 studs; Sukuna walks through the veil |
| Arrival, costume, halo, skin, no dizzy stars | pass |
| Boss bar + intro beat | pass |
| Phase 2 at 45% HP | pass (beat, invulnerable, x0.7 / x1.15, fan + X, warnings) |
| False phase 2 at round start | found + fixed |
| Boss regen | found + fixed (none now) |
| Boss to 0 HP | Ending -> Lobby in 6 s |
| Time limit (30 s) | Ending -> Lobby; role / scale / costume / anchor cleared |
| Sukuna disconnect (simulated) | no contest -> Lobby; next round normal |
| Full round cleanup diff | server: 0 differences; client: only an empty sound pool, an empty VFX pool and a neutral colour grade |
| Console | clean (only the Studio DataStore notice, Bug #28) |
| Multi-player (sorcerer win, rewards, defeat / spectate, Sukuna replace, sorcerer leave) | **not run** |

## 9. Needs manual work
- Multi-client test (Test > Clients and Servers, 2-3 players), then Publish.
- Turn on Game Settings > Security > Enable Studio Access to API Services to test real saving / rewards (Bug #28).
- Blender (when free): merge building detail into meshes; new boss animations for the phase 2 fan / X (they reuse the phase 1 animations now); import the placeholder creatures (Assets/Placeholders).
- Check the licence of the BugMan model / catalog items before publishing.

## 10. Remaining bugs / limitations
- Arena is ~2.3x the lobby footprint (733^2 vs 480^2); spec asks ~4x. The 2x "ShibuyaEvent" map in EventConfig.Arena is unused.
- Buildings are 4,475 individual Parts (no meshes); fine on PC, heavy for low-end mobile.
- Normal-round timeouts are a Sorcerer win; "Sukuna wins on timeout" only applies to Shibuya rounds (waiting on the user).
- Chance cap 35% unreachable (formula tops out at 30%).
- Cleave has no ground warning (it is a targeted rush).
- Sukuna's spot ends ~350 studs from the sorcerers' crossing spawns.
- Bug #11 (screen capture timeouts) and #28 (Studio API access) still open.
