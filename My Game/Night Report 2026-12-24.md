---
tags: [report, release]
created: 2026-12-24
place_version: 582
---
# Night Report 2026-12-24: the big overhaul before the release
Back to [[00 Start Here]] · log: [[Changelog]] · bugs: [[Bugs]]

> [!important] Not published
> Everything is saved in the place (version 582). Publishing is up to the user.
> Copies of the whole place on sDhfas's PC: `Claude outputs/Place backups/` (01:58 before everything, and 09:42). A newer copy needs somebody at the PC: File > Download a Copy. Everything since then is in the version history of the place on Roblox. Older states of big changes: `ServerStorage.Backups.*_20261224`.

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
| The spin draws the map, the map decides the boss, then the player is drawn | [[Boss and Map Reel]] |
| No boss has a second phase | switched off (`EventConfig.Boss.Phase2.On`), not deleted |
| Options card (music, effects, camera shake), guide for new players, nobody is lost who falls out of the city | [[Options Card and Guide]] |
| Fist fighter (Iwao), Kagari's own model, excavator in the quarry | Taken out on the user's word (24 Dec, 11:09 to 11:23), backups kept |
| Kashimo's face, Sukuna's walk in, Kamo, Mai, Reggie, Mechamaru, Yuki | Reworked, own drawn effects for each: [[Drawn Effects (Ink)]] |

## 2. Characters
- **Sorcerer Killer:** the blade no longer rolls over after a stroke. New strokes for katana (5), dagger (4) and staff (4), damage and pace as before. The hotbar changes with the weapon. Keys Z, X, C.
- **Kagari:** fast, steps from one side to the other and stabs. Flash Step, Relentless Assault, Vanishing Counter, Falling Edge. Own dash. One phase only (user, 16:17). Real sword sounds. Her entrance: she picks up a head, throws it away, draws the sword from her back.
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

- Server in a fight with 4 to 6 clients on one PC: 60 beats a second in the city, 45 to 60 in the quarry. In some runs the server stood still once for 0.5 to 6 s in the first fight, in the last run (24 Dec, 16:28) not at all: 60 beats on both maps, slowest 21 ms. Server, four or more clients and the user's own game shared one PC, so this has to be looked at once on a live server.
- Effects: at most about 1,600 hidden parts are kept ready for each client. Nothing grows from round to round (3 rounds in a row).

## 4. Bugs and exploits
Fixed: [[Bugs]] #99, #101 to #124 and #129.

**A mistake of mine:** from about 11:45 to 14:30 on 24 December Kagari could not walk at all. A piece of her hair was anchored. Fixed the same afternoon.

Exploits: every remote was read through once more. Damage, cooldowns, rewards, classes and ranges are decided on the server, requests are limited and checked. No open hole found. That is a check by reading and by the tests of 13 December, not a promise.

Found, not touched (they belong to somebody else):
- `MoveController`: pressing a move that needs a target looks through the whole world for one, every time. And it lets you press moves while you are stunned (the server refuses them).
- `ShopUI` builds 8,503 screen objects at the start, `QuickMenus` 1,279. Building them when they are opened first would make joining faster.
- Phones: "1 FREE CRATE" covers the first two moves, the AURAS button stands where the thumb is.
- "DAILY EMOTES, coming soon" is still a sign in the lobby.

**Do all meshes, pictures and sounds load?** For the account that owns the place, yes: 2,578 of 2,578 meshes, 61 of 61 pictures, 151 of 151 sounds (checked on 24 December). That account did not upload all of them (the aura and fire meshes are from Godzill0102), so the owner's place may use them, as far as one can see that from Studio. Still to see once: a live server with somebody else.
The output is full of "No asset content representation found" during a round. That is harmless: Roblox packs the pictures of a surface into one by itself (`TexturePack`), does not find the pack and takes the single pictures.

## 5. Not finished, not tested
- A real phone, a live server, more than 6 players at once. Only the emulator and clients on one PC.
- How the new sounds sound. Claude can't listen.
- Saving in a live server (Studio has no access to the real save data).
- Buying anything with real Robux.
- Kagari's **Awakened Rush** (one knee, five crossing lines, then all of them open) belonged to the second phase. It is finished and tested, but nobody can use it now.
- Class spin with the smaller island: the film and the screen were looked at, a spin was not started (it would have changed the user's own save).

## 6. What would bring players back
Best first. Nothing of it is built, except the start of number 2.
1. **Rounds with fewer players** (one number, `Config.Match.MinPlayers`, 5 today). A new game often has three or four people on a server, and then nothing happens at all. Three would work: a boss against two survivors is already in the table in [[Boss Balance]] (they win about 14 % there, so their damage or his would need one more turn).
2. **A first round that explains itself** (small). The start is made: three lines lead a new player to a class, to the dummy and into the round ([[Options Card and Guide]]). Next: a few words when he enters his first round (who is the boss, what do I have to do), and a first practice boss for one player alone.
3. **Result screen with your own best** (small). Damage to the boss, seconds alive, saves, and "best so far". The numbers are already counted (`EncounterService`).
4. **Mastery for every class** (medium). Playing a class fills its own bar, ten steps, each with something to show: a title, a colour for the effects, a card. No stronger moves. Design has to be written and approved first.
5. **More for the losers and for helpers** (small). Gold for time alive and for hits that saved somebody, not only for winning.
6. **Weekly boss rule** (medium). One small twist per week, for example night with fog, or a boss who is faster but has less health. Uses the maps and bosses that exist.
7. **The boss picks his own entrance** (small). The one who becomes the boss feels chosen.
8. **Play with friends** (medium). A party that stays together through the rounds, and a small Gold bonus for the whole party.
9. **Three daily tasks** (medium). "Break the boss's wind-up twice". Short, done in two rounds, no punishment for a missed day.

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

## 8. Ready for the release? 73 of 100
| Part | Points | Why |
|---|---|---|
| Looks | 17 / 20 | Lobby, city, quarry, classes and bosses are of one piece. A "coming soon" sign, nobody has looked at everything on a phone |
| Playing | 16 / 20 | Whole rounds with 4 to 6 clients run without errors on both maps, from the spin to the lobby. Never tried with real people, balance without the second phase not calculated again |
| Speed | 13 / 20 | Clearly better numbers, but no phone was measured, and joining builds far too many screen objects at once |
| Safety | 15 / 20 | Server decides everything that matters. Saving and buying never tried live |
| First impression | 12 / 20 | Three lines lead new players in, sound and camera shake can be set. Two buttons in the way on phones, no practice for one person alone, five players needed for a round |

**What stands in the way most:**
1. **One look at a live server** with an account that has nothing to do with the game: does everything load ([[Bugs]] #85, #89)? The owner's account sees everything.
2. **Saving** in a live server, before the first person pays.
3. **Questionnaire of the experience:** paid random items: yes. Violence: the entrance of Kagari shows a cut-off head (no blood).
4. **Names, characters and voice lines from Jujutsu Kaisen, and the theme music.** The owners of the rights can have such a game or a sound taken down, or its income stopped. Claude is no lawyer. The more is sold, the more that matters.
5. One round with real people, one of them on a phone.

## For the friend
- **Grand Patron is out**: class, roll, screens, services. Backup `GrandPatron_20261224`.
- **Which boss belongs to which map:** `EventConfig.Boss.KitByMap`. The quarry is Kagari's, the city is Sukuna's.
- **Your spin is turned round** (the user said so, 24 Dec 16:17): first the maps with their boss, then the players. `EventSpinUI` v4, `EventService`, `BossBar`, `BossHUDController`, `MapList` (the picture with the excavator is out). Your versions: `ServerStorage.Backups.SpinAndPhases_20261224`.
- **No second phase**: `EventConfig.Boss.Phase2.On = false`. Your balance table was simulated with it, without it survivors win more often.
- **The excavator is out of the quarry** because the user said so. It should come out of your Blender file as well, or it is back with the next export. Backup `QuarryExcavator_20261224`.
- **Stuns:** see [[Only Bosses Stun]]. `StatusService` has `Slow`, `Drag` and `SteadyUntil` now.
- **`KagariDash`** lends her own numbers to `DashData` and `DashFX` while somebody plays her. Your files are unchanged.
- **Sorcerer Killer:** `ClassData.Classes.Kurogane.Weapons` and one block in `ClassData.KitFor`: the hotbar follows the weapon in his hand.
- Shared scripts with small changes of mine: StatusService, CombatService, YukiService, Config, Main, CasterKit, CombatController, MoveService, MovementController, SFX, AnimClips, AvatarService, Remotes, EventConfig, ClassData, InkKit, CastKit. The states before are in the version history of the place, the big ones also in `ServerStorage.Backups`.
- On phones: AURAS and "1 FREE CRATE" (see 4.).
- New: `Shared.Comfort.Still()`. Your effects that shake or flash can ask it instead of `GuiService.ReducedMotionEnabled` ([[Options Card and Guide]]).
