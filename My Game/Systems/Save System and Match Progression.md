---
tags: [system]
status: done
---
# Save System and Match Progression (Shibuya event, Phase 1)
Back to [[Systems Index]] · inspection: [[Shibuya Sukuna Event - Phase 0 Inspection]] · log: [[Changelog]]

## What it does
- **DataService** saves every player: classes, spins, cash, event progression and stats. One DataStore record per player; a session lock keeps two servers from ever writing the same record.
- **EventConfig** holds every Shibuya event number. Change values only there.
- **MatchService** gives each round an id and reports, once per round, whether it was **completed** and who completed it.
- **MatchProgressService** turns completed rounds into saved **event points**. Those points raise the server's chance of rolling the event (Phase 2 uses it).

## Scripts
| Script | Kind | Job |
|---|---|---|
| `ServerScriptService.Services.DataService` | server module, starts first | load, lock, autosave, release, shutdown save |
| `ReplicatedStorage.Shared.EventConfig` | shared module | all event settings + `Validate()`, `BossHealth(n)`, `BossDamageMultiplier(n)`, `ChanceFor(avg, n)` |
| `ServerScriptService.Services.MatchService` | server module (edited) | `MatchId`, `OnMatchCompleted`, `OnParticipantLeft`, `IsParticipant`, `GetMatchId` |
| `ServerScriptService.Services.MatchProgressService` | server module (new) | credits points, decay, eligibility, event chance, `SpendForEvent` |
| `ServerScriptService.Services.ClassService` | server module (edited) | its profile is now `data.Classes`, so it is saved |

## Save record (`PlayerData_v1`, key `u_<UserId>`)
```
Version = 1
Classes  = { OwnedList, Owned, Equipped, Locked, Spins, LuckySpins, Cash }
Progress = { MatchesCompleted, MatchesLeft, EventPoints, LastPointAt, RecentMatchIds, CountedTimes,
             EventsPlayed, LastEventAt, TimesSukuna }
Stats    = { FirstJoin, LastJoin, Sessions }
Lock     = { Session, JobId, Time }   -- only in the stored record, never in the live table
Shop     = { Items, New, Bundles, Codes, Equip, Custom, Tribute }   -- since 2026-12-23, see Shop System. Gamepasses are never in the save
```
- **New fields:** add them to `defaults()` in DataService. Old saves get them automatically (reconcile).
- **Breaking changes:** bump `SCHEMA_VERSION` and add a step in `migrate()`.

## Session lock rules
- **Load:** UpdateAsync takes the lock if it is free, ours, or older than 180 s. If it isn't, the load retries every 2.5 s, up to 6 tries; the last try takes the lock over.
- **Autosave (60 s):** writes the data and refreshes the lock time.
- **Leave:** runs the `BeforeRelease` hooks (leave penalty), then a final save that **removes** the lock.
- **Lost lock:** if a save finds another server's lock, this server marks the player `LostLock` and never saves them again.
- **Load failed:** the player gets TEMPORARY defaults that are **never saved** and is told to rejoin. Real data can't be wiped by a failed load.
- **Shutdown:** BindToClose saves and releases everyone (25 s cap).

## What counts as a completed round
All of these must hold (`EventConfig.Progression`):
1. The round lasted at least `MinMatchSeconds` (60 s).
2. It started with at least `MinParticipants` (2) players.
3. It ended with a result, or on the timer (if `CountTimeouts` is on).
4. The player was in the round **from its start** and is **still in the server at the end**.

**Not counted:**
- Leavers, even if they rejoin; a rejoin is a new player object and isn't a participant.
- Late joiners.
- Rounds that are too short.

## Protections
- **Duplicates:** a round id is credited once. The saved `RecentMatchIds` (last 25) and an in-server set both block it.
- **Farming:** at most `MaxCountedMatchesPerHour` (12) rounds give points in any rolling hour. Extra rounds still count in `MatchesCompleted` but give 0 points.
- **Trust:** everything runs on the server and comes from MatchService's own round loop. The client sends nothing.
- **Bad data:** players with temporary or unloaded data are skipped and are not eligible.

## Points going down (only these rules)
| Rule | Default | Setting |
|---|---|---|
| An event that includes you spends all your points | on | `Decay.ResetOnEventParticipation` |
| Idle decay: no credited round for 3 days, then -1 per extra day (applied on load and before a credit; the anchor moves so no day is charged twice) | on | `Decay.IdleDaysBeforeDecay`, `Decay.PointsLostPerIdleDay` |
| Leaving a round before it ends | off (0) | `Decay.LeaveMatchPenalty` |

## Event chance
Replaced in Phase 2 by a diminishing-returns formula with a population factor: see [[Event Roll and Boss Spin]].

It is published as `ReplicatedStorage` attributes `EventChance` and `EventEligible`, refreshed every Intermission, when data loads and when a player leaves. Cooldown and the roll itself come in Phase 2.

## Testing in Studio
Studio-only BindableFunctions in `ServerStorage.DevTools`; they are **never created in live servers**:

| Function | Commands |
|---|---|
| `MatchDebug` | `force`(length, intermission) starts a round with any player count; `end`(result); `leave`(userId); `state`; `replay` |
| `ProgressDebug` | `log`, `chance`, `recredit`, `decay`, `config` (for test runs only) |
| `DataDebug` | `get`, `raw`, `save`, `setRaw`, `tryLoad`, `mode` |

- **Studio API access is OFF**, so Studio uses an in-memory stand-in store with the same code path; it is wiped on Stop. To test real saving, turn on **Game Settings > Security > Enable Studio Access to API Services** ([[Bugs]] #28).

## Test results (2026-12-12, place v149)
- [x] 3 s round: not counted
- [x] Completed round: 0 → 1 point, saved, lock held
- [x] Same round replayed / re-credited: ignored
- [x] Leave mid-round, then rejoin: not a participant, 0 points, `MatchesLeft` +1
- [x] Hourly cap 2: round 3 credited, round 4 gives 0 points
- [x] Decay: 6 idle days → -3; second pass 0; within grace 0
- [x] Release save clears the lock, and the reload gets the data
- [x] Fresh foreign lock: load refused, our save refused (LostLock)
- [x] Stale lock taken over; fresh lock stolen on the last try
- [ ] Real DataStore round trip (needs Studio API access or a live server)
