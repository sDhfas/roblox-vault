---
tags: [system, economy, lobby]
created: 2026-12-24
aliases: [Daily Spins, Daily Wheel, DailyService]
---
# Daily Spin
Back to [[Systems Index]] · money and passes: [[Shop System]] · part of [[Master Overhaul - Progress]]

The wheel in the lobby used to turn for show with made-up prizes. Now it is real: **one free spin a day**, the server draws, the reward is saved before the wheel even starts to turn.

## Rewards (all in `Shared/Daily`)
| Slice | Reward | Chance |
|---|---|---|
| 1 | 1,500 Gold | 1 % |
| 2, 8 | 1 class spin | 24 % |
| 3, 7 | 100 Gold | 26 % |
| 4 | 2 class spins | 9 % |
| 5 | 200 Gold | 12 % |
| 6 | Zenin Clan Crate | 6 % |
| 9 | 350 Gold | 9 % |
| 10 | 3 class spins | 5 % |
| 11 | 600 Gold | 4 % |
| 12 | 1 Lucky Spin | 4 % |

Worth about 215 Gold a day, that is one won round. The panel in the game shows exactly these chances: wheel, panel and server read the same list.
Somebody who already owns everything in the Zenin crate gets 600 Gold instead, and the result says so.

## How it works
- **Ways in:** the ticket button next to the music button (gold dot = a spin is waiting) and the prompt in front of the wheel. The camera goes to the real wheel; when a round begins the screen closes by itself.
- **Day** = UTC day, like the Daily Tribute (00:00 UTC). The panel counts down to it.
- **Save:** `data.Daily = { Spin = last day, Spins = how often, Last }`. The day is written first, then the reward, then the save, then the client is told. Leaving in the middle loses nothing. On a save that did not load nobody can spin.
- **Scripts:** `Shared/Daily`, `Services/DailyService` (`AddAction`, `AddPart` for other daily things), `Controllers/WheelController` (the wheel itself, `SpinTo(slice, done)`), `Controllers/DailyController` (camera, panel, result, button).
- **Picture of the wheel:** `rbxassetid://95101664289745` (account Godzill0102, needs sharing before publishing), made by `Assets/VFX/Flame/overhaul/wheel_face.py`. Amounts and chances can be changed freely in `Shared/Daily`; another *kind* of reward in a slice needs a new picture.
- **Test hook (Studio only):** `ServerStorage.DevTools.DailyDebug` → `"shift", 86400` (tomorrow), `"spin", player`, `"draws", 200000`, `"record", player`.

## Tested 2026-12-24
200,000 draws: every slice within 0.1 % of its chance. Lands on the slice the server drew. Second spin on the same day refused, also after setting the clock back; next day works. Reward really arrives. Screen closes when the boss reel comes. No errors.
