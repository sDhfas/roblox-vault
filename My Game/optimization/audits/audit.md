# Audit, 2026-12-23 (night)

Read completely: all of `ServerScriptService` (22 services). Client: every loop and every render step checked, the controllers read except the menu art and the roll cutscene. Measured in Studio with one player, lowest graphics, 60 FPS cap, on the user's PC.
Severity: CRITICAL / HIGH / MEDIUM / LOW. Status: fixed (batch) / open / needs the user.

## Server
| # | Severity | What | Status |
|---|---|---|---|
| A1 | HIGH | `MatchService.runLoop`: any error inside a round ended the loop for good. Everybody in that server waits in the lobby until it shuts down | fixed, batch 1 |
| A2 | HIGH | Clients could send NaN or infinite aim positions (MoveCast, M1, GunShot). They reached physics (knockback direction) and every other client's effects | fixed, batch 1 (`RemoteGuard.Vector`) |
| A3 | MEDIUM | No limit on MoveCast, M1, GunShot, RollAction, DevAction: a script could flood the server | fixed, batch 1 (`RemoteGuard.Allow`) |
| A4 | HIGH | Sukuna's wheel was moved by the server every frame and sent to every player | fixed, batch 1 (`HaloController`) |
| A5 | LOW | `BossPhaseService` left one more `CharacterAdded` connection behind every round | fixed, batch 1 |
| A6 | LOW | Lists of credited / paid rounds grew forever | fixed, batch 1 |
| A7 | MEDIUM | Cloning the arena (6200 objects) is a 50-80 ms hitch, and it happened before the screen went black | moved behind the black screen, batch 1 |
| A8 | LOW | Sukuna's costume was only downloaded when the first Sukuna appeared: he got dressed on camera | fixed, batch 1 (preloaded) |
| A10 | MEDIUM | A fallen sorcerer was still counted as alive: "N sorcerers left" and the HUD number were one too high (the death reached EncounterService before MatchService) | fixed, batch 2 (`publishCounts(fallen)`) |
| A9 | note | Damage, cooldowns, hits, roles, rewards and saves are decided by the server only. Session-locked saves, duplicate-reward protection and movement checks were already there and are fine | ok |

## Client
| # | Severity | What | Status |
|---|---|---|---|
| C1 | MEDIUM | `WindController` moved 661 parts 30 times a second wherever they were: three quarters of all script time in the lobby | fixed, batch 1 |
| C2 | MEDIUM | First use of Reggie's truck / house in a session: one frame of 81 ms, ten more over 25 ms (models still loading) | preloaded, batch 1 |
| C3 | LOW | The results card left a `ViewportSize` connection behind every round | fixed, batch 1 |
