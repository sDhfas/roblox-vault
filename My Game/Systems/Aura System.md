---
tags: [system, aura, shop]
status: waiting for review
updated: 2026-12-23
---
# Aura System
Back to [[Systems Index]] · since place version 390 (**not published**) · drawings: `Assets/VFX/Flame/aura_meshes/`

**In one line:** sorcerers wear an aura from a crate, fill a meter by hurting Sukuna, press **G** at 100% and the aura turns on for 15 seconds.

> [!important] The user's decision (2026-12-22): "drop the g moves i just wabted g to be how you use the aura". G is no attack. It turns the aura on: full look, stronger bonuses. Don't add special moves to it.

## How it works
- **Wearing it** (always): a small version of the look and the small bonuses. The energy round the legs rises with the meter, so everybody can see who is almost ready.
- **Meter:** only health that Sukuna really lost to you counts, half a percent per point of damage, so 200 damage fill it. At most 14% per hit and 24% per second. Team mates, dummies, NPCs and hits you take give nothing. It starts at 0 every round and is empty again after a defeat.
- **G** (gamepad: D-pad up, phone: tap the sign): only a living sorcerer in a round, with an aura on and 100%. Lasts 15 s, then the meter fills again.
- **Sukuna has no aura**, no meter and no bonuses, also when somebody becomes Sukuna in the middle of a round or uses the dev kit.
- Auras can only be changed outside a round.
- The server decides everything. The client sends "G was pressed" and nothing else.

## The 20 auras
Always -> while it is on.

| Crate | Aura | Rarity | Chance | Bonus |
|---|---|---|---|---|
| Zenin Clan | Construction (Mai) | Common | 34% | M1 damage +6% -> +18% |
| | Stone Fists (Jinichi) | Common | 28% | damage from Sukuna -5% -> -15%, M1 +2% -> +6% |
| | Heavenly Restriction (Maki) | Uncommon | 20% | speed +5% -> +18%, M1 +4% -> +12% |
| | 24 Frames (Naoya) | Uncommon | 13% | speed +8% -> +25%, cooldowns -8% while on |
| | Ten Shadows (Zenin inheritance) | Rare | 5% | moves +7% -> +18%, meter gain +5% |
| Grade 1 Sorcerers | Black Bird (Mei Mei) | Uncommon | 34% | meter gain +8%, speed +4% -> +16%, damage +8% while on |
| | Simple Domain (Kusakabe) | Uncommon | 28% | damage from Sukuna -8% -> -22%, 1.5 HP/s while on |
| | Ratio 7:3 (Nanami) | Rare | 20% | every 7th -> every 3rd hit is a crit (+60%) |
| | Boogie Woogie (Todo) | Rare | 13% | cooldowns -7% -> -18%, speed +8% while on |
| | Black Flash (Yuji) | Epic | 5% | M1 +6% -> +18%, 6% -> 18% chance for +8 damage |
| Disaster Curses | Ember Insects (Jogo) | Rare | 34% | +8% -> +22% while Sukuna is above 60% HP, meter gain +4% |
| | Disaster Plants (Hanami) | Rare | 28% | 5% -> 14% of the damage comes back as HP (max 6/s), 2 HP/s while on |
| | Captivating Tide (Dagon) | Epic | 20% | moves +7% -> +20%, cooldowns -5% -> -12% |
| | Iron Mountain (Jogo's domain) | Epic | 13% | +12% -> +30% while you are below 40% HP, damage from Sukuna -3% -> -10% |
| | Idle Transfiguration (Mahito) | Legendary | 5% | damage +6% -> +14%, damage from Sukuna -6% -> -16%, +2% more per hit while on |
| Special Grade | Adaptation (Mahoraga) | Epic | 36% | every hit you take makes the next one weaker (2% -> 5% each), damage +4% -> +14% |
| | Jackpot (Hakari) | Epic | 28% | meter gain +10%, starts at 20%, 5 HP/s and speed +14% while on |
| | Queen of Curses (Yuta) | Legendary | 19% | damage +8% -> +22%, stays on 15% longer |
| | Malevolent Shrine (Sukuna) | Legendary | 13% | moves +9% -> +26%, +5% -> +14% below 35% HP |
| | Limitless (Gojo) | Mythic | 4% | cooldowns -10% -> -25%, damage from Sukuna -6% -> -20%, damage +10% while on |

**Ceilings**, whatever adds up: damage +60%, protection 40%, speed +30%, cooldowns -30%, meter gain +50%.

## Crates
- Bought with Robux, go into the inventory, opened there whenever the player likes. The result is decided and saved on the server first, then the reel runs.
- A duplicate raises the aura's level (up to 5, +4% meter gain each). An aura at level 5 leaves the crate and the others share its chance. When nothing is left to win, the crate can't be bought or opened.
- All chances are shown before buying and before opening. Players in countries where Roblox forbids paid random items can neither buy nor open.
- **Not on sale yet.** To put them on sale:
  1. Creator Hub > the game > Monetization > Developer Products: make four products (Zenin Clan, Grade 1 Sorcerers, Disaster Curses, Special Grade). Pick the prices.
  2. Put the four ids into `Shared.Aura.Crates` (`ProductId`). The price on the button comes from Roblox by itself.
  3. Questionnaire of the game (Maturity & Compliance): say yes to paid random items.
  4. Buy one of each with a test account.

## Where what is
| What | Where |
|---|---|
| Numbers of the meter | `Shared.Aura.Meter` |
| The 20 auras and their bonuses | `Shared.Aura.Auras`, ceilings in `Shared.Aura.Bonuses` |
| Chances, rarities, levels | `Shared.Aura.Odds` (it warns in the output if a crate doesn't add up to 100) |
| Crates, product ids, roll time | `Shared.Aura.Crates` |
| How strong, how far, how see-through | `Shared.Aura.Visuals` |
| Drawing them | `Shared.AuraFX` + `Kit` + `Looks` (one file per crate) |
| Meter, G, bonuses | `Services.AuraService` |
| Inventory, opening, equipping | `Services.AuraCrateService` |
| Robux receipts (use this for every other product too) | `Services.PurchaseService` |
| Meter and AURAS button, screens, keys | `Controllers.AuraHUD`, `AuraUI`, `AuraController` |

Hooks in other scripts, all small: `DamageService.AddModifier` (bonuses run through it, at most three times the damage of the hit), `StatusService.Apply` with `time = math.huge`, the player attribute `AuraCdMult` in the cooldowns of `CasterKit`, `YukiService`, `ReggieService`, `MoveService` and `MoveController` (one line). A class built on `CasterKit` gets the cooldown bonus by itself. Backup of all of them: `ServerStorage.Backups.BeforeAura_20261222`.

## Adding an aura
Definition in `Auras`, a place and a chance in `Odds.Crates`, an icon in `Icons`, a look in `AuraFX.Looks.<crate>`: `Build` makes the pieces once and returns what moves them every frame, `On` is the moment G is pressed.

## How it was tested
- **Three real clients in one round** (`StudioTestService:ExecuteMultiplayerTestAsync`, see [[Tips and Tricks]]): 38 checks, all passed. Exact damage and meter numbers, ceilings, G refused for Sukuna and below 100%, no charging from team mates and dummies, visible on every client, defeat, end of the round, leaving with the aura on.
- **Saving:** crates, auras, levels and the worn aura go into the save, and a player who joins with that save has everything back at once. Only with the stand-in for the DataStore ([[Bugs]] #28).
- **Purchases** were simulated: the same receipt twice gives one crate. A real purchase needs the products.
- **Speed:** all 20 auras on at once with all turn-on effects: 60 frames per second on Ac3sz's PC.
- **Not tested:** a phone, a live server, real Robux, ten real players, how it all sounds (measured, not heard).

Test tools (Studio only, `ServerStorage.DevTools`): `AuraDebug` (peek / meter / use / wear / off), `CrateDebug` (give / open / equip / snapshot / policy / wipe), `PurchaseDebug`. In the game, developers have the button DEV: +3 EACH in the inventory and can press G in the lobby.
