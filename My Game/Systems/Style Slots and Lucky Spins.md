---
tags: [system, shop]
created: 2026-12-24
---
# Style Slots and Lucky Spins
Back to [[00 Start Here]]

> The user, 24 Dec 21:27: "Make 4 slots one can be unlocked with gold the and the next ones with robux make it a significant amount of gold", 23:48: "3rd slot will be 150 robux and the 4th will be 250 robux", and 21:27: "if they buy their first one lucky spin they get a extra 4 for free once bought this deal goes away and is a limited time deal that goes away 10 hours after they first play the game include a countdown also"

## Slots
| Slot | Price | Where |
|---|---|---|
| 1 | free | |
| 2 | 5,000 Gold (until 25 Dec 10,000) | `Config.Roll.SlotPrice` |
| 3 | 150 Robux | gamepass 2132288094 ("Extra Style Slot") |
| 4 | 250 Robux | gamepass 2133093050 ("Fourth Style Slot") |

## Spins
- **Shop, page SPINS:** 1, 5 or 20 class spins for Gold. Lucky spins only for Robux: 1 for 49, 5 for 199. The chance of every class stands there.
- **Not enough Gold** anywhere (shop, slot, aura crates): a window with the Gold packs, the first one that is enough is marked.
- **No lucky spins** and he presses LUCKY: a window with the lucky spins.
- **First-buy deal:** the first single lucky spin brings 4 more. It is gone after the purchase or 10 hours after he first played. The clock runs on the shop button, in the shop and at the roll station (`Catalog.LuckyDeal`).
- **First Seal bundle:** 10 spins are in it now.

`Shared.Shop.Catalog` (`Luckies`, `LuckyDeal`, `Passes.StyleSlot4`), `ShopService`, `ClassService`, `RollService`, windows `Controllers.OfferUI`.

## On Roblox (created 24 Dec, 23:53)
| What | Robux | Number |
|---|---|---|
| Developer product "1 Lucky Spin" | 49 | 3751812741 |
| Developer product "5 Lucky Spins" | 199 | 3751812884 |
| Gamepass "Fourth Style Slot" | 250 | 2133093050 |
| Gamepass "Extra Style Slot" (third) | 150, was 199 | 2132288094 |

The shop asks Roblox for the price, so a new price on the website shows up in the game by itself. The pictures come from `Assets/VFX/Flame/shop_art/store_icons.py`.

**Tested in Studio:** made-up receipts for the real numbers (`PurchaseDebug`): first single spin 5, second 1, five 5, the same receipt twice counts once, First Seal 1,500 Gold and 10 spins. Roblox's window opens with the right name, price and picture. **Not tested:** paying with real Robux.
