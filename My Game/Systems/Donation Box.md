---
tags: [system]
---
# Donation Box
Back to [[Systems Index]] · see also [[Shop System]] · [[Save System and Match Progression]] · [[Stations and Roll Station]]

**Status:** built and tested in Studio on 2026-12-23, place version 459, not published. Waiting for the user's look.

> [!info] What the user wanted
> - "create a fully functional donation box make it be a box with the inverted spear of heaven ... piercing the box", working, with a working leaderboard and a model.
> - The blade is **our own design** and stays that way. The weapon from the anime belongs to Jujutsu Kaisen, so the box got a weapon of its own.

## What the player sees
- In the lobby under the DONATE sign: a shrine offering box with a cursed blade driven through it. The point comes out at the side and sticks in the ground.
- Walk up, press **E** (X on a gamepad, tap on a phone): a window with six amounts, 10 / 50 / 100 / 500 / 1,000 / 5,000 Robux.
- After paying: a thank-you, coins jump out of the box, everybody in the lobby reads "name donated 100 Robux". Players in a round are left alone.
- **TOP DONATORS** board behind the box: the ten players who gave the most, with face, name and total. It changes at once, and every 90 seconds it reads what happened in the other servers.
- A donation gives no Gold and no items. The window says so.

## Robux products
| Amount | Product id |
|---|---|
| 10 | 3750980196 |
| 50 | 3750980235 |
| 100 | 3750980261 |
| 500 | 3750980281 |
| 1,000 | 3750980314 |
| 5,000 | 3750980334 |

- The amounts were picked by Claude, the user named none. They can be taken off sale, not deleted. The Robux go to inthecenterofsolace, like everything in the shop.
- Another amount: make a Developer Product, add one line in `Shared.Donate`. The window has room for six.

## Scripts
| Script | Job |
|---|---|
| `Shared.Donate` | the list of amounts |
| `Services.DonationService` | purchase, total, board, thank-you |
| `Controllers.DonateController` | the window and the coins |
| `Workspace.Lobby.DonationBox` | the model (178 parts, only the stone and the core can be bumped into) |

- The total is `data.Donated` in the player's save, in the same record as the receipt: nothing gets lost, nothing counts twice.
- The board reads the OrderedDataStore `TopDonators_v1` (Studio: `Studio_TopDonators_v1`, so tests never get on the real board). If a write fails it is made up for later.
- The board is found by its title "TOP DONATORS". Don't rename that text, or the board stays empty.
- Test in Studio: `ServerStorage.DevTools.DonateDebug` (`put`, id, total / `refresh` / `top`).

## Tested in Studio
- Two free test donations through Roblox's own window (100 and 1,000), each on the board at once. The same receipt twice counts once. Total found in the stored save.
- Full board with real names and faces. Cancel, X and walking away close the window.
- **Not tested:** real Robux, a live server with real DataStores, a real phone, a gamepad.

## Open
- The boards **MOST WINS** and **ROUNDS SURVIVED AS SORCERER** next to it are still empty signs, nothing counts for them yet. They could be filled the same way.
