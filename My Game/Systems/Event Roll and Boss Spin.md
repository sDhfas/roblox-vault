---
tags: [system]
status: done
---
# Event Roll and Boss Spin (Shibuya event, Phase 2)

> [!important] v2 (2026-12-12, user)
> The spin is now a reel of the **players** every round, landing on who becomes **Sukuna**; everyone else is a Sorcerer.
> - **Odds:** weight = 1 + 0.5 × completed matches **in this server** without being Sukuna (cap 20). This counter is in-memory per server: not saved, and it resets when the player is picked. Last round's Sukuna sits out when others are present. Since 2026-12-23 the gamepass King's Candidate ([[Shop System]]) counts double here (`EventService.WeightBonus`).
> - **Shibuya roll:** the Shibuya Incident chance below is rolled at the same moment and only changes the ending: "THE SHIBUYA INCIDENT HAS BEGUN".
> - **Confirmation:** the client names the Sukuna only if `NextBossUserId` matches.
> - **Tests:** weighted draw 100k OK; spun player becomes the Boss.
> - Sections below that describe "Sukuna vs normal round" cards are the v1 reel (replaced).
Back to [[Systems Index]] · Phase 1: [[Save System and Match Progression]] · log: [[Changelog]]

## Flow
1. **Intermission starts.** MatchService counts down.
2. **10 s before the round** (`EventConfig.Spin.LeadTime`), `MatchService.OnBeforeRound` fires and **EventService.Roll** runs on the server:
   1. It works out the chance from the eligible players (`EventConfig.ChanceBreakdown`).
   2. It draws **one** random number. If the number is below the chance, the event is a **success**.
   3. On success it sets `EventState = "Activated"` and `EventRollId` on ReplicatedStorage, **before anyone is told**.
   4. It builds the reel: card order, the landing card (= the result) and where on that card the marker stops.
   5. It sends `EventRoll` to all clients with a shared start time.
3. **Clients** (`EventController` → `EventSpinUI`) play exactly that reel.
   - They decide nothing.
   - They only celebrate if `EventState` / `EventRollId` confirm the activation.
   - A "success" that wasn't activated shows **ROLL CANCELLED**.
4. **Round starts.** `EventState = "Running"` and the participants' event points are spent (`ResetOnEventParticipation`).
   - Sukuna, roles and the arena come in later phases; for now it is still a normal round.
5. **Round ends.** `EventState` is cleared.
6. **Intermission aborted** (too few players). The activation is cancelled, the cooldown is given back and everyone is told.

## The formula (all numbers in `EventConfig.Chance`)
```
average = total points of eligible players / eligible players
bonus   = MaxBonus (25%) × (1 − e^(−average / Softness 8))      -- diminishing, never reaches 25%
factor  = min(eligible / FullPopulation 8, 1)                    -- small servers get part of it, big ones no more
chance  = clamp(Base 5% + bonus × factor, 0, Max 35%)
chance  = 0 if: disabled · eligible < 5 · cooldown (20 min AND 2 normal rounds since the last event)
```
- **Ceiling:** the real ceiling is 30% (Base + MaxBonus). `Max` 35% is a hard safety cap.
- **Server size:** a 60-player server with the same history rolls exactly like an 8-player one.

| avg pts \ eligible | 5 | 8 | 12 | 30 | 60 |
|---|---|---|---|---|---|
| 0 | 5.0% | 5.0% | 5.0% | 5.0% | 5.0% |
| 4 | 11.1% | 14.8% | 14.8% | 14.8% | 14.8% |
| 8 | 14.9% | 20.8% | 20.8% | 20.8% | 20.8% |
| 16 | 18.5% | 26.6% | 26.6% | 26.6% | 26.6% |
| 25 (max) | 19.9% | 28.9% | 28.9% | 28.9% | 28.9% |

## Duplicate protection
- One roll per intermission (`rolledThisIntermission`); a second attempt is refused.
- No roll while `EventState` is Activated or Running.
- Cooldown: `EventConfig.Cooldown.Seconds` and `MatchesBetween`.
- Clients ignore any roll id they've already seen, and never celebrate without server confirmation.

## The spin UI (`EventSpinUI`)
- **Layout:** dim screen, charcoal plate, "EVENT ROLL / SHIBUYA INCIDENT?", the chance in red and a breakdown line (eligible players, average points, bonus × population factor).
- **Cards:** crimson-black **SUKUNA 宿儺 / SHIBUYA INCIDENT** cards and steel **NORMAL ROUND / 1 v ALL** cards. 44 cards fly past a gold marker.
- **Motion:** 6.5 s quartic ease-out (fast start, long slow-down, final crawl). Each passing card plays a click and wobbles the marker.
- **Success:** the card pops, a red flash and panel shake, the title becomes "SUKUNA HAS AWAKENED", and "THE SHIBUYA INCIDENT HAS BEGUN" slams in (black_flash + heavy_slam). It holds 3.4 s.
- **Failure:** "NORMAL ROUND / Not this time. Every completed match raises the chance." It holds 1.8 s.
- **Phones:** the panel scales to the screen.

## Settings (`EventConfig.Spin`)
| Setting | Value |
|---|---|
| LeadTime | 10 s |
| Duration | 6.5 s |
| ReelCards | 44 |
| ShowOnFail | true |
| CardsPerSukuna | 20 (reel mix at low chance) |

## Studio test hook
`ServerStorage.DevTools.EventDebug` (Studio only):

| Command | What it does |
|---|---|
| `force`(true/false) | sets the next roll's result |
| `roll` | rolls right now |
| `rollAgain` | rolls a second time in the same intermission (must be refused) |
| `config`("Section.Key", v) | changes a setting for the test |
| `history` | recent rolls |
| `cooldown` | cooldown state |
| `reset` | clears the event state and cooldown |
| `draws`(chance, n) | runs the real random generator n times |

## Test results (2026-12-12, v151)
- [x] Formula table above; Validate() reports 0 problems; cooldown → 0
- [x] Random generator matched its odds over 100k draws (4.96 / 20.09 / 34.90 %)
- [x] Forced success: Activated **before** the spin; second roll refused; spin landed on SUKUNA; Running at round start; points spent; cleared at round end
- [x] Next intermission on cooldown: blocked, no spin
- [x] Forced failure: NORMAL ROUND, no event state
- [x] Spoofed success with no activation: ROLL CANCELLED
- [ ] Watch with 5+ real players in a live server

## Notes
- **Shibuya map:** user wants it **2x bigger**. `EventConfig.Arena.SizeScale = 2`; spawns and the veil (radius 280) are already doubled.
- **Next (Phase 3, needs approval):** boss role assignment (`EventConfig.Boss.Selection`).
