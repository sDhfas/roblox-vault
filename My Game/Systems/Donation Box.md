---
tags: [system]
---
# Donation Box
Back to [[Systems Index]] · see also [[Shop System]] · [[Save System and Match Progression]] · [[Stations and Roll Station]]

**Status:** built and tested in Studio on 2026-12-23, place version 467, not published. Waiting for the user's look.

> [!info] What the user wanted
> - "create a fully functional donation box make it be a box with the inverted spear of heaven ... piercing the box", working, with a working leaderboard and a model.
> - "i made my own model replace yours with this one and have it stuck in the box" (19:17): the blade is **the user's own model** now, `ChainTanto.blend`.
> - "put the ... chain back on ... it should just be inside the box ... it should have the size of a dagger" (19:25): small, stuck in the lid, nothing comes out of the box.
> - "scale the crate down a little and remove the cat entirely" (19:34): the whole model is 85% of its first size, the lucky cat is gone.

## What the player sees
- In the lobby on the donate pad, under the DONATE sign: a shrine offering box, the dagger stuck in its lid, the chain hangs from the handle over the front edge.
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
| `Workspace.Lobby.DonationBox` | the model (only the stone and the core can be bumped into) |
| `Workspace.Lobby.DonationBox.ChainTanto` | the user's dagger: 7 meshes and 16 times the same chain link |

- The total is `data.Donated` in the player's save, in the same record as the receipt: nothing gets lost, nothing counts twice.
- The board reads the OrderedDataStore `TopDonators_v1` (Studio: `Studio_TopDonators_v1`, so tests never get on the real board). If a write fails it is made up for later.
- The board is found by its title "TOP DONATORS". Don't rename that text, or the board stays empty.
- Test in Studio: `ServerStorage.DevTools.DonateDebug` (`put`, id, total / `refresh` / `top`).

## The dagger
- Made by the user in Blender. For the game it was split into one mesh per color: `Assets/VFX/Flame/donation_box/ChainTanto.glb`, on Roblox model 92617194979720. Size in the game: about 1 stud per Blender unit, 3.7 studs long.
- Meshes: Steel 127041266313769, Edge 129686037816895, Engrave 107547692529763, Guard 82399731911513, Gold 78277002944027, Handle 128967592168139, Wrap 135740903112333, Link 97263678173535. Uploaded by 1371724734, so they belong on the permission list of [[Bugs]] #89 too.
- In the file the chain lies flat on the floor. In the game the same 16 links hang down, their places were worked out with gravity.
- The first blade (made by Claude) is in `ServerStorage.Backups.DonationBlade_20261223`.
- **The lucky cat** the friend's Claude had put on the same pad was taken out on the user's word. The gold of all pads was one mesh, so it was made again without the cat (`Assets/VFX/Flame/donation_box/PadsGold_NoCat.glb`, mesh 140622818228450). The originals are in `ServerStorage.Backups.LuckyCat_20261223`. If the pads are built again from `lobby_Stations2.glb`, the cat comes back: leave it out.

## Tested in Studio
- Two free test donations through Roblox's own window (100 and 1,000), each on the board at once. The same receipt twice counts once. Total found in the stored save.
- Full board with real names and faces. Cancel, X and walking away close the window.
- **Not tested:** real Robux, a live server with real DataStores, a real phone, a gamepad.

## Open
- The boards **MOST WINS** and **ROUNDS SURVIVED AS SORCERER** next to it are still empty signs, nothing counts for them yet. They could be filled the same way.
