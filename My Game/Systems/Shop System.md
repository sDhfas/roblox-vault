---
tags: [system, shop, robux]
status: waiting for review
updated: 2026-12-23
---
# Shop System
Back to [[Systems Index]] · since place version 439, crates for Gold since 452 (**not published**) · pictures: `Assets/VFX/Flame/shop_art/` · the user's text: [[PROMPT - Premium Shop (2026-12-23)]]

**In one line:** one shop with 5 release bundles, 12 gamepasses, 6 Gold packs and a promo code bar at the very bottom, plus a locker for everything you own.

> [!important] The user's decisions (2026-12-23)
> - Names and prices are his: "all look good excpet the footstep one replace that with something less clutterlike". So **no effects on the ground or around players for sale.** The footsteps became **Calling Card**, a picture on the screen.
> - "adding 6 gold gamepasses that give you an instan amount of gold while increasing": six packs.
> - "rename it to gold" (17:58): the money is called **Gold** on every screen and on Roblox since version 454. **In the scripts and in the saves it is still `Cash`** (attribute `Cash`, `data.Classes.Cash`). Never rename it there, or everybody loses his money.
> - "add like 2 release budnles with spins and crates and titlesd": five bundles instead of the three in his prompt.
> - "also add 2x luck gamepasses": two, one for class spins, one for aura crates.

## Where players find it
- Button **SHOP** on the left in the lobby, or the yellow pad in front of the shop building.
- On the left of the shop: RELEASE BUNDLES, GAMEPASSES, GOLD, PROMO CODES (jump there), LOCKER (what you own, put it on), AURA CRATES (the page from [[Aura System]]).
- A click on a card opens the big window: every item in it can be watched, every chance can be read.
- **B** = emote wheel (gamepad: D-pad left, phone: button), **V** = Technique Vault (D-pad right).

## Gamepasses
| Name | Robux | What you get | Key in the scripts | Id |
|---|---|---|---|---|
| Special Grade License | 399 | gold title SPECIAL GRADE, 2x Gold from all match rewards | License | 2132347588 |
| 2x Luck: Class Spins | 299 | normal spin: Rare 15 -> 30%, Legendary 5 -> 10%. Lucky spin: Rare 30 -> 60%, Legendary 20 -> 40% | LuckSpins | 2130746177 |
| 2x Luck: Aura Crates | 399 | the two rarest auras of every crate come twice as often (Limitless 4 -> 8%) | LuckCrates | 2129537751 |
| Final Word | 349 | 4 finishers: Black Spark, Cursed Pyre, Last Bloom, Soul Taken | Finishers | 2132000077 |
| King's Candidate | 299 | counts double in the spin that picks Sukuna (8 equal players: 12.5 -> 22.2%), never two rounds in a row | Candidate | 2132018169 |
| Daily Tribute | 249 | 150 Gold on every day you play (new day at 00:00 UTC) | Tribute | 2129942105 |
| Battle Theatrics | 249 | 4 emotes: Overtime, Last Laugh, Bring It, Still Mind | Emotes | 2132293634 |
| True Names | 199 | 6 moving name colors, over the head and in chat | Names | 2130271897 |
| Calling Card | 199 | 6 cards. Whoever you take down sees yours on the defeat screen, also over the results when you are the face of a won round | Cards | 2130625662 |
| Technique Vault | 199 | switch between your classes anywhere in the lobby (V) | Vault | 2128771370 |
| Endless Roll | 149 | the roll station spins by itself until your rarity comes. Same chances, your own spins | AutoRoll | 2129020234 |
| Title Forge | 149 | write your own title, up to 18 letters, through Roblox's filter | Forge | 2129398236 |

## Gold packs (Developer Products)
| Gold | Robux | Name on the card | Key | Id |
|---|---|---|---|---|
| 500 | 49 | Pocket Gold | P1 | 3750894033 |
| 1,200 | 99 | Sorcerer's Pay | P2 | 3750894092 |
| 2,800 | 199 | Mission Bounty | P3 | 3750894112 |
| 6,500 | 399 | Clan Treasury (recommended) | P4 | 3750894143 |
| 15,000 | 799 | King's Hoard | P5 | 3750894162 |
| 35,000 | 1,699 | Malevolent Fortune | P6 | 3750894196 |

The green line on a card ("+59% per Robux") is computed from the real prices, compared with the smallest pack.

## Release bundles (Developer Products, one of each per player)
| Name | Robux | Inside | Key | Id |
|---|---|---|---|---|
| First Seal | 199 | 1,500 Gold, title FIRST SEAL, name color TALISMAN, card SEALED FATE | FirstSeal | 3750894227 |
| Awakening | 299 | 10 class spins, 2 lucky spins, 2 Zenin + 1 Grade 1 crate, title AWAKENED | Awakening | 3750894256 |
| Shibuya Night | 499 | 4,000 Gold, title SHIBUYA SURVIVOR, name color NIGHT VEIL, finisher CRIMSON RAIN, emote GOOD DOG | ShibuyaNight | 3750894283 |
| Limit Breaker | 799 | 30 class spins, 8 lucky spins, one of each of the 4 crates, title LIMIT BREAKER | LimitBreaker | 3750894299 |
| Throne of Curses | 999 | 10,000 Gold, title HEIR TO THE THRONE, name color MALEVOLENT, card ROYAL DECREE, finisher OPEN SHRINE, emote THRONE OF SKULLS | Throne | 3750894317 |

## For Gold
Aura crates: 1,000 / 2,000 / 3,500 / 6,500 ([[Aura System]]). In the GOLD part: class spins, 50 Gold each (1, 5 or 20). In the locker: titles GRADE 4 (250), GRADE 3 (750), GRADE 2 (2,000), SEMI-GRADE 1 (4,000), GRADE 1 (7,500), card VISITING CARD (3,000), name color ASH (1,500), emote UNIMPRESSED (2,500). Free for everybody: emote RESPECT.

> [!info] Where Gold comes from (since version 452)
> Every round pays: 50 for taking part, 150 for a win (Sukuna 250), 2 per percent of the damage (up to 150), 100 for the most damage. A won round is about 200 to 350, a lost one about 100. In a normal round it is only Gold; spins, XP and titles belong to the Shibuya Incident. Switch: `EventConfig.Rewards.NormalCash` (1 = all of it, 0.5 = half, 0 = nothing). The texts in the shop change by themselves.

## Promo codes: how to add one
`ServerScriptService.PromoCodes`, one line per code. Only the server can read this file. Then save **and publish**.
```lua
["RELEASE"] = { Gold = 300, Spins = 5, Until = "2027-02-28" },
["MYCODE"]  = { Spins = 3, Crates = { Zenin = 1 }, Items = { "T_DayOne" }, Limit = 500 },
```
- Rewards, any mix: `Gold`, `Spins`, `Lucky`, `Crates` (Zenin, Grade1, Disaster, Special), `Items` (ids from `Shared.Shop.Items`).
- When: `From`, `Until` (days, UTC), `Limit` (first x players of the whole game).
- Every player once per code. Capital letters don't matter. One try per second, after 6 wrong ones a minute of rest.

| Code now | Gives | Ends |
|---|---|---|
| CHRISTMAS | 1,000 Gold + 10 lucky spins (2026-12-25) | never |
| CURSEDTHRONE | 300 Gold + 5 class spins + title DAY ONE | never |
| RELEASE | 300 Gold + 5 class spins | 2027-02-28 |
| SHOWDOWN | 300 Gold + 5 class spins | never |
| FIRST500 | 300 Gold + 5 class spins + name color FIRST LIGHT | after 500 players |

## How to change things
- **A price:** Creator Hub > the game > Monetization > Passes or Developer Products. The shop always shows the real price from Roblox, no script to change.
- **Take something off sale:** switch "for sale" off there. Passes and products can never be deleted.
- **A new cosmetic:** one line in `Shared.Shop.Items` (it says where it comes from: a pass, a bundle, Gold, a code). The locker shows it by itself.
- **A new gamepass or bundle:** make it on Roblox (picture 512 x 512, how: [[Tips and Tricks]]), then one entry in `Shared.Shop.Catalog` with its id. The card appears by itself. A new kind of perk also needs a line in `ShopService`.
- **Never** promise something in `Gets` that the game doesn't do.

## How it works
- **The server decides everything.** The client only asks (`ShopAction`). Nothing is given because a client says it paid.
- **Gamepasses are asked for live** (`UserOwnsGamePassAsync`) at every join, spawn and purchase, and never written into the save. Neither is what they give. If somebody gets his money back, the things are gone too. Only the Gold of Daily Tribute stays, so that one checks with `GetPassOwnershipAsync` that the pass is really bought and not a free trial.
- **Packs and bundles** run through `PurchaseService` like the crates: the reward and the receipt land in the same save, so one payment can never pay twice. The shop doesn't offer a bundle a second time.
- **Random things** (spins, crates, 2x Luck) show every chance before buying. Where Roblox forbids paid random items they can't be bought, and Gold can't buy spins there.
- **2x Luck** is computed in one place, `Shared.Shop.Luck`. The server rolls with it and every screen shows it.
- **Saved:** `data.Shop = { Items, New, Bundles, Codes, Equip, Custom, Tribute }`, the title you wear is in `data.Rewards.EquippedTitle`.

## Where what is
| What | Where |
|---|---|
| What is sold, texts, ids | `Shared.Shop.Catalog` |
| All 50 cosmetics, colors of titles and names | `Shared.Shop.Items` |
| 2x Luck, how chances are written | `Shared.Shop.Luck` |
| Pictures (drawn by `shop_art/icons.py`) | `Shared.Shop.Icons` |
| Calling cards | `Shared.Shop.Cards` |
| Finishers | `Shared.ShopFX` |
| Emotes (R6, computed, feet stay planted) | `Shared.Emotes` |
| Buying, owning, wearing, perks | `Services.ShopService` |
| Codes | `Services.CodeService`, the list: `ServerScriptService.PromoCodes` |
| Titles and names over heads, emotes, finishers | `Services.CosmeticService`, `Controllers.CosmeticController` |
| The shop on the screen | `Controllers.ShopUI` (+ Parts, Store, Details, Locker, Preview, Scenes), `ShopController` |
| Emote wheel and vault | `Controllers.QuickMenus` |

Small hooks in other scripts: `ClassData` and `ClassService` (chances, spending), `RollService` / `RollUI` / `RollController` (auto roll, chances), `Aura.Odds` / `AuraCrateService` / `AuraUI` / `AuraController` / `AuraHUD`, `EventService.WeightBonus`, `RewardService.CashBonus`, `EncounterService` / `EncounterController` (calling card), `VoxelSkin` / `VoxelUI`, `Main`, `Client`. All of them from before: `ServerStorage.Backups.BeforeShop_20261223`.

## For developers
- Small **DEV** buttons on every card (only the ids in `Config.Dev.UserIds`, and everybody in a Studio playtest): get a pack or bundle without paying, have a pass for this session. DEV again on a bundle takes it back.
- **In a Studio playtest you own all 12 passes.** Roblox says so for people who may edit the game. In the real game you don't.
- Test tools (Studio only) in `ServerStorage.DevTools`: `ShopDebug`, `CodeDebug`. Workspace attribute `ShopTestView` = Vector2(844, 390) lays the shop out like on that phone.

## Tested
- **Three real clients** (`StudioTestService`, see [[Tips and Tricks]]): packs, bundles once, the same receipt twice pays once, 2x Gold, daily Gold once per day, double chance to be Sukuna, spins for Gold, too expensive or not owned is refused, own title through the filter, a player from a country without paid random items, signs, emotes, finishers and calling cards on everybody's screen.
- **Codes:** valid, wrong, used, expired, not started yet, all places gone. Each one says why.
- **Leaving and coming back** with all five bundles, a pack, four codes and things put on: everything is back, used codes stay used. Only with the stand-in for the DataStore ([[Bugs]] #28).
- **By hand in Studio:** SHOP button and yellow pad, every page, scrolling, the code bar is the last thing, buying 500 Gold and Throne of Curses through Roblox's own window (test purchases, they cost nothing) and closing the window without buying, locker, emote wheel, vault, auto roll.
- **As a normal player** (a test window that owns nothing, no developer): Roblox's purchase window opened for all 12 gamepasses with the right name, one was bought through it, every pass gives what it says, and it is gone after a refund.
- **Phone size** 844 x 390: everything readable and reachable. 61 frames per second with the shop open.

## Not tested
- Real Robux, the published game, real saving on Roblox's servers (Studio has no access to them), a real phone, a gamepad.
- The sounds: all from the Roblox library, nobody has listened to them yet.

## Before publishing
- Creator Hub > the game > questionnaire (Maturity & Compliance): **yes** to paid random items, because spins, crates and 2x Luck are sold.
- Leave the products and passes unlisted outside the game (that is how they are), or players buy without seeing their real chances.
- The Robux go to **inthecenterofsolace**, because the game belongs to that account.
