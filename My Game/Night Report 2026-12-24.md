---
tags: [report, release]
created: 2026-12-24
place_version: 576
---
# Night Report 2026-12-24: the big overhaul before the release
Back to [[00 Start Here]] · log: [[Changelog]] · bugs: [[Bugs]]

> [!important] Not published
> Everything is saved in the place (version 576). Publishing is up to the user.
> Copies of the whole place on sDhfas's PC: `Claude outputs/Place backups/` (01:58 before everything, 09:42, and one from the end). Older states of every script and model that was changed: `ServerStorage.Backups.*_20261224`.

## 1. Finished and checked
| What | State |
|---|---|
| Lobby speed and holes | Houses rebuilt as fewer closed meshes, 1,419 effect meshes without collision data, the spin island is 10 meshes instead of 10,432 blocks |
| Front gate, the pit and the floating wall end beside it | Fixed, new shut gate |
| Camera walls | The camera no longer goes through walls and floors in lobby and city |
| Grand Patron | Out of the game, backup kept |
| Kurogane | Shown as **Sorcerer Killer** (`Shared.CharacterNames`), new M1s and three abilities per weapon: [[Sorcerer Killer - Weapons]] |
| Kagari | Boss on the quarry map: [[Kagari]] |
| Only bosses stun | [[Only Bosses Stun]] |
| Fist fighter (Iwao), Kagari's own model, excavator in the quarry | Taken out on the user's word (24 Dec, 11:09 to 11:23), backups kept |
| Kashimo's face, Sukuna's walk in, Kamo, Mai, Reggie, Mechamaru, Yuki | Reworked, own drawn effects for each: [[Drawn Effects (Ink)]] |

## 2. Characters
- **Sorcerer Killer:** the blade no longer rolls over after a stroke. New strokes for katana (5), dagger (4) and staff (4), damage and pace as before. The hotbar changes with the weapon. Keys Z, X, C.
- **Kagari:** fast, steps from one side to the other and stabs. Flash Step, Relentless Assault, Vanishing Counter, Falling Edge, awake with more. Own dash. Real sword sounds. Her entrance: she picks up a head, throws it away, draws the sword from her back.
- **Mai:** new guns and gear. Rifle 3 -> 2.5 a round, rocket 70 -> 52 (splash 25 -> 18), sniper cooldown 35 -> 30 s, rocket 40 -> 34 s.
- **Kamo, Reggie, Mechamaru, Yuki:** damage and timing as before, except Crimson Snare (Kamo) 1.4 -> 2 s and Constriction (Yuki) 1.5 -> 2 s, both slow now instead of holding still.

## 3. Speed, before and after
Measured in Studio on this PC, standing at 8 places in the lobby. Real phones were not measured.

| | Before | After |
|---|---|---|
| Draw calls (average) | 313 | 249 |
| Draw calls at the spawn | 552 | 434 |
| Triangles | 392,768 | 351,394 |
| Draw calls of shadows (graphics level 10) | 534 | 202 |
| Triangles of shadows | 1,060,152 | 469,200 |
| Memory for physics | 172.6 MB | 135.6 MB |
| Views in which one looks through a wall from behind | 2.9 % | 0.29 % |
| Time with sounds cut off, big fight | 0.864 % | 0.049 % |

- Server in a fight with 4 to 6 clients on one PC: 60 beats a second in the city, 45 to 51 in the quarry (server and all clients share one PC, so a real server should do better). The quarry has one hitch of 0.5 to 3.5 s when it is loaded.
- Effects: at most about 1,600 hidden parts are kept ready for each client. Nothing grows from round to round (3 rounds in a row).

## 4. Bugs and exploits
Fixed: [[Bugs]] #99 and #101 to #124.

**A mistake of mine:** from about 11:45 to 14:30 on 24 December Kagari could not walk at all. A piece of her hair was anchored. Fixed the same afternoon.

Exploits: every remote was read through once more. Damage, cooldowns, rewards, classes and ranges are decided on the server, requests are limited and checked. No open hole found. That is a check by reading and by the tests of 13 December, not a promise.

Found, not touched (they belong to somebody else):
- `MoveController`: pressing a move that needs a target looks through the whole world for one, every time. And it lets you press moves while you are stunned (the server refuses them).
- **14 pictures of the quarry are missing** and fill the output: 85666520695274, 127890413629470, 73336349418590, 84502741322232, 115855855305658, 87788244872762, 108668159569536, 115541289492215, 124868303105817, 130077771266388, 78008417991580, 104169360397524, 82641781262736, 121450424729602. Two petal pictures as well: 97142837015028, 85327844984412.
- `ShopUI` builds 8,503 screen objects at the start, `QuickMenus` 1,279. Building them when they are opened first would make joining faster.
- Phones: "1 FREE CRATE" covers the first two moves, the AURAS button stands where the thumb is.
- "DAILY EMOTES, coming soon" is still a sign in the lobby.
- Whoever falls out of the city is not put back (in the quarry he is).

## 5. Not finished, not tested
- A real phone, a live server, more than 6 players at once. Only the emulator and clients on one PC.
- How the new sounds sound. Claude can't listen.
- Saving in a live server (Studio has no access to the real save data).
- Buying anything with real Robux.
- Class spin with the smaller island: the film and the screen were looked at, a spin was not started (it would have changed the user's own save).

## 6. What would bring players back
Best first. Nothing of it is built.
1. **A first round that explains itself** (small). Three short steps for new players: roll a class, hit the dummy with M1 and all four moves, join the round. Today there is one line of text.
2. **Result screen with your own best** (small). Damage to the boss, seconds alive, saves, and "best so far". The numbers are already counted (`EncounterService`).
3. **Mastery for every class** (medium). Playing a class fills its own bar, ten steps, each with something to show: a title, a colour for the effects, a card. No stronger moves. Design has to be written and approved first.
4. **More for the losers and for helpers** (small). Gold for time alive and for hits that saved somebody, not only for winning.
5. **Weekly boss rule** (medium). One small twist per week, for example night with fog, or the boss starts awake. Uses the maps and bosses that exist.
6. **Boss picks between two arenas or entrances** (small). The one who becomes the boss feels chosen.
7. **Play with friends** (medium). A party that stays together through the rounds, and a small Gold bonus for the whole party.
8. **Three daily tasks** (medium). "Break the boss's wind-up twice". Short, done in two rounds, no punishment for a missed day.

## 7. What could be sold
Best first. Looks only, nothing that makes anybody stronger. Prices are suggestions, nothing is on sale.

| # | Product | Why somebody wants it | Robux | Work | Balance |
|---|---|---|---|---|---|
| 1 | Weapon looks for the Sorcerer Killer (katana, dagger, staff) | One sees his weapons all the time | 149 each, 349 for all three | small, the parts are separate already | none |
| 2 | Effect colours for a class (Kashimo in red, Kamo in black) | Everybody sees it in every fight | 99 a class | small to medium, many drawings take a tint | none, warning circles must stay red |
| 3 | Entrances for the boss | You are the boss once in a while, then all look at you | 249 | medium, each one is a film | none |
| 4 | Victory poses on the result screen | A moment for a picture | 79 each | small, like the emotes | none |
| 5 | Supporter pass: badge in chat, name colour, a lantern of your own in the lobby | To help and to show it | 199 once | small | none |
| 6 | Companion looks (Garuda, the creature on the shoulder) | They are characters of their own | 149 | medium | none |
| 7 | Lobby effects (petals, footsteps) | Shows off between the rounds | 79 | small | none, off on weak phones |

Better not: stronger moves, more health, revives, faster cooldowns, and more things behind random crates. The crates that exist need the questionnaire of Roblox (paid random items) before the release.

## 8. Ready for the release? 68 of 100
| Part | Points | Why |
|---|---|---|
| Looks | 16 / 20 | Lobby, city, classes and bosses are of one piece. Missing pictures in the quarry, "coming soon" sign |
| Playing | 16 / 20 | Whole rounds with 4 to 6 clients run without errors on both maps. Never tried with real people |
| Speed | 13 / 20 | Clearly better numbers, but no phone was measured, a hitch when the quarry loads |
| Safety | 15 / 20 | Server decides everything that matters. Saving and buying never tried live |
| First impression | 8 / 20 | Hardly any introduction, two buttons in the way on phones, only music can be turned off in the game |

**What stands in the way most:**
1. **Do the meshes and pictures load for other people?** Some were uploaded from other accounts ([[Bugs]] #85, #89, the quarry). If not, players see an empty place. Needs a private test with an account that has nothing to do with the game.
2. **Saving** in a live server, before the first person pays.
3. **Questionnaire of the experience:** paid random items: yes. Violence: the entrance of Kagari shows a cut-off head (no blood).
4. **Names and characters from Jujutsu Kaisen.** The owner of the rights can have such a game taken down or its income stopped. Claude is no lawyer. The more is sold, the more that matters.
5. One round with real people, one of them on a phone.

## For the friend
- **Grand Patron is out**: class, roll, screens, services. Backup `GrandPatron_20261224`.
- **Which boss belongs to which map:** `EventConfig.Boss.KitByMap`. The quarry is Kagari's. Without the line it is Sukuna everywhere.
- **The excavator is out of the quarry** because the user said so. It should come out of your Blender file as well, or it is back with the next export. Backup `QuarryExcavator_20261224`.
- **Stuns:** see [[Only Bosses Stun]]. `StatusService` has `Slow`, `Drag` and `SteadyUntil` now.
- **`KagariDash`** lends her own numbers to `DashData` and `DashFX` while somebody plays her. Your files are unchanged.
- **Sorcerer Killer:** `ClassData.Classes.Kurogane.Weapons` and one block in `ClassData.KitFor`: the hotbar follows the weapon in his hand.
- Shared scripts with small changes of mine: StatusService, CombatService, YukiService, Config, Main, CasterKit, CombatController, MoveService, MovementController, SFX, AnimClips, AvatarService, Remotes, EventConfig, ClassData, InkKit, CastKit. Every original is in `ServerStorage.Backups`.
- On phones: AURAS and "1 FREE CRATE" (see 4.).
