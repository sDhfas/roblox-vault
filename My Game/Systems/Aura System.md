---
tags: [system, aura, shop]
status: waiting for review
updated: 2026-12-24
---
# Aura System
Back to [[Systems Index]] · since place version 390, crates on sale and dev menu since 410, decoration only since 416 (**not published**) · drawings: `Assets/VFX/Flame/aura_meshes/`

**In one line:** sorcerers wear an aura from a crate, fill a meter by hurting Sukuna, press **G** at 100% and the aura turns on for 15 seconds.

> [!important] The user's decision (2026-12-22): "drop the g moves i just wabted g to be how you use the aura". G is no attack. It turns the aura on: full look, stronger bonuses. Don't add special moves to it.

> [!important] The user's decision (2026-12-23): "i want the actual effects to be just cosmetic", "rikas arms shoudnt punch". **An aura is decoration.** It never knows that you attack or hit somebody. No hands, fists, dogs or weapons that strike along, nothing drawn on the boss, and G is a show round your own body. Only the bonuses do something, and they live on the server. In every text a player reads it says "boss", not "Sukuna".

> [!important] The user's decision (2026-12-24): "cleaner, more polished, less cluttered, more visually consistent, better integrated with the character. Preserve the identity of each aura." See **Calm** below before you add a piece to a look.

## Calm: the rules every look follows (2026-12-24, place v527)
1. **One thing that is its own** (the wheel, the hounds, the tide, the shrine ...) and **one quiet energy** round the legs. Nothing else is big.
2. The energy ends at the shoulders. Head, arms and weapon stay free. Black shapes with a bright edge (`solid = true`) are never see-through: they lose the black.
3. Few small cubes (a third of before), small rings, soft light. No flowers in the footsteps any more, no inverted screen at Limitless.
4. While somebody attacks in a round his energy sinks to half: the punch is what the others have to see (`Visuals.Duck`).
5. G is about two thirds of the size it had, and never pulls the arms out of a punch that is being thrown.

All the numbers for this are in `Shared.Aura.Visuals`. The looks from before: `ServerStorage.Backups.BeforeOverhaul_20261224.AuraFX`.
**Tested with five players at once** (`optimization/harness`): equip, not owned, nine quick changes, take off, save, new body, round, G with empty / full bar, end of G, killed, left while it was on, boss, after the round. Every screen shows every aura exactly once, nothing stays behind.

## How it works
- **Wearing it** (always): a small version of the look and the small bonuses. The energy round the legs rises with the meter, so everybody can see who is almost ready.
- **Meter:** only health that Sukuna really lost to you counts, half a percent per point of damage, so 200 damage fill it. At most 14% per hit and 24% per second. Team mates, dummies, NPCs and hits you take give nothing. It starts at 0 every round and is empty again after a defeat.
- **G** (gamepad: D-pad up, phone: tap the sign): only a living sorcerer in a round, with an aura on and 100%. Lasts 15 s, then the meter fills again. The key is an InputContext in `PlayerScripts`. Never put it into `PlayerGui`, Roblox empties that at every spawn ([[Bugs]] #97).
- **Sukuna has no aura**, no meter and no bonuses, also when somebody becomes the boss in the middle of a round or tries a boss kit with the dev menu. That counts for every boss (`ClassData.BossKitOf`), not only for Sukuna.
- Auras can only be changed outside a round.
- The server decides everything. The client sends "G was pressed" and nothing else.

## The 20 auras
Always -> while it is on.

| Crate | Aura | Rarity | Chance | Bonus |
|---|---|---|---|---|
| Zenin Clan | Construction (Mai) | Common | 34% | M1 damage +6% -> +18% |
| | Stone Fists (Jinichi) | Common | 28% | damage from boss -5% -> -15%, M1 +2% -> +6% |
| | Heavenly Restriction (Maki) | Uncommon | 20% | speed +5% -> +18%, M1 +4% -> +12% |
| | 24 Frames (Naoya) | Uncommon | 13% | speed +8% -> +25%, cooldowns -8% while on |
| | Ten Shadows (Zenin inheritance) | Rare | 5% | moves +7% -> +18%, meter gain +5% |
| Grade 1 Sorcerers | Black Bird (Mei Mei) | Uncommon | 34% | meter gain +8%, speed +4% -> +16%, damage +8% while on |
| | Simple Domain (Kusakabe) | Uncommon | 28% | damage from boss -8% -> -22%, 1.5 HP/s while on |
| | Ratio 7:3 (Nanami) | Rare | 20% | every 7th -> every 3rd hit is a crit (+60%) |
| | Boogie Woogie (Todo) | Rare | 13% | cooldowns -7% -> -18%, speed +8% while on |
| | Black Flash (Yuji) | Epic | 5% | M1 +6% -> +18%, 6% -> 18% chance for +8 damage |
| Disaster Curses | Ember Insects (Jogo) | Rare | 34% | +8% -> +22% while the boss is above 60% HP, meter gain +4% |
| | Disaster Plants (Hanami) | Rare | 28% | 5% -> 14% of the damage comes back as HP (max 6/s), 2 HP/s while on |
| | Captivating Tide (Dagon) | Epic | 20% | moves +7% -> +20%, cooldowns -5% -> -12% |
| | Iron Mountain (Jogo's domain) | Epic | 13% | +12% -> +30% while you are below 40% HP, damage from boss -3% -> -10% |
| | Idle Transfiguration (Mahito) | Legendary | 5% | damage +6% -> +14%, damage from boss -6% -> -16%, +2% more per hit while on |
| Special Grade | Adaptation (Mahoraga): the wheel, no sword | Epic | 36% | every hit you take makes the next one weaker (2% -> 5% each), damage +4% -> +14% |
| | Jackpot (Hakari) | Epic | 28% | meter gain +10%, starts at 20%, 5 HP/s and speed +14% while on |
| | Queen of Curses (Yuta): her hands on your shoulders (G: the same two grow and shrink back), her ring on a chain round your neck, no halos | Legendary | 19% | damage +8% -> +22%, stays on 15% longer |
| | Malevolent Shrine (Sukuna) | Legendary | 13% | moves +9% -> +26%, +5% -> +14% below 35% HP |
| | Limitless (Gojo) | Mythic | 4% | cooldowns -10% -> -25%, damage from boss -6% -> -20%, damage +10% while on |

**Ceilings**, whatever adds up: damage +60%, protection 40%, speed +30%, cooldowns -30%, meter gain +50%.

## Crates
| Crate | Robux | or Gold | Product id |
|---|---|---|---|
| Zenin Clan | 80 | 1,000 | 3750775458 |
| Grade 1 Sorcerers | 150 | 2,000 | 3750775540 |
| Disaster Curses | 240 | 3,500 | 3750775571 |
| Special Grade | 400 | 6,500 | 3750775601 |

- **For Gold** (user, 2026-12-23: "somewhat grind for them but not a lot"): the cheapest one is about 5 rounds, the best one about 35. Change it in `Shared.Aura.Crates` (`Cash = ...`). Don't make them cheaper than the same amount in Gold packs, or nobody uses the Robux button. Gold can be bought, so the rules for paid random items count here too.

- **Prices** are the user's (2026-12-23). They are Developer Products, not gamepasses: a gamepass can be bought only once, a crate again and again. Icons: `Assets/VFX/Flame/aura_meshes/product_icons/`.
- **Changing a price:** Creator Hub > the game > Monetization > Developer Products. The shop shows the new price by itself, no script to change.
- **One free Zenin crate for every player** (user: "Every player should get 1 free tier 1 crate"), once per account, also for players who were here before. The lobby shows 1 FREE CRATE next to the AURAS button until it is opened. Switch: `Crates.Starter`.
- Crates go into the inventory and are opened there whenever the player likes. The result is decided and saved on the server first, then the reel runs.
- A duplicate raises the aura's level (up to 5, +4% meter gain each). An aura at level 5 leaves the crate and the others share its chance. When nothing is left to win, the crate can't be bought or opened.
- **2x luck:** the gamepass "2x Luck: Aura Crates" ([[Shop System]]) doubles the two rarest auras of every crate, the other three share the rest in whole numbers (Special Grade: 29 / 22 / 15 / 26 / 8%). The shop shows every player his own chances.
- All chances are shown before buying and before opening. Players in countries where Roblox forbids paid random items can't buy crates or open bought ones. Free ones they can open.
- **Leave the four products unlisted** in Creator Hub > Monetization > Shop (they are, that is Roblox's default for new ones). Listed products are also sold outside the game, where our region check and the player's real chances are missing.
- If an id in `Shared.Aura.Crates` is 0, the server looks for a product with exactly the crate's name.
- **Before publishing:** questionnaire of the game (Maturity & Compliance), say yes to paid random items.

## Dev menu
In the lobby: button **DEV: AURAS** under the AURAS button. Only for the ids in `Config.Dev.UserIds` (inthecenterofsolace and Godzill0102), in the published game too, and for everybody in a Studio playtest. The server checks every button again.
- **Looking:** all 20 auras. Click one for a big preview (drag to turn, scroll to zoom), ONLY WORN / TURNED ON / PLAY G AGAIN, bonuses below it.
- **Trying:** PUT IT ON wears it without owning it, until you leave or take another one. TRY IT IN THE GAME also closes the menu and turns it on for 15 s. Neither works in a running round.
- **Keeping:** ADD TO MY COLLECTION (again = one level more) and GIVE ME ALL 20 go into the save.
- **Crates:** +1 / +5 / +10 put crates into your inventory, OPEN ONE opens one. They count as free ones.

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

Hooks in other scripts, all small: `DamageService.AddModifier` (bonuses run through it, at most three times the damage of the hit), `StatusService.Apply` with `time = math.huge`, the player attribute `AuraCdMult` in the cooldowns of `CasterKit`, `YukiService`, `ReggieService`, `MoveService` and `MoveController` (one line). A class built on `CasterKit` gets the cooldown bonus by itself. Backup of all of them: `ServerStorage.Backups.BeforeAura_20261222`. The looks from before they became decoration: `ServerStorage.Backups.BeforeAuraCosmetic_20261223`.

## Adding an aura
**What a look may do:** float, breathe, turn, flicker, follow the body, lean into the wind, grow with the meter. **What it may not do:** react to M1s, moves or hits (`Shared.AuraFX` doesn't even tell it), strike, shoot or bite in front of the player, throw things further than about 4 studs, or stand between the player and his own camera (`s.own` = it is his own aura: move big things beside him).

Definition in `Auras`, a place and a chance in `Odds.Crates`, an icon in `Icons`, a look in `AuraFX.Looks.<crate>`: `Build` makes the pieces once and returns what moves them every frame, `On` is the moment G is pressed.

## How it was tested
- **Three real clients in one round** (`StudioTestService:ExecuteMultiplayerTestAsync`, see [[Tips and Tricks]]): 38 checks, all passed. Exact damage and meter numbers, ceilings, G refused for Sukuna and below 100%, no charging from team mates and dummies, visible on every client, defeat, end of the round, leaving with the aura on.
- **Saving:** crates, auras, levels and the worn aura go into the save, and a player who joins with that save has everything back at once. Only with the stand-in for the DataStore ([[Bugs]] #28).
- **Purchases:** one test purchase through the real Roblox window in Studio (it costs nothing there) and simulated receipts for all four products. Each gives its own crate, the same receipt twice gives one.
- **Free crate and dev menu:** three clients. A new player and an old save get the free crate, nobody gets it twice, a normal player sees no dev menu and the server refuses all its buttons.
- **Decoration only:** all 20 auras turned on, once standing still and once punching. The own arm goes 2.7 studs forward, no hand, fist, dog or weapon of an aura moves with it. With a boss in a real round: bonuses exactly as before, nothing drawn on him, nothing that can be hit or touched.
- **The real G key** (after [[Bugs]] #97): all 20 auras, after dying, after a round, while sprinting. With three clients, two rounds in a row, a script pressed the same key binding.
- **Speed:** all 20 auras on at once with all turn-on effects: 60 frames per second on Ac3sz's PC.
- **Trying it alone:** FORCE START with one player always makes you the boss, and the boss has no aura. Press G in the lobby instead (developers need no full meter there) or play with two.
- **Not tested:** a phone, a live server, real Robux, ten real players, how it all sounds (measured, not heard).

Test tools (Studio only, `ServerStorage.DevTools`): `AuraDebug` (peek / meter / use / wear / off), `CrateDebug` (give / open / equip / snapshot / policy / wipe), `PurchaseDebug`. In the game, developers have the dev menu (above) and can press G in the lobby.
