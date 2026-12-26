---
tags: [log]
---
# Changelog
Back to [[00 Start Here]] · see also [[Bugs]]

Newest first.

### 2026-12-25 (19:25): No more snap back, hits no longer break attacks. Place version 669, saved, not published yet (667 and 668 were saved by somebody else)
- **Snap back when casting while moving** (user: "i go backwards sometimes when the animation plays"): [[Bugs]] 153. The server no longer moves Sukuna's body to turn him, his own machine does. Measured with 0.1 s of simulated lag: Flame Arrow 0 studs back (was 7.3), World Cutting Slash 0 (was 7.1), Cleave 0.2.
- **Broken animations** (user: "the animations break sometimes"): [[Bugs]] 154. A hit now shakes the body and the punch or move goes on, for every class. A stun still breaks it off. Measured: a punch that is hit turns the arm 105 degrees (was 19) and keeps its step (19 studs/s, was 0).
- Sukuna's 4th punch and Dismantle still carry him backwards on purpose (backflips).
- Small edits in SukunaService, MoveController, RigAnimator, AnimClips. Backup: `ServerStorage.Backups.SnapFlinch_20261225`. Tested alone as Sukuna, no script errors. Not tested: real players, a phone.

### 2026-12-25 (16:22 and 16:26): Yuki is Rare, Ryu and Kashimo are Legendary. Place version 666, published about 16:31
- User: "put yuki in the rare section and kashimo a legendary", then "make ryu a legendary". `Shared.ClassData`: two rarities (Kashimo already was Legendary) and the `Order`, so the lists go by rarity.
- Normal / lucky spin now: Ryu and Kashimo 2.5 % / 10 % each, Yuki, Reggie and Mechamaru 5 % / 10 % each. Kamo, Mai and Choso as before. (Version 665 had only Yuki's change.)
- Checked in Studio: the sums are 100 in all four cases and the names fit in the chances list. Backup: `ServerStorage.Backups.YukiRare_20261225`.

### 2026-12-25 (15:54): Sukuna's new head, no wheel, bigger Flame Arrow. Place version 664, published 16:06
- **Head** (user: "this 103683435185589 head accessory also the head is just invisible now i just dont want the face on it"): Sukuna wears the hair and face accessory 103683435185589 on a plain round head without a face of its own. It is `SukunaHead` in `ServerStorage.SukunaCostume.Person`; the attribute `NoFace` keeps the Roblox face off. 110557698027868 was tried first and lies in the backup. [[Bugs]] 152.
- **No wheel above his head:** `WHEEL = false` in `RoleService` (true = it is back; HaloController stays).
- **Flame Arrow** (user: "Make the flame arrow aoe bigger and ragdoll also scale the vfx with it"): radius 38 (was 26), damage the same (38 in the middle, 13 at the rim). Whoever it hits is thrown outwards as a limp body for 1.2 s, then gets up (stunned 1.8 s in all). The pictures grow with the radius: `Radius / Drawn` in `SukunaData.Flame`. Small edits in the friend's files SukunaData, SukunaService, FugaFX.
- Tested alone in the city: 13 of 21 dummies stood in the blast, all 13 were ragdolled, the living ones stood up again, the killed ones stayed in one piece, no script errors. Not tested: other players being hit, sounds by ear.
- Backup: `ServerStorage.Backups.HeadWheelFlame_20261225`.

### 2026-12-25 (15:33): Stronger bosses, stuck with shift lock. Place version 661, published 15:46 (with 656 to 659, saved by somebody else between 13:52 and 14:11)
- **Boss health** (user: "make it a base of 35k hp and add 10k hp per surivor in the round"): 35,000 + 10,000 for each survivor at the start. The hits on him grow with it, so he lasts about 1.5 times as long as the old 20,000 did (`EventConfig.Boss.Tough`): [[Boss Balance]].
- **Boss punches** about 30 % up: Sukuna 12 / 12 / 14 / 23 (was 9 / 9 / 11 / 18), Kagari 10 / 10 / 12.5 / 23 (was 7.5 / 7.5 / 9.5 / 18).
- **Flame Arrow** cooldown 20 s (was 15). **Survivors** 90 health (was 100, `Config.Survivor`).
- **Stuck looking in one direction with shift lock:** [[Bugs]] 151, new module `Shared.Turning`. Small edits for it in the friend's files MoveController, DashController, SukunaService, KaiFX.
- Tested alone as Sukuna and as Kagari, dash and moves on top of each other. Not tested: the health of survivors and boss with other players in the round.
- **Sukuna's new look** (user: "make this the sukuna model 1737052530", then "7023951798 put this person into r6"): both numbers are players dressed as Sukuna. He wears the avatar of 7023951798 (head, hair with scarf, shirt, pants) on the plain blocky R6 body: `ServerStorage.SukunaCostume.Person`, `RoleService.wearPerson`. Take the folder `Person` out and the old Meguna costume is back. The wheel stays. Seen in the entrance and in the round.
- Backup: `ServerStorage.Backups.BossBuffTurn_20261225`.

### 2026-12-25 (noon): THE GAME IS PUBLIC. Place version 655
The user, 11:51: "do all of that for me i have another account you can test it on" (publish, make it public, test, advertise). Published 650, 651, 653, 654 and 655 between 11:56 and 12:53, **public since 13:00** (Creator Hub, Manage audience). Roblox shows it to age-checked players of 16 and older for now. Link: https://www.roblox.com/games/92799164919819/

- **The way into the class spin is a film again** (user, 12:01: "they should like emerge like flying in the air like how the old animation looked"; 12:19: "update that animation"; 12:43 about my first version: "**i dont like the weird flip or the superhero land**"). Now: he falls into the ground of the station, from above into the vortex, upside down a hand comes out of the black water, he shoots out turning round once, hangs in the air on his back with his arms open (from above), his legs sink, he floats down with one knee a little up, one foot touches the water, the other comes next to it, he stands. No flip, no fist on the ground. About 7 seconds, TAP HERE TO SKIP (or Space, A) runs it faster, with SKIP ANIMATION on it is the short way (2 s). Body: `Shared.BlenderFlight` (`Assets/Animation/v10/flight11.py`, the version with the flip is `flight10.py`), pictures and water: `Controllers.SpinFilm`, function `fly`.
- **Tested on Roblox's real servers** with the user's main account: start menu, lobby, shop, a code (100 to 400 Gold), group gift (+5 lucky spins), a class spin, AFK world in and out, **saving (Gold and spins were still there after leaving and joining twice)**, one round in the quarry as Kagari and one in the city as Sukuna with all their moves, results, back to the lobby. Developer console (F9): **no error and no warning**, on the player's side and on the server. The place itself takes about 580 MB of memory at the highest graphics.
- **Found there and fixed:** [[Bugs]] 146 to 150 (Roblox's player list over our top right corner, developer buttons without a click, FORCE START alone, the note button behind the slots).
- **FORCE START works with one player in the live game too** (`MatchService`, two lines). Such a round gives nothing: rewards need two players.
- **Small changes in the friend's files:** `RollUI` (new `RollUI.Skips()`), `RollController` (`Film.Enter(center, RollUI.Skips())`), `DevMap` and `AdminPanel` (place of their button: bottom left next to DEV). New script `StarterPlayerScripts.PlayerListKeeper`.
- Backups: `ServerStorage.Backups.SpinFlight_20261225` (before) and `SpinFlight2_20261225` (with the flip).
- **Not tested:** a round with real people, a real phone, somebody who is not in the group, a real purchase, the rejoin of the AFK world after 10 minutes.

### 2026-12-25 (morning): Game page, codes, rating, group. Place version 649, not published
The user, 10:31: "get the game fully ready for upload". He publishes himself.

- **Game page on the Creator Hub:** name "Cursed Throne: Jujutsu Showdown", the line "One boss against everyone", a description with the codes, genre Survival / 1 vs All (Roblox keeps it locked until 2027-01-24). **The thumbnail is the user's own picture** (`References/Media/thumbnail_2026-12-25.png`), on the home screen and on the game's page, approved by Roblox.
- **A round starts with 3 players** instead of 5 (`Shared.Config`, Match.MinPlayers; the user's choice). Only the Shibuya Incident still needs 5.
- **Codes** (user, 11:28), `ServerScriptService.PromoCodes`: **CHRISTMAS** = 1,000 Gold and 10 lucky spins (no last day), all the others 300 Gold and 5 class spins (CURSEDTHRONE keeps its title DAY ONE, FIRST500 its name color). Each tried in Studio: right amounts, the second time refused, small letters work. They stand in the description of the game page.
- **The second style slot costs 5,000 Gold** instead of 10,000 (`Config.Roll.SlotPrice`).
- **Does anybody get a gamepass for free?** (user, 11:29: "i think i noticed something with the slots"). No. Roblox counts whoever MADE a pass as its owner: solace made the fourth slot, Godzill0102 the other 14, so each of them has exactly those. Two strangers own none of the 15. Played as somebody without passes: slots 2 to 4 closed (also when the message is sent by hand), all 22 pass cosmetics and emotes refused, own title and vault refused. With only the third slot bought, the fourth stays closed. SKIP ANIMATION at the roll station is free for everybody on purpose, the pass Skip Animation is for aura crates (it says so).
- **Rating form** (Creator Hub, Publish settings, Content rating): **sent on 2026-12-25, 11:51** (the user listened: no voice line swears). Roblox shows Moderate right away, the ratings of the countries are pending and come by themselves; players see them from early 2027 on. It says: fighting between characters, cartoon look, some drawn blood, a little scary, one cut-off head (Kagari's entrance), one slot machine picture, random items for Robux, Roblox chat. No alcohol, drugs, swearing, sexual content. Result: Roblox **Moderate**, USA Teen, Europe 16, rest of the world 16, Brazil 14 (18 with random items), Korea 12, Indonesia and Taiwan 18.
- **No alcohol in the game any more.** Roblox counts pictures of it, and alcohol means adults only. The straw casks at the storehouse are rice bales now (`Lobby.Kura.Visual.Fabric`, source `Assets/ReggieStar/KuraBales.glb`, asset 127863403412575, the casks lie in `ServerStorage.Backups.KuraCasks_20261225`). Signs in the city: pub to diner (定食屋), BAR9 to SOBA, CLUB to CUBE, mahjong to shogi (将棋). Same picture, only these five signs drawn new: fronts 82518835706369 (light 75638499994333), signs 117606063904293 (light 118612162115274). The old ones: 132908767761007, 117367013466849, 82663062063706, 98235765311370. Seen in my own renderer and compared pixel by pixel, not yet looked at in the running game.
- **For the friend:** the aura **Jackpot** shows a slot machine with 777 and coins. Nobody can play it, so it is allowed, but Roblox calls it "unplayable gambling content", and it alone makes the game Moderate instead of Mild. The user (11:10): "it just is for looks", so it stays. Without the machine, the sevens and the coins the game would be Mild, with everything else unchanged.
- **The game belongs to the group Cursed Throne Studios** (153713584) since 11:41. The first try in the night failed, this one took under two minutes, with everybody out of Studio. Same place, same number, nothing lost. It can't be moved again for 30 days.
- **Who gets the money:** Roblox names the owner of the game as the seller of all 15 gamepasses, no matter who clicked "create": before the move solace, since the move the group (all 15 checked, all on sale). It lands in the group's funds, and only the owner can pay it out. Roblox still blocks payouts for the new group.
- **Sounds after the move:** the five private sounds (Theme Loop, EmberCues, DISMANTLE by solace, WorldCutSFX and FlameArrowSFX by Godzill0102) have their permission for the game, so players hear them. Pictures and meshes are open for every game (Asset Privacy is off in solace's account). A round in the city after the move: the boss has all his clothes, no error.
- **One round tested alone, muted:** menu, group window, "WAITING FOR PLAYERS 1/3", the codes (each only once), a forced round in the quarry, back to the lobby. No script error.
- **Not tested:** saving in a live server, a real purchase, a round with real people, a real phone, somebody who is not in the group, the real rejoin of the AFK world.

### 2026-12-25 (night): Lobby without fights, Kamo's bow, Kashimo's staff, AFK world. Place versions 634 to 642, not published
- **Lobby:** the training dummy is gone (`ServerStorage.Backups.TrainingDummy_20261225`) and nobody can fight or hold a weapon outside a round (`Services.FightGate`). Developers can while NO COOLDOWNS is on.
- **Kamo's bow** lies level beside him while he runs (Bugs #143).
- **Kashimo's staff after the user's picture:** long, plain, red-brown lacquer, black bound ends, brass rings and balls. `ReplicatedStorage.KashimoAssets` (Staff, and StaffHot = the same all in light), source `Assets/ReggieStar/kashimo_staff2.glb`, asset 86588651657553. On his back, and in his hand for Nyoi Rush and Lightning Rod. The first one with claws lies in `ServerStorage.Backups.KashimoAssets_LightningStaff_20261225`.
- **AFK world:** walking through either gate is enough. After `Afk.Rejoin` = 10 minutes a player is sent into the game again and put straight back there, without the start menu. This real rejoin only happens in a live server: in Studio only the arriving half could be tested.
- **The game goes to the group Cursed Throne Studios:** accepted, Roblox was still working on it.
- For the friend, changed in your files: `AfkService`, `AfkController`, `Shared.Afk`, `DailyEmoteController`, `ShrineMenu`, `KamoBow`. Test switch in Studio: attribute `DbgAfkJoin` on ReplicatedStorage = arrive as after a rejoin.
- **Join the group, get 5 lucky spins:** the window comes right after PLAY (`Controllers.GroupInvite`, `OfferUI.Group`); the server checks the group and gives them once per player (`Services.GroupReward`, numbers in `Shared.GroupOffer`). Members get them without the window; in Studio developers always see it. Not tested: somebody who is not in the group yet.

### 2026-12-24 (21:22 to midnight): The order for the release. Place versions 595 to 629, not published
The user, 21:22 and 21:27, in two long messages. Everything in them is in the place, and since 23:55 everything that is sold exists on Roblox, too.

- **[[Sorcerer Killer - Weapons|Sorcerer Killer]] fights with his body** when he holds nothing: Rushdown, Falling Axe, Blind Side, Breaker. He does about twice the damage of the other classes with every key, on purpose ("since hes a paid character").
- **Pistol with a weapon in his hand:** he tosses the weapon to the other hand, the creature spits the pistol out, he catches it out of the air and shoots.
- **Staff:** the first rod is in his hand, the other two hang from it with real weight and drag behind him like the sword. The fourth stroke swings one arm, not two.
- **[[Kagari]]:** all her effects are white and black. Her sword is half as long again (0.54 to 0.80 of its first size), she holds it like the Sorcerer Killer, and she walks differently in her entrance.
- **[[Boss Balance]], big update:** the boss hits harder, a full team needs longer for him, nearly every ability of the classes has about a third more cooldown. A boss can't be pushed around or slowed for long any more, however many people hit him.
- **Developers are only sDhfas and Godzill0102**, also in Studio. **[[Admin Panel]]**: type a username, give him everything or the DEV menus, take it back.
- **[[Style Slots and Lucky Spins]]:** four slots (free, 10,000 Gold, 150 Robux, 250 Robux), a SPINS page in the shop, windows that come up when Gold or lucky spins are missing, the first-buy deal with its countdown, 10 spins in the First Seal bundle.
- **[[Leaderboards and Champions]]:** MOST WINS and ROUNDS SURVIVED count now, the top 3 of all three boards stand in front of them with their avatars. **The No. 1 donator has the Sorcerer Killer for as long as he is No. 1**, the sign over the donation box says so.
- **[[Phone Layout]]:** double tap to hit, pushing the stick all the way runs, everything that is not the fight is behind one button.
- **[[Map Check 2026-12-24]]:** lobby and city checked and repaired, the quarry only looked at.
- **Tested** alone in one muted window: every new move by damage, gold window, lucky spin and its deal, slots, admin panel, champions, the No. 1 donator, a phone (simulated Galaxy A06) and a tablet, a round in the city, and a walk over stairs, curbs and through the wrecks. What a boss gets of shoves and slows was measured too. No script error.
- **Not tested:** a purchase with real Robux, saving (Studio has no access to the saves), a round with real people, a real phone, how it sounds.
- **On Roblox since 23:55** (user, 23:48: "create them 3rd slot will be 150 robux and the 4th will be 250 robux gamepasses"): **1 Lucky Spin** (49, product 3751812741), **5 Lucky Spins** (199, 3751812884), **Fourth Style Slot** (250, gamepass 2133093050), the third slot from 199 to **150** (2132288094). Each has its own pixel icon (`Assets/VFX/Flame/shop_art/store/`). The first lucky spin was tried out with made-up receipts: 5 the first time, 1 the second time, the same receipt twice counts once.
- **All 15 gamepasses have an icon and a description** (user, 23:48). New texts: both slots, Technique Vault (it switches the styles in the slots now), King's Candidate (the boss is not always Sukuna any more), Auto Roll, Skip Animation, First Seal bundle (+10 spins).
- **Noritoshi Kamo hits harder** (user, 23:52: "is everyone balanced also?"): he did a little over half of what the others do. Arrows 6 6 7 13 to 9 9 11 19, Piercing Blood 26 to 34, Blood Edge 8 to 11 per blade, Crimson Snare 10 to 16. Table of all classes in [[Boss Balance]].
- **Somebody else worked in the same place this evening:** an animation audit (`Shared.Feet`, two spots in `RigAnimator`), a first style for somebody who has never rolled (`MatchService`, `ClassService.First`), the AFK world and the daily emotes. Nothing of that was changed or overwritten.
- **For the friend, small edits in your files:** `DonationService` (`First()`, `Top()`), `ShopService` (lucky products, the deal, NeedGold), `AuraCrateService` (Gold window, `Everything(player)`), `ClassService` (four slots, `Granted`, `IsOwner`, `Refresh`), `RollService`, `RollUI`, `RollController`, `ShopUI`, `ShopUI.Store`, `ShopController`, `AuraUI`, `AuraController`, `DashController` (where its button is on a phone), `DevMap`, `Shop.Catalog`. Bushes of yours that stood in the stream are on the bank now (`Workspace.Shrubs.Garden`).

### 2026-12-24 (16:47 to 21:05) — Evening order: the Sorcerer Killer and Kagari. Place versions 583 to 594, not published
The user, 16:47, in one long message. Everything in it is in the place. Backup of all scripts as they were: `ServerStorage.Backups.EveningOrder_20261224`.

- **The names have a script of their own: `ReplicatedStorage.CHANGE_NAMES_HERE`** (Kagari, Katana, Staff, Dagger). Write between the quotation marks, save, done. A typing mistake in there does not break the game, then the old names stay. Everything else is still in `Shared.CharacterNames`.
- **[[Kagari]]** stands, walks and runs like the Sorcerer Killer ("should share most animations"). Her left arm was stuck to a sheath that is on her back now, that is over. All her clips are new from Blender and end in his stance.
- **Her entrance is new:** she walks up with the head in her hand, stops, looks at it, tosses it to the side, then her hand goes over the shoulder, the blade slides out of the sheath on her back, one cut, the point at the camera.
- **[[Sorcerer Killer - Weapons]], one weapon at a time:** he puts it away before another one comes out, the creature swallows it and digests it (one sees it in its belly, it sleeps over it and burps). Ask for another weapon meanwhile and it comes by itself.
- **The staff comes out in three pieces**, one pull for each rod. Then he brings the loose rods round to his front with the wrist, and his left hand takes the last one out of the air. It goes back in in three gulps. It is a real rope now that does not go through him.
- **Nothing goes through him any more** when a weapon comes out or goes in. Measured in the game picture by picture (numbers in the note).
- **Flash step** when he has stood still for a while: he goes down and gathers himself, is torn into level strokes, and is somewhere else. No purple copies, nothing breaks on the floor. **His dash is the same thing**, like Kagari's: 24 studs ahead, 18 back, 19 to the sides, every 2.2 s, no damage.
- **The last stroke with the dagger** goes into the throat. Damage and moment as before (14).
- **Late sounds:** a sound needed 0.35 to 0.43 s before it really started, now 0.02 to 0.04 s (30 of them measured, [[Bugs]] #130). His whooshes were moved so that one hears them with the cut.
- **Picture of the Sorcerer Killer:** a pixel dagger on its chain (18 x 18) on his card in the DEV list.
- **Tested:** alone, in one muted window: every weapon out and in with the clipping meter, asking for another one, changing one's mind, the pistol with a weapon in his hand, all 13 abilities and all strokes by damage (as before), both dashes, also from the side of somebody who watches (a second body that gets the same messages), the entrance, one whole round in the quarry. No error in the output.
- **Not tested:** a round with real other players on it (needs more windows, ask first), a phone, a live server. The sounds were measured, not heard.
- **Left as it is:** in some strokes and abilities with the staff the end of the first rod still goes into his chest for a few pictures (up to 0.4 studs in Threefold Crush, Rattling Storm and Full Extension). The order was about taking out and putting away.
- **For the friend:** `CombatController` starts the swing sound of a stroke with a weapon 0.10 s before the hit instead of 0.08 s and plays `kuro_swing` for the staff. `SFX` keeps every sound loaded (folder `SoundService.SFXBank`, only on the client). `KagariDash` is gone, `Shared.FlashDash` lends numbers to `DashData` for both of them. Your files are unchanged.

### 2026-12-24 (01:51 to the afternoon) — The big overhaul before the release. Place versions 493 to 582, not published
Full report with all numbers: [[Night Report 2026-12-24]]. Copies of the place on sDhfas's PC: `Claude outputs/Place backups/`.

- **Sorcerer Killer** (user, 14:21: "he like flips his blade ... doesnt have 3 special abilities per weapon"): the flip is gone, new strokes for katana, dagger and staff, three abilities for each weapon, the hotbar changes with the weapon, keys Z, X, C, real blade sounds. [[Sorcerer Killer - Weapons]].
- **New boss: [[Kagari]]** on the quarry map. First version in the night, then changed on the user's word: catalog head and clothes, faster, flash steps and stabs, own dash, real sword sounds, a new entrance.
- **The spin draws the map first, and the map decides the boss** (user, 16:17): city = Sukuna, quarry = Kagari, then who plays the boss. [[Boss and Map Reel]].
- **No boss has a second phase any more** (user, 16:17): `EventConfig.Boss.Phase2.On = false`. [[Boss Health Bar]].
- **Taken out on the user's word:** the fist fighter Iwao, our own model of Kagari, gloves and belts, the excavator in the quarry. All in `ServerStorage.Backups`.
- **Lobby, second pass:** all houses rebuilt as fewer, closed meshes (no more looking through from below or behind), new shut front gate, the pit and the floating wall end beside it are closed, hidden trees out, the camera stays out of walls (`CameraWalls`). Draw calls at the spawn 552 -> 434.
- **Grand Patron is out** of the game (class, roll, screens, services). Kurogane is shown as **Sorcerer Killer** (only the shown name).
- **Kashimo's face:** no cone any more, an open mouth of lightning inside his face. **Sukuna walks in** with a new clip, his own way and four camera shots.
- **Kamo, Mai, Reggie Star, Mechamaru, Yuki** reworked: new bow and guns, own gear and goods, new clips, every effect drawn new in the class's own style ([[Drawn Effects (Ink)]]). Damage and timing as before, except Mai (below).
- **Balance, Mai:** assault rifle 3 -> 2.5 a round, rocket 70 -> 52 (splash 25 -> 18), cooldowns of sniper 35 -> 30 s and rocket 40 -> 34 s.
- **Only bosses stun** (user, 09:48): [[Only Bosses Stun]].
- **New for players:** an options card at the music button (music, effects, camera shake, kept in the save), a guide in three lines for people who have never played a round, whoever falls out of the city is put back: [[Options Card and Guide]].
- **Checked:** all 2,578 meshes, 61 pictures and 151 sounds load for the owner of the place.
- **Fixed on the way:** [[Bugs]] #99, #101 to #124 and #129.
- **Tested:** rounds with 3 to 6 clients on one PC, all classes, both maps, one player leaves, one dies, boss beaten, boss leaves. Every error that turned up is fixed.
- **Not tested:** a real phone, a live server, real people, more than 6 players, how the new sounds sound.
- **For the friend:** [[Night Report 2026-12-24#For the friend]].

### 2026-12-24 (00:59) — A second map: the quarry. Place version 509, not published
- **What** (user: "follow this prompt for a SECOND map dont replace the old one"): a stone quarry from his four pictures, with three levels to fight on, a cave under a huge overhang where the boss walks out, a fallen stone beam as a bridge, crane, digger, hut, forest and hills. Full note: [[Quarry Map]].
- **Rounds draw their map now:** city or quarry, never the same one more than twice in a row. The Shibuya Incident is always the city. Developers choose with the button **MAP** under FORCE START.
- **The city is unchanged.** Played a round there afterwards: same night, same entrance.
- **For the friend:** two lines in `MatchService`, one in `Main`, one in `Client`. The scripts from before are in `ServerStorage.Backups.BeforeQuarry_20261224`. The city was the pattern for spawn points, invisible edge and folders, and the rules in [[Performance]] were followed.
- **`.gitignore`:** the upload files of the map (about 190 MB) stay on Ac3sz's PC.
- **Checked** in playtests: entrance, three of the four boss moves with their warning marks on the new ground, every way up with the real character, camera with the back to a wall, end of the round, light in the lobby afterwards. Whoever falls under the ground is put back where he last stood.
- **Not checked:** several players, a phone, Cleave on a real target.

### 2026-12-23 (19:37) — Donation box smaller and back on the pad, the lucky cat is out. Place version 467, not published
- **What** (user: "scale the crate down a little and remove the cat entirely"): the box with the dagger is 85% of its size and stands on the donate pad again, under the DONATE sign.
- **For the friend:** the gold lucky cat is not in the lobby any more. Its red and dark parts and its collider went to `ServerStorage.Backups.LuckyCat_20261223`, together with the old gold mesh of the pads. The gold rings and the loose coins are still there, in a new mesh without the cat. **If you export the pads again, leave the cat out**, or it stands inside the box.
- **Checked** in a playtest: E opens the donation window, the new mesh loads.

### 2026-12-23 (19:32) — Donation box: the user's own dagger with its chain. Place version 466, not published
- **What** (user: "i made my own model replace yours with this one and have it stuck in the box", then "tone the size down it should just be inside the box ... it should have the size of a dagger"): his `ChainTanto.blend` is in the game, dagger size, stuck in the lid, the chain hangs over the front edge. Full note: [[Donation Box]].
- **For the friend:** your lucky cat and the box stood in the same place on the donate pad. The cat stayed, the box stands right beside it now, in front of the pillar between the boards. If you change the pads again, please leave `Lobby.DonationBox` where it is or move it as a whole.
- The picture of the six donation products shows the box without a blade now.
- Coins land on the ground wherever the box stands (`DonateController`).
- **Checked** in a playtest: all meshes load, E opens the window, a donation goes on the new board, nothing touches the box.

### 2026-12-23 (18:18) — Donation box and a working TOP DONATORS board. Place version 459, not published
- **What** (user: "create a fully functional donation box ... make tyhe leaderboard work"): the small stand under the DONATE sign is a big shrine offering box now, with a cursed blade driven through it. Press E, pick an amount, done. Full note: [[Donation Box]].
- **The blade is our own design**, not the one from the anime. It stays that way.
- **Six new products on Roblox:** 10 / 50 / 100 / 500 / 1,000 / 5,000 Robux. They can't be deleted any more, only taken off sale.
- **The board** shows the ten biggest donators of all servers with face, name and total.
- **For the friend, two things in the lobby were moved:** the DONATE sign hangs higher (it covered the board), and the cherry tree `SakuraWeepingB` behind the board stands 8.5 studs further back, one of its branches hung through the board over the names.
- **Tested** in Studio with two free test donations. Not tested: real Robux and a live server.

### 2026-12-23 (18:01) — Cash is called Gold. Place version 454, not published
- **What** (user: "rename it to gold"): every text a player can read. Shop, locker, aura crates, roll station, results after a round, messages, the prizes on the lobby wheel.
- **On Roblox too:** the six packs are called 500 Gold to 35,000 Gold, the descriptions of three bundles and two gamepasses say Gold. Prices and ids are the same.
- **Not renamed on purpose:** the name in the scripts and in the saves (`Cash`). Changing it there would take everybody's money away.
- In `PromoCodes` you write `Gold = 500` now, the old way still works.
- **Checked** in Studio: no "Cash" and no $ left on any screen, codes pay out, a crate was bought with Gold.

### 2026-12-23 (17:57) — Shop checkup, crates for Cash, Cash in every round. Place version 452, not published
- **Checkup** (user: "make sure all the gamepasses are functional ... if a regular player decided to join they could purchase them"), done as a player who is no developer:
    - All 12 gamepasses, 6 Cash packs and 5 bundles are for sale at the right price. Roblox's purchase window opened for each of the 12 passes, the Special Grade License was bought through it (free test purchase).
    - Every pass does what it says: 2x Luck measured with 14,000 real spins (Rare 15.8 -> 30.1%, Legendary 5 -> 9.7%), 4 finishers, 4 emotes, 6 name colors, 6 cards, own title, class switch, auto roll, daily Cash, double chance to be Sukuna, 2x Cash. Without the pass nothing of it works, and it is gone again if somebody gets his money back.
- **Found and fixed:** on phones and small windows nobody could close the shop, the aura page or the roll station ([[Bugs]] #100).
- **Safer:** if Roblox confirms a gamepass late, the player gets it by himself within ten minutes instead of after rejoining.
- **Aura crates cost Cash too** (user, 17:50: "make the grates cost gold while also leaving the robux purchase option ... somewhat grinsd for them but not a lot"): 1,000 / 2,000 / 3,500 / 6,500. Two buttons on every crate, the balance at the top right.
- **Every round pays Cash now**, or there would be nothing to grind: a won round about 200 to 350, a lost one about 100. Spins, XP and titles still only come from the Shibuya Incident. Switch: `EventConfig.Rewards.NormalCash` (0 = like before).
- Backup of the touched scripts: `ServerStorage.Backups.BeforeCrateCash_20261223`.

### 2026-12-23 (16:16) — The shop: 12 gamepasses, 6 Cash packs, 5 release bundles, promo codes. Place version 439, not published
- **What** (user's prompt "Complete Premium Shop, Gamepasses, Release Bundles & Code Redemption System"): the old shop screen was a picture, its buttons did nothing. It is a real shop now. Full note with all prices, ids and how to change things: [[Shop System]].
- **Changed on his word** (15:07): the footsteps went out ("something less clutterlike"), **Calling Card** came in. Six Cash packs instead of five, five bundles instead of three (the two new ones hold spins, crates and a title), two 2x luck passes.
- **All 23 products are on Roblox** with his prices and drawn pictures. They can't be deleted any more, only taken off sale. The Robux go to inthecenterofsolace, like the crates.
- **New things players see:** titles and moving name colors over the head and in chat, 6 finishers when you take somebody down, 9 calling cards on the defeat screen, 8 emotes on a wheel (B), a locker to try and wear everything, class switch in the lobby (V, gamepass), auto roll at the roll station (gamepass). Everything is looks only, except 2x Cash, 2x luck, the double chance to be Sukuna and the daily Cash.
- **Promo codes** at the very bottom of the shop. The list is one file on the server, `ServerScriptService.PromoCodes`: one line per code.
- **The titles that were won in the Shibuya Incident** (Sukuna Slayer, King of Curses, Black Flash) could not be seen anywhere before. They can be worn now.
- **Roll station:** every class shows its own chance, not only the rarity. Roblox wants that for everything that can be paid with Robux.
- **Money:** normal rounds still pay no Cash, only the Shibuya Incident does (his phase 8 text). One switch changes it: `EventConfig.Rewards.PayInNormalRounds`.
- **Also fixed:** signs in the lobby that lost the pixel font ([[Bugs]] #98).
- **Tested:** see [[Shop System]]. Two test purchases went through Roblox's own window (500 Cash and Throne of Curses, free in Studio), everything arrived. **Not tested:** real Robux, a live server, a real phone, how the sounds sound.
- Backup of the touched scripts: `ServerStorage.Backups.BeforeShop_20261223`.

### 2026-12-23 (14:14) — G turns the auras on again. Place version 420, not published
- **What was wrong** (user: "when i click G now the auras dont activate as they should"): the G key was stored in the player's `PlayerGui`. Roblox empties that every time a character spawns, so the key was deleted at every round start, round end and death, often already in the lobby ([[Bugs]] #97). It was like that since the first version of the auras (390), not because of today's changes.
- **Why nobody noticed:** the earlier tests turned auras on with a test tool, not with the key. The sign AURA READY, the round picture beside the bar and the dev menu don't need the key, they always worked.
- **Fix:** the key lives in `PlayerScripts` now, one line in `AuraController`. Nothing else changed.
- **Tested with the real G key:** all 20 auras, after dying, after a whole round, while sprinting, and the way of a new player (open the free crate, equip, G). Three clients, two rounds in a row (there a script pressed the same key binding): nothing below 100%, on at 100%, nothing for the boss, everybody sees it. Clicking the sign and the picture works too.
- Backup: `ServerStorage.Backups.BeforeAuraKey_20261223`.

### 2026-12-23 (13:52) — Mahoraga's aura without the sword, Yuta's G with his own hands. Place version 417, not published
- **Mahoraga (Adaptation)** (user: "remove the sword in mahoragas aura because it feels unecessary"): only the wheel over the head and the wheel of light behind him are left.
- **Yuta (Queen of Curses)** (user: "instead of having biggers hands come down to hug him use the ones in the aura already have them enlarge for the g animation than shrink back"): no second pair of hands. The two on his shoulders grow to almost twice their size in 0.3 s, hold him, and are back to normal after 1.5 s. Their fingertips stay on his shoulders the whole time, so they never cover his face.
- **Tested** in the lobby: always exactly two hands, from the front and from the own camera. Backup: `ServerStorage.Backups.BeforeAuraHands_20261223`.

### 2026-12-23 (13:46) — Auras are decoration only, "boss" instead of "Sukuna", Yuta's aura without halos. Place version 416, not published
- **Why** (user): "i like the auras design but one thing i would like changed is that the auras dont affect gameplay so for example rikas arms shoudnt punch ... go over every aura and make sure none of them are like that ... i want the actual effects to be just cosmetic". The bonuses stay as they are.
- **Nothing reacts to your attacks any more**, in all 20. Before, an aura knew about every swing and every hit. Now `Shared.AuraFX` doesn't tell it.
- **What used to fight and doesn't now:** Rika's hands (Queen of Curses), the stone fists, the biting dogs (Ten Shadows), the pistols that aimed and kicked back (Construction, now crossed behind the back), the sword that was drawn (Simple Domain), the star on the punching fist (Black Flash), the gold trails on the arms (Ratio), the afterimages that punched as well (24 Frames, gone while you attack), claps, hands, crows, insects, orbs, cuts and the wheel that answered to a hit.
- **Nothing is drawn on the boss any more.** The measuring line (Ratio) and the lightning (Black Flash) on him are gone. The critical hit and the Black Flash chance still work.
- **G is a show round your own body:** fists and claps meet over your head instead of in front of you, no sword stroke, cuts, wave, lava and insects stay close to you.
- **Your own view stays free** ([[Bugs]] #96): the big shrine and the slot machine stand beside you on your own screen, for everybody else behind you as before.
- **Words:** "Damage to boss", "Damage taken from boss", "Damage while boss is above 60% HP" and so on.
- **Yuta's aura** (user: "instead of the halos just give him a small ring around his neck so it doesnt feel to cluttered"): both crowns and the big ring behind the head are gone, also from the G moment. Rika's ring hangs on a thin chain round the neck. Fewer floating cubes, and the big hands of G no longer close in front of the face. New mesh file `AuraFx9`.
- **Tested:** all 20 looked at (worn, on, G, from the front and from the own camera), measured while punching, and a real round with three clients. Backup: `ServerStorage.Backups.BeforeAuraCosmetic_20261223`.

### 2026-12-23 (13:05) — Aura crates on sale, one free crate for everybody, dev menu. Place version 410, not published
- **Prices** (user): Zenin Clan 80, Grade 1 Sorcerers 150, Disaster Curses 240, Special Grade 400 Robux. Four Developer Products instead of gamepasses, because a gamepass can be bought only once. Ids: [[Aura System]].
- **Free crate** (user: "Every player should get 1 free tier 1 crate"): one Zenin crate per account, also for players who were here before. The lobby shows 1 FREE CRATE until it is opened.
- **Dev menu** (user: "a button that opens up to a panel of every aura and lets us look at them"): DEV: AURAS in the lobby, only for the two developers. Look at all 20 auras from every side, put them on, put crates into the inventory.
- **New developer:** Godzill0102 is in `Config.Dev.UserIds` now, next to inthecenterofsolace. He is a developer in the published game too.
- **Also fixed:** a dark ghost of every message stayed on the aura screens ([[Bugs]] #95). Messages have their own box at the top right now.
- **Tested** with three clients (free crate once, old saves, normal players can't use the dev menu, every product gives its own crate) and one test purchase through the real Roblox window in Studio, which costs nothing. **Not tested:** real Robux, a live server, a phone.
- Backup of the touched scripts: `ServerStorage.Backups.BeforeAuraDev_20261223`.

### 2026-12-23 (night) — Four new classes, a night of optimization, Flame Arrow with a moving body. Place version 403, not published
- **Four new classes** (user, 00:47): **Ryu Ishigori, Hajime Kashimo, Choso, Mechamaru.** 16 moves and four M1 combos of their own, 34 new body clips made in Blender, retro block effects, everything decided by the server, in the class roll. Full note with all numbers: [[Four New Classes]].
- **Class roll:** the odds of the rarities did not change. The new ones share their rarity, so Mai, Reggie and Yuki come out less often than before.
- **Flame Arrow, third body** (user, 00:02: "He still looks very stiff in that animation"): hips, chest, head and arms start one after the other now, he sinks and rises with the ball, 7.2 s instead of 6.1. See-through fire, the look he liked. Clip: `References/Media/Flame Arrow 3 flowing body.mp4`. See [[Flame Arrow]].
- **Optimization** (user's "Master prompt: autonomous optimization"): an error in a round no longer stops the server for good, limits on all messages from players, Sukuna's wheel costs the server nothing any more, leaks closed, fallen players are not counted as alive any more. Everything with numbers: `optimization/final-report.md`.
- **Also fixed:** effects of all characters piled up while a player's window was minimized ([[Bugs]] #91).
- **Tested** with simulated players: 48 of 48 checks with the old classes before the new ones came in, then 42 of 43 with the four new ones and 46 of 48 with the old ones again. The three misses all come from the PC's screen being off (nothing gets drawn then), not from the game. **Never seen in Roblox:** Mechamaru's effects and the punches of the four new classes, only in a preview outside Roblox.
- **Backups:** version 377 before everything, 384 after the optimization and before the new classes, 401 before the last change to the punches.
- **Ready, not in the game:** Dismantle, Cleave, the lunge, Sukuna's and Yuki's M1s and the get-up with legs that no longer slide up into the body ([[Bugs]] #88). Film: `References/Media/Legs before and after.mp4`. Also the four fighting stances ([[Four New Classes]]). Both wait for the user's yes.

### 2026-12-23 (00:30) — Aura system: 20 auras, 4 crates, meter, G. Place version 390, not published
- **What** (user's prompt "Complete aura, crate & awakening system"): sorcerers wear an aura, fill a meter by hurting Sukuna, and G turns the aura on for 15 s. Full note: [[Aura System]].
- **Changed on the way** (user): "drop the g moves i just wabted g to be how you use the aura". So no G attacks.
- **Looks:** 20 different ones, 174 own drawn meshes. First version looked too thin in the game (only small flames at the legs), so each aura got its own energy round the whole body. It is always drawn behind the body and never covers it.
- **Crates:** shop with all chances, inventory, opening with a reel like the class roll, collection with live preview. **Not on sale yet:** the four Robux products and their prices are the user's decision.
- **New for the whole game:** `PurchaseService` handles all Robux receipts, `DamageService.AddModifier`.
- **Tested** with three clients in a real round (38 checks passed), plus saving and simulated purchases. **Not tested:** phone, live server, real Robux, a listen.
- **Version 390 also holds what else was open in the shared session:** the unfinished Flame Arrow wind-up (it was "not saved" until now, it still waits for the user's pick) and the start of the new class Ryu Ishigori. Nothing of that was changed.
- Backup of the touched scripts: `ServerStorage.Backups.BeforeAura_20261222`.

### 2026-12-22 (22:50) — Second look at the eight training videos (Library)
- Same eight videos as in the entry "Library from eight training videos", this time only what was missing: body animation, how the shapes are built, how fast they grow and die, Blender or Roblox. Five new picture sheets (`ref2_...`).
- Where it is: "Second look" under every video in [[REFERENCE_BREAKDOWNS]] plus the building plan at the end, principles 12 to 17 and five timing rows in [[ANIMATION_PRINCIPLES]], the growth table in [[VFX_PRINCIPLES]], six new lines in the two checklists.
- Small correction: the Comet slash lives 1.1 to 1.3 s, not exactly 1 s.
- Nothing in the game was changed.
### 2026-12-22 (23:45) — Flame Arrow: slow new wind-up with a giant ball, two looks. NOT SAVED, waiting for the user's pick
- **Why** (user, with three clips): "copy the hand movements", "make him form the arrow in his hands and then release it", "slow and mythotical like hes forming up a giant ball of death aimed at his greatest enemy", "make sure he also is balanced", "the legs are looking goofy they are like clipping within the body", "a weird little leprecaun dance" (now Rule 21).
- **Animation:** 6.1 s until he lets go (was 2.1 s). Fist, ribbon of fire, the other arm goes up, one step, the palm comes down on the fire, a giant ball grows between his palms and pushes them apart, he crushes it to a point, pulls it into a rope, the rope becomes the arrow, he aims, he lets go. Feet planted from 1.4 s on.
- **Measured:** legs at most 0.14 studs inside the body during the move (was 0.71), weight always at least 0.26 studs inside his feet, 2.6 changes of direction a second (was 11.8).
- **Two looks to choose from**, clips in `References/Media/`: `Flame Arrow 1 lava fire.mp4` (fire as it was) and `Flame Arrow 2 see-through fire.mp4` (thin fire with a white-hot heart, the arrow of light from his photo, fire swirling on the floor). One switch: `KaiData.Flame.Look`.
- **Caption "Fuga"** looks like the World Cutting Slash chant now, beside his head.
- **New drawings:** ball, arrow of light, floor swirl (`MoveFX.Fire.Orb / Bolt / Swirl`), made with the same brushes as the other fire.
- **Not touched:** `FugaFX`, `SukunaFX`, `SukunaService`, `SukunaData`, `MoveController`. Damage, range and cooldown are the same. Full note: [[Flame Arrow]].
- **Not tested yet:** a stun in the middle, 1.4x size, a second player. With 6 seconds he is easier to interrupt. **Not saved, not published.** Going back: place version 364, or `KaiData.Flame.New = false`.

### 2026-12-22 (evening) — Sukuna's cuts: Dismantle, Cleave, ragdolls, last M1, place version 364
- **Why** (user, with the clip "These cuts"): last M1 a cut instead of a kick, slash effects as good as Flame Arrow, a longer Dismantle with more cuts and backflips "like hes having fun", Cleave with "more life and malice", thrown bodies as ragdolls. Full note: [[Sukuna Cuts]].
- **Dismantle:** 8 small cuts (3 damage each) and one huge one (14) = 38. Was 12. Cooldown 8 s, was 5. He aims with the mouse the whole time, two backflips carry him back.
- **Cleave:** same damage (8 x 3 + 10), cooldown 9 s. The arm comes up like an uppercut and takes the throat, he looks at them, cuts, tosses them aside.
- **Ragdoll** for the one he throws: falls and rolls for 1.35 s, then picks himself up.
- **Last M1:** a cut that reaches 30 studs, damage and stun unchanged (18). First a spin with a backhand cut, then on the user's wish a **backflipping slash**.
- **M1 combos v7 of Sukuna and Yuki** are in the game too ("Add those m1s to the game").
- **User's notes on the way, all done:** no sword, no jiggle while he cuts, 4th M1 faster (lands 0.23 s after the click), no head twitch after the throw.
- **Tested solo:** damage, hit times, cooldowns, cancels, stun, death in his hand, 1.4x size, phase 2, dummy as Sukuna against the player. Console clean, no anti-cheat strikes.
- **Not tested:** how the backflip slash looks in Roblox (it runs without errors), second player, phone, a real round. Sounds were measured, not heard. **Not published.**
- Backups: `ServerStorage.Backups.BeforeCombatV7`, `BeforeSukunaV8`.

### 2026-12-22 — 2nd M1 is a real punch now (v7, not in the game yet)
- User: "You are still doing a slapping motion for the 2nd m1, it should be an actual punch". Measured: Sukuna's arm swung 108 degrees round from the side, Yuki's 138 degrees from below.
- Both rebuilt as straight punches: the hand is yanked back to the ribs while the 1st hit lands (elbow behind the body), then goes out in a straight line. The fist is now 19 and 22 degrees off the arm (a slap is 60 and more) and 0.03 studs off the line.
- New permanent check for it. Sukuna 33 of 33, Yuki 31 of 33. The 1st hits still come up from the hip in an arc, not changed.

### 2026-12-22 — Library from eight training videos (Rule 20)
- Studied: R6 Movement System, Atomic Explosion, Comet Slash (silent), Beam, Fire Guy, Purple Orb, Excalibur Morgan, Astra 6.3. Frame by frame, cuts and loudness measured. Videos are in `References/Media/Training/` (the 50 MB movement one as a smaller copy).
- New: [[ANIMATION_PRINCIPLES]], [[VFX_PRINCIPLES]], [[REFERENCE_BREAKDOWNS]], [[ANIMATION_QUALITY_CHECKLIST]], [[VFX_QUALITY_CHECKLIST]].
- Open question: Rule 18 says Fuga style, the new prompt says retro pixelated. Proposal: Fuga for big shapes, cubes and bars for small ones.
- Nothing in the game was changed.

### 2026-12-22 — Animation engine v7 (Rule 19), not in the game yet
- Three problems in the old pipeline found and fixed: whole-body snapshots, Blender only used as a dump (89,040 linear keys), no real checking. See [[Blender Animation Pipeline]].
- New control rig on the default Roblox R6 with the regular smile. Hands and feet are points, every part has its own Bezier keys, the `.blend` is the original.
- New M1 combos: Sukuna 31 of 31 checks (old 16 of 30), Yuki 29 of 31 (old 16 of 30, the two misses are 0.02 studs at most). Her hand-plant back kick stays.
- `CombatClips_v7.lua` matches Blender within 0.7 degrees. **Not played in Roblox yet.** The game still runs v6.

### 2026-12-22 — Spiral in the sky removed
- `Workspace.YukiMassDisk` (386 studs wide, leftover from Yuki's gravity field, unused by any script) moved to `ServerStorage.Backups`. Checked from above and from the lobby floor: sky is clean. See [[Bugs]] #54. Needs a Publish.

### 2026-12-22 — VFX standard: Fuga is the minimum bar (Rule 18)
- New note [[VFX Standard (Fuga style)]]: how the look is made, all drawing sets, timing of a hit, performance, how to do it for other characters, and a checklist.
- Found: the fire drawings can't be recoloured in code (colours are painted in), only the white ones can. Each character needs his own set.
- Measured on this PC: the explosion adds about 121,000 triangles and no frame time. Not measured on a phone. Nothing in the game was changed.

### 2026-12-22 (22:23) — Vault sync repaired, both sides joined
- The sync from Ac3sz's PC had been stuck since 2026-12-13, 16:37. Both sides had added lines at the same spot in four notes ([[00 Start Here]], [[Bugs]], [[References Index]] and this one), and the Git plugin stops until such a merge is finished. Nothing went up or came in after that. Both versions are joined now, no entry was dropped.
- **New for sDhfas:** ten entries (v228 to v345: Sukuna's walk and M1s, slash VFX, World Cutting Slash, all of Fuga), their reference notes and pictures, the animation sources and `Assets/VFX/Flame/`. These are the files the entry below calls "never pushed".
- **New for Ac3sz:** 15 entries (v287 to v364), the Library, Rules 18 to 20.
- **Bug numbers:** #40 to #59 had been used on both sides. Ac3sz's are now #68 to #87.
- **Not in the sync:** videos. `.gitignore` leaves out .mp4, .mov and .mkv, so the two reference clips for Fuga and World Cutting Slash have to be sent another way.
- **So it doesn't get stuck again:** `.gitattributes` in the vault folder tells Git to keep both sides' lines in these four notes. If both sides changed the very same line, both versions stay: delete one.
- Nothing in the game was changed.

### 2026-12-22 — Flame Arrow written down
- New note [[Flame Arrow]]: what it does, how it looks beat by beat, where every part lives. Taken from the live game. Nothing in the game was changed.
- `flame_core.py`, `choreo.py`, the `.blend` and `Assets/VFX/Flame` were never pushed to the shared repo. Listed in the note.

### 2026-12-21 (night) — Combat animation v6: Yuki's back kick is back, Sukuna loosened up, place version 346
- **Why** (user): "i had yuki doing a back kick as her finisher", "i dont really like the pose she is doing none of them transfer well", "Sukuna punches like to blocky add some life to it".
- **Yuki:** low loose hands instead of the raised guard. Straight, straight, hook, then the hook's turn becomes the spin: both hands on the floor, mule kick, pushes off and comes round into her stance.
- **Sukuna:** straight from the hip, overhand, rising hook, front kick. Hips lead, arms drag and swing past, he leans and rolls. His legs stay under him, so they no longer stick out of his trousers as slabs. New stance; Dismantle and the end of Cleave fitted to it.
- **Stance to walk and back** changes over from the feet up instead of popping in two frames (every class).
- **Floor guard** in RigAnimator: feet can't go through the floor while one pose turns into another.
- **Same as before:** damage (Yuki 5 x 4, Sukuna 9/9/11/18 on the dummy), hit times, cooldowns.
- **Tested solo:** full combos, single hits, walking while punching, stun in the kick, class change in the spin, death in the kick. Console clean. **Not tested:** second player, phone, watching at full speed, a real round. **Not published.**
- Backup: `ServerStorage.Backups.BeforeCombatV6` (5 modules).

### 2026-12-22 — Sukuna overhaul: Fuga + World Cutting Slash redrawn from the references, v345
Request: "complete visual remodel" of both, anime accuracy first, supporting sounds only from the Roblox library. Notes and images: [[REF - Fuga and WCS overhaul (2 videos)]]. How the art is made: `Assets/VFX/Flame/fire_meshes/README.md`.
- **New way of drawing effects:** every flame and ink shape is a solid cel-shaded mesh (108 drawings, `ReplicatedStorage.MoveFX.Fire`), played like a flipbook by `Shared.FireMesh`. No flat cards, no fire particles.
- **Correction to v3:** the fireball between his palms came from a shot of **Jogo**, not Sukuna. Removed. The fire is on his **left** fist, as in the clip.
- **Fuga** (`Shared.FugaFX`): fist catches fire → burning arm sweeps across his waist, a ribbon of fire loops round him → hands pull it into a braided rope → the right hand hooks it off his fingertips → it swells and snaps into the arrow → release → everything rushes into one point → star, white burst, ink frames → **one straight-sided pillar of vertical streaks with a white core**, a low burst at its foot, ring of ground fire out to the real damage radius → it pinches, closes to a red line → dark smoke.
  - The pillar is 8 drawings (4 bright, 4 dark and inked) that swap 15 times a second in a fixed order (`SHOW` in `FugaFX`). Its painted side always faces the viewer; from inside there is a wall of fire all round. Right next to it, it turns see-through so it never blanks the screen.
  - `PillarRadius` 17 to 21: looks only, the damage radius is still 26.
- **Glow** (`CastKit.glow`): a stronger bloom only while Fuga burns. The place's own Bloom is switched off, which is why the flames looked like stickers at first.
- **World Cutting Slash** (`Shared.WorldCutFX`, third version):
  - Chant: a black-hearted star in his hand per line (white, red, then a burst of colours with two splinters falling into the hand), red flush, wind, red arcs. In the hush his arm glows and hair-thin cuts flicker through him.
  - Release: inverted, white and black frames, then the horizon is cut: black line, torn white spires, the big diagonal stroke.
  - The travelling line is a slit held open by two black crescents, exactly as wide as the hit line. It leaves a corridor of closing arches, a glowing split in the ground and slabs with hot edges.
  - **Posts and blocks in the line are cut through:** the top half slips, light in the gap, then it closes (client only, collision untouched). Walls get a wound.
  - Whoever is hit: white flash, black silhouette, red strokes. Read from the server's own health change, never guessed.
- **Animation:** both clips re-authored (`flame_core.py` v3, `wcs_core.py` v3), feet solved per frame. WCS is now lunge → recoil → fold over the hip → whole-body draw. **The .blend file still holds the old actions:** re-run `SukunaWalk_R6.py` in Blender to refresh it.
- **Captions:** small strip beside his head, one line at a time, fades; the last one is sliced by the cut.
- **Camera** (`Shared.CastKit`): drifts over the shoulder, but whatever is under the cursor stays under the cursor, so aiming is unchanged (checked: 0.0 degrees drift through both casts). One line changed in `MoveController`: the cast aim runs after this camera.
- **Sound:** all original recordings and ids untouched. "Fuga" now starts at 1.33 s so it lands on the release; the fire ducks further under it. Added from Pro Sound Effects: Fuga bed, sweep, rope, release, quake, wave, burn; WCS coil, stars, strain, shatter, crack, hit, rip. Swap or silence any of them in `SukunaData.*.Sound.Layers`.
- **Not changed:** `SukunaService`, damage, radius, width, range, cooldowns, windups, remotes.
- **Tested solo with real input:** 38 and 55 damage on the dummy; views from behind, side, front; other character casting at boss size with phase 2 width; death mid-chant; a second cast after a 30 s break. Final run: console clean, nothing left over, 60 fps on average, slowest single frame 33 ms. The calm version for players with Reduced Motion on was run once with the setting faked, without errors. **Not tested with two real clients** ([[Bugs]] #85).
- `SukunaFX` went from 3,084 to 1,439 lines (old Fuga / WCS code removed). Backup: `ServerStorage.Backups.SukunaPreOverhaulV4`. **Not published.**

### 2026-12-21 — Combat animation v5: stances, punches, Kamo, Sukuna, Garuda's motion, v319
- **Why** (user): Kamo looked like he was dancing, punches were robotic, Sukuna should feel dominant. Full note: [[Combat Animation v5]].
- **Kamo:** archer stance, feet planted, the string hand draws in a straight line. All four M1s, all four moves and the blood reload are new. The bow stays in his hand for 6 s after a fight.
- **M1s:** Yuki = jab, cross, hook, uppercut (was: hand-plant kick). Sukuna = lead, cross, hook, front kick. Reggie = overhand, sidearm, from the hip, step-in throw. Mai's gun shots were not touched.
- **Sukuna:** own relaxed idle, new Dismantle, Lunge and Cleave. Flame Arrow and World Cutting Slash keep their animations.
- **Damage, cooldowns, attack speed: unchanged.** One timing change: Sukuna's FIRST hit lands at 0.24 s (was 0.30), so his opener is a real jab.
- **Flow:** hits run into each other without stopping, a hit that is not followed up goes back to the stance, attacks while walking keep the walking legs.
- **Sounds and trails** of a punch start when the fist shoots out, not on the click.
- **Garuda** (model unchanged): looks round, gathers and surges, swishes his tail; winds himself up into the ball head first and unwinds again; the kick really hits the ball; solid body in the whip.
- **Voxel Garuda not made:** he is a character from the show, a voxel version would still be him. Offered an original voxel serpent instead; the user said not to swap him, so he stays.
- **Fixed on the way:** Bugs #47 to #51.
- **Tested solo, twice:** damage of every M1 and move the same as before (Yuki 5 x 4, Kamo 6/6/7/13, Reggie 5/5/6/12, Sukuna 9/9/11/18, Dismantle 6+6, Cleave 8 x 3 + 10, kick 12 + 16, whip 22, constriction 4 x 5, gravity 8 + 2s). Planted feet move 0.00 in Blender, lowest sole corner 0.00 in a real round at 1.4x size. Stun, death and class change recover. Console clean.
- **Not tested:** a second player's view, a real phone. Watched as stills, not at full speed. **Not published.**
- Backup: `ServerStorage.Backups.BeforeCombatV5` (14 modules). `GarudaV2Loaded` (a forgotten import lying in Workspace) was moved to `ServerStorage.Backups`.

### 2026-12-21 — World Cutting Slash, second pass, v312
- **Built on the version that was in the game**, not on the Dec 13 one. Since then it had been reworked and not logged here: 4.5 s aimed windup, recorded chant and cut, red warning box, one blade that shares its sweep with the hit detection. All of that is kept.
- **Not changed:** `SukunaService` (identical), damage 55, cooldown 50, windup 4.5 s, range, width, stun, remotes, the four recordings and their volumes.
- **New module `Shared.WorldCutFX`** (client, called by `SukunaFX.worldWindup` / `worldCut`):
  - Windup: red contour + two soft lights so he isn't a black shape, thin letterbox (caster only), camera push-in with the lens widening, two meteors falling into his hand on "Twin Meteors", then thin cuts opening in the air and stones lifting until the release.
  - Release: white frame, black frame, one huge arc overhead for ~0.25 s (a picture, not a hitbox), the travelling crescent exactly as wide as the hit line, a red plane behind it, ground crack, stone, ash. Gone in 2.7 s.
  - Reduced Motion: no flash frames, no camera moves, no shake.
- **SukunaChant:** more than twice the size, same lettering as the Fuga caption, Japanese line above, strains and turns red before the cut. Text is now "Scale of the Dragon" (was "Dragon Scales").
- **SukunaWorldCut:** the Twin Meteors coil plays at its Blender speed (0.3 s, was stretched to about 1 s), then a hold that winds tighter. The hold and tremble are added in the module: **the Blender file does not have them.**
- **Sound:** 8 layers in `SukunaData.World.Sound.Layers` (activate, bed, heart, riser, boom, travel, rubble, tail). To swap one, change its Id. Balanced by measuring the capture: build about -17 dB, cut about -8 dB, no clipping.
- **Tested solo:** exactly 55 damage, cancel mid-chant, another character casting, phase 2 width: nothing left over, console clean, lowest 41 fps while recording, peak 201 objects. **Not tested with two real clients.**
- Image: `References/Media/WCS_v3_result.jpg`. Backup: `ServerStorage.Backups.SukunaPreWCSV3`. **Not published.**

### 2026-12-21 — Noritoshi Kamo rework, real sound effects, balance pass, v308
- **Kamo** (user's "Project 2", phases 5-6): new bow, arrows, blades and trap from Blender, four new bow M1s, four server-run moves. Full note: [[Noritoshi Kamo]]. "Crimson Binding" is now **Crimson Snare**.
- **Sounds** (user: "they are bad" about the generated ones): every generated combat sound is now Creator Store audio, trimmed and levelled, with several takes that never repeat twice in a row. How it works and how to swap one: [[SFX Library]].
- **User's own picks:** Sukuna grab 81149584080706, Cleave 138872970959779, sniper 123444285617739, gun drop 9114700557, revolver x5 (9114729252, 9114727430, 9114727268, 9114728959, 9114727718).
- **Sukuna's Cleave:** the grab sound finishes first (grab 0.15 s, cuts 0.83-1.57 s, throw 1.71 s), animation retimed to match. Damage unchanged (8 x 3 + 10).
- **Cooldowns (phase 7):** Reggie 12 / 15 / 16 / 22, Kamo 11 / 13 / 16 / 20. Final Invoice damage 55 / 32 -> **45 / 26**, because its cooldown was halved.
- **No endless stuns:** `StatusService.ChainTime` lets chained holds from Kamo and Reggie total 3 s, then the target can't be held for 2.5 s.
- **Cooldowns survive** a class change and a reset for Reggie and Kamo. Yuki's and Sukuna's still clear on a class change.
- **Fixed while re-checking:** arms rolled up to 176 degrees in one frame in some clips (Bug #44), Kamo's legs flipped up to 98 degrees (Bug #45).
- **Tested on the dummy (solo), twice:** Kamo M1 6/6/7/13, Pierce 26, Blades 3 x 8, Snare 10, Scale speed 16 -> 20.8 -> 16. Reggie M1 5/5/6/12, truck 18, Collateral 3 x 8, ball 26, house 45. Stun, knockback, death, class change and bad requests cancel and clean up. Sounds start on the animation's contact frames. Console clean.
- **Not tested:** anything by ear, a second player, a real match, a real phone, roll screen by eye, leaving mid-move. **Not published.**
- Backup: `ServerStorage.Backups.BeforeKamo` (29 items).

### 2026-12-21 — Reggie Star (was Aoi Todo), game title, pistol UI back, v301
- **Aoi Todo -> Reggie Star** (user's "Project 2", phases 1-4 done in one go at the user's request). Full note: [[Reggie Star]]. Players who own Todo in an old save now own Reggie (`ClassService.RENAMED`).
- **Start menu title:** CURSED THRONE / JUJUTSU SHOWDOWN in pixel letters above the list (own ScreenGui `ShrineMenuTitle`, letters are data in `ShrineMenu.GLYPHS`). The Play / Credits list moved down 54 px (`LIST`), the Play slashes follow it.
- **Mai:** pistol charges UI is the original round chamber again (`MaiChamber` taken out of VoxelUI's SCREENS). Rejuvenation icon = 16x16 voxel six-shooter chamber.
- **Fixed while re-checking:** Pinch Hitter turned toward the camera when the mouse was low on the screen (now only left / right counts); extra "Turn" messages could turn him faster than the limit (now a time budget); the house's warning circle could vanish early if he was stunned in his next move; the ball stopped visually at teammates.
- **Tested on the dummy (solo):** knives 5/5/6/12, truck 18, Collateral 3 x 8, ball 26, house 55. Stun, knockback, death, class change, auto-release and bad requests all cancel and clean up. Kamo, Yuki and Sukuna M1s and Mai's sniper still work. On-screen button hold / release works with the mouse. Console clean.
- **Not tested:** a second player's view, a real match, a real phone, roll screen by eye, leaving mid-move. **Not published.**
- Backups: `ServerStorage.Backups.BeforeReggie` (13 scripts), `ShrineMenu_v2`.

### 2026-12-21 — Pixel UI everywhere + smooth start menu intro, v294
- **Intro lag fixed** (Bug #43). Measured on the PC: worst intro frame 250 ms -> 21 ms. ShrineMenu now stays black with a few embers (`settle()`) until the art is built, the sound is loaded and the last 0.6 s ran smoothly (gives up after 12 s), so the intro starts about 2 s later. The shrine moves in 40 steps/s, and the menu is destroyed in small pieces (was a 90 ms freeze).
- **Pixel UI** (user: "update the ui to be mostly voxel style", start menu stays): new `Shared.VoxelSkin` + `StarterPlayerScripts.VoxelUI`. One skin turns UICorner / UIStroke / UIGradient into square bodies, notched pixel borders (light top, dark bottom), 4 colour bands and Press Start 2P text. Screens still set colours on their own strokes and gradients; the skin copies them.
- **Covers:** match HUD, banner, hotbar, dev chips, shop, roll, defeat/spectate, boss bar, M1 button, reload bar, Mai's chamber, spin, role reveal, lobby signs and leaderboards. NOT the start menu, cutscenes, veil or chant.
- **New screens:** add the ScreenGui's name to SCREENS in VoxelUI and build it with UITheme as usual.
- **29 pixel icons** (12x12, `VoxelSkin.Icon(parent, id, theme, props)`): 20 moves on the hotbar + 9 shop items. Text art in the module, no uploads.
- UITheme: the spinning edge glow is gone (it redrew every HUD panel every frame).
- Backup: `ServerStorage.Backups.UI_pre_voxel` (UITheme, MoveController, BossHUDController, ShrineMenu).
- Checked by eye: HUD, hotbar, shop, roll, defeat, spectate, banner, boss bar. Console clean. Not checked: event spin, role reveal, reload bar, M1 button, cooldown overlay, phone screen. **Not published.**

### 2026-12-21 — Start menu: pixel scenery around the shrine, v292
- User: "add some more voxel art in the background of the start menu, keep the shrine but remove all that dead space". The shrine itself is unchanged.
- **New scene:** blood moon, mountains, pagodas, halls, torii with rope and paper streamers, stone lanterns, fox statues, graves, red maples, stone steps running down behind PLAY / CREDITS. Lantern glow flickers and leaves fall.
- **Flow:** fades in from black while the shrine rises. On Play the sky slides up and the ground down.
- **Where:** `StarterPlayerScripts.ShrineMenu` + new child `ShrineBackdrop` (JSON: palette, 1947 back + 1872 front rects, 16 lights; 4 px cells). Drawn as native Frames in two own ScreenGuis (ShrineMenuBack 4998, ShrineMenuLive 4999). No uploads.
- The shrine's see-through insides are backed with black so the scene does not show through its mouth.
- Source sketch: `Assets/StartMenu/scene.py` (same scene; Studio's data is the master, random details differ slightly). Old menu: `ServerStorage.Backups.ShrineMenu_v1`.
- Tested in Play at 2374x992: intro, Play exit, all three guis removed, console clean, ~190 fps on the PC. Not tested: phone (about 3.8k extra frames while the menu is open), portrait, screens wider than 2.8:1. **Not published.**

### 2026-12-21 — Yuki v9: spiritual pressure inside a dome, faster whip, kick v5, v290
- **Gravity** (replaces the v6 pressure dome, which read as "goop"). Tried a spacetime grid + black mass (v288): user said no black hole. Now Bleach-style spiritual pressure: violet lines stream straight down and surge once per second.
- **Everything stays inside the sphere:** lines start on the skin of a dome (field radius 26, `domeTop`) and are clipped by it; tick lines on victims too. Faint violet rim (ForceField ball) shows the edge.
- **View:** grey-violet screen + dip per surge only for people inside the sphere (YukiGravityCC / YukiGravityBlur). No full-screen lines.
- **Whip:** crack 0.68 -> **0.42 s**, throw 0.28, lag 0.074, recover 0.2. Damage unchanged (22).
- **Kick v5:** rubber-band load and release, body rises over the support leg. Contact 0.75 / 0.40 s, damage unchanged.
- `YukiFXKit` now only holds PressCracks. Old versions: ServerStorage.Backups.Yuki_v5.
- **Studio's `Shared.BlenderYuki` is the master**; the vault copy `Assets/Animation/BlenderYuki.lua` is stale.
- Tested in Play: lines stay in the dome, everything cleans up, console clean. The rim was made slightly brighter after that test. Not tested: a second player's view (victim and outsider), knockback, phone performance. The damage area was not changed. **Not published.**

### 2026-12-21 — Yuki v6: gravity is PRESSURE (not rain), flowing kicks, rolling whip, v287
- **Note:** the place was at v286 before this session; v252-v286 (title menu, HUD changes, "No cooldowns" dev button...) were made outside this log.
- **Gravity rebuilt** (user: "should look like pressure not rain"). Falling needles, trails, splashes, flares, glyph ring and rising aura removed. One big weight (PressFront) now drops on the whole field once per second (BEAT 1, FALL 0.32) and everything answers on that beat: the air dome squashes, slabs are driven down a notch, dark floor cracks flare purple, 18 loose rocks strain upward then get slammed flat, dust rolls out along the floor. The first weight lands with her slam. Each damage tick drops a small weight on the victim. Victims' view: camera pushed down + screen dips with every press.
- **Blender meshes:** `Assets/GravityFX/gravity_press.py` -> PressDome 102806101491860, PressFront 72865733447518, PressCracks 114660538543302, PressSkirt 116410461296327 -> `ReplicatedStorage.YukiFXKit`. The three rain meshes moved to the backup.
- **Kicks v4:** new "flow" bake in yuki_moves.py: hips lead, side lean and free arms/head trail on damped springs (drag, overshoot, settle), 0.1 deg precision instead of whole degrees, no frozen contact key. The leg is one pendulum swing: dip, back, through the target, across, down. Contact times unchanged (0.75 / 0.40).
- **Whip v3:** the hand draws one full circle and the loop ROLLS from hand to tip (YukiData.LashDir + Whip.Lag 0.10; GarudaFollower POSES.lash v6), rests on the floor, crack echoes back, then he slithers home instead of blending piece by piece. **Crack 0.60 -> 0.68 s** (the hit lands 0.08 s later). Damage unchanged.
- Backup: ServerStorage.Backups.Yuki_v5. Renders: `Assets/Animation/renders/yuki_v6/`.
- Tested on the dummy: kick 12, lash 22, gravity 8 + 2 ticks; no leftover effect parts; console clean. Not tested: victim view, knockback (needs a 2nd player), phone performance. **Not published.**

### 2026-12-13 — Fuga v3: reference-accurate formation animation + Blender column, v284
- **References:**
  - **Ref 1 (Sukuna's formation, anime; Jogo ignored):** hand at chest ignites → arms whip low and spread with flame ribbons → palms cup a fireball → fire stretched between stacked hands → grip → archery draw → open-hand release.
  - **Ref 2 (Roblox recreation):** low archer stance; distant flash + sunburst → black/white impact frame → one wide column of vertical streaks (white core, yellow foot) → collapse to a capsule → thin red line + glint → smoke.
  - Notes: [[REF - Fuga v3 references]].
- **Animation:** `Assets/Animation/flame_core.py` re-authored (v2 choreography: gather 0-16, ignite 20, whip 22-44, cup 54, stretch 64, grip 70, nock 76 into a LOW archer stance, draw, "Fuga" 90, release 126 with the bow hand left open). The audio-linked frames are unchanged. Exported into `BlenderBossCasts.Flame` (160 frames), and the Blender v4 run refreshed `SukunaWalk_R6.blend`.
- **Blender meshes** (`Assets/VFX/Flame/fuga_meshes.py`, run in Blender 5.3, FBX → Open Cloud → `ReplicatedStorage.MoveFX`):
  - **FugaPillarShell:** thick-walled fluted cylinder, 22 flutes, flared foot, ragged top (asset 94255825598617).
  - **FugaGroundSkirt:** flared collar with flame tongues (111752153577318).
  - **FugaCapsule** (111381534224235).
- **Texture:** FugaStreaks 114907872382715 (`streakgen.py`): orange, deep-red and white-hot vertical streaks for the inner tubes.
- **SukunaFX:**
  - `fugaColumn` replaces the pillar: seed line; a fast swell of 4 nested fluted shells (white → gold → orange → red) + 2 streak tubes flowing up + white core streaks + yellow/orange skirt with light rays; hold about 1.5 s; capsule collapse; red line + glint; dark smoke + red ground ring.
  - New `sunburst` and `fugaImpactFrame` (a 2-frame black/white streak frame; skipped with reduced motion).
  - The explosion's visual section was rebuilt. Anime rivers, arcs, glitter and cel wash were removed (they don't match ref 2).
  - **Arrow forge:** flame ribbons on both hands during the whip, a fireball between the palms, a fire column between the stacked hands, the ball shrinking into the fingertips. The arrow coil was removed (not in ref 1). The ignition fireball is smaller.
- **SukunaData:** `Blast.PillarRadius` 28 → 34 (looks only).
- **Audio is untouched:** every audio-related line in SukunaFX / SukunaData / SFX / MoveController / SukunaService is identical before and after (checked against `ServerStorage.Backups.SukunaPreFugaV2.AudioFingerprint`). The ignite / nock / Fuga / release timings are unchanged.
- **Tested with real input:**
  - 38 damage;
  - timing unchanged;
  - all cues fired;
  - peak 378 FX objects → 0 left;
  - lowest 43 fps.
  - Images: `References/Media/Fuga_v3_vs_reference.png`, `Fuga_v3_formation.jpg`.
- Backup of the previous state: `ServerStorage.Backups.SukunaPreFugaV2`. **Not published.**

### 2026-12-13 — Fuga PILLAR + anime arrow formation + real Fuga voice, v277
- **Inventory search** (search_asset across your inventory, the experience's shared inventory and groups; you're in no groups):
  - **Voice:** "Sukuna - Fuga" 113491080251833 (public audio by Axellatic, 1.18 s). Now `SukunaData.Flame.Voice.Id`. Plays once from Sukuna's head on the "Fuga" beat (tested at +1.47 s).
  - **Formation fire SFX:** "flame arrow fire sukuna sfx jjk" 75154004008813 (public, by Axellatic, 2.95 s). New `SukunaData.Flame.FormationSfx`. Plays from ignition, fades on release or cancel.
  - **No dedicated "arrow formation" effect asset exists** in either inventory. Reused the project's own `ReplicatedStorage.MoveFX` meshes (Helix, AuraFlame, Shockwave) and the existing Flame textures.
- **Arrow formation** (`SukunaFX` forge, layered on the existing palm/shaft fire):
  - energy streaks converge into his palm, then into the arrowhead (more as the draw tightens);
  - Shockwave rings snap shut around the arrow every beat (compression);
  - AuraFlame crowns wrap the head and trail back, spinning;
  - a Helix coil spins along the shaft;
  - star glints at the nock and at full draw.
- **Explosion → one continuous pillar** (`fugaPillar`, `flameBloom` rewritten). Sequence:
  1. Impact: a ground ring of fire races out.
  2. Red beat: a thin red seed line shoots up 300 studs.
  3. Sun flash at the base.
  4. The line swells into the column. It is made of a white-hot core cylinder and 3 nested tubes (rings of flat beams with fire textures flowing up: gold / cel fire / dark red crust), plus a bundle of vertical light streaks.
  5. Around it: chaotic bulging and flaring walls, a ragged top, constant eruptions of cel fire and shards off random points, tilted rings, AuraFlame crowns at the base and sides, white arcs flung across the sky.
  6. Peak shake when it reaches full size.
  7. It holds about 1.7 s, then pinches out.
  8. Ground rivers, a golden arc fountain and glitter stay at its foot.
- **Sizes and reach:** `Blast.PillarRadius` 28 / `PillarHeight` 300 (looks only). The pillar is visible up to `ViewRange` 900 studs; past 420 a lite version is drawn.
- **Per user feedback:** the spiral coils around the pillar and the orbiting arcs were removed; the column was made more chaotic.
- **Unchanged:** damage 38/13, radius 26, cooldown 15, horizontal aim, subtitle, input.
- **Tested with real input:**
  - dummy took exactly 38;
  - voice and SFX each played once;
  - peak 347 FX objects → 0 left, no leftover grades or GUIs;
  - lowest 41 fps.
- Backup: `ServerStorage.Backups.SukunaPreFugaPillar`.
- **Not published.** Publish, then do a 2-client test.

### 2026-12-13 — Anime Fuga explosion (Shibuya reference), v271
- **Reference:** the Shibuya Fuga clip, studied frame by frame (visual only; no audio or frames used in the game). Notes + key frames: [[REF - Fuga Shibuya explosion]].
- **New cel-shaded textures** (`Assets/VFX/Flame/celgen.py`, all registered in `Shared.FurnaceMaps`; images load without extra permissions):
  - CelBlast 136991639661800: 4x4 flipbook. A burst that cools white → red, with crust rims and burnt holes.
  - CelRiver 111651302743584: a flame river that tiles along a beam.
  - CelShard 91173254231839: a jagged flame feather.
  - CelWash 139684144963094: the full-screen engulf.
  - CelCrust 136643011241890: ember crust with glowing cracks.
  - `maps.get(key)` was added for ImageLabels and Decals.
- **`SukunaFX.flameBloom` rebuilt.** The old fireball, smoke column, fire wall, swirl, comets and debris are gone. The new stages after the fuse:
  - 0.00 **Engulf:** a cel fire dome bursts out. Players within FlashRange get a full-screen cel fire wash (two sliding layers).
  - 0.16 **Crust:** the core cools to deep red and an ember crust spreads on the floor. A red ring draws inward and the screen gets a short red beat.
  - 0.42 **Sun:** a white-hot sun pops over the core with a whiteout, a star glint and a deeper second boom + shake. The core stays lit through the formation.
  - 0.46 **Formation:**
    - a white vertical spike plus 7 massive layered light pillars (red/orange/gold/white bands) that swell and then pinch out;
    - a fountain of 24 golden arcs curving out and down;
    - 3 white arcs sweeping across the sky;
    - branching flame rivers racing out along the ground (flat CelRiver beams, 7 mains with 2 branches each, flowing outward);
    - jagged flame shards fanning up, glitter spray, a boiling cel core, embers.
  - 1.5+ **Aftermath:** the rivers cool white → orange → deep red and thin out, the small flames die, the crust fades (about 5 s). There is almost no smoke, as in the anime.
- `SukunaData.Flame.Blast.VisualRadius` 46 → **56** (visual only). Damage radius 26, 38/13 damage, hit detection, cooldown, horizontal aim, the Fuga subtitle and the voice slot are all unchanged.
- **Tested:**
  - **Real input:** event timing unchanged; the dummy took exactly 38.
  - **Cleanup:** peak 470 FX instances → 0 left, no leftover grades or GUIs.
  - **Performance:** lowest 42 fps while recording.
  - **Visual passes:** aerial and ground-level shots, compared against the reference.
  - Result image: `References/Media/Fuga_anime_revamp_result.png`.
- Backup of the previous effect: `ServerStorage.Backups.SukunaFX_PreAnimeFuga`.
- **Not published.** Publish from Studio, then do a 2-client test.

### 2026-12-13 — Fuga upgrade: voice slot, animated "Fuga" subtitle, cinematic explosion, v268
- **Sequence** (server timing unchanged): prepare (draw) → at 1.5 s chin-up "Fuga" accent + subtitle (+ voice when set) → release 2.1 s → fuse → dark beat → detonation → flash + shockwave → smoke, embers, lingering flames.
- **Voice:** `SukunaData.Flame.Voice` slot (`Id` EMPTY on purpose, Volume 1.6, ducks crackle/charge to 0.45, Start/Length trim). Plays once, from his head, synced with the subtitle. The anime Shibuya clip / its mp3 were NOT used (copyrighted); paste a clip you have rights to (your own recording), then allow the game in that audio's Creator Hub Permissions.
- **Subtitle** (`SukunaFX.fugaSubtitle`): small BillboardGui over his head: dark band with faded ends, red hairlines, white italic "Fuga" with black stroke, red ghost layers, red 開 kanji. Pop-in (scale .72→1, Back), band wipe, float, fades after the voice/release. Once per activation; destroyed instantly on cancel/stun.
- **Explosion** (`flameBloom` rewritten): `Blast.VisualRadius` 46 is visual only — damage radius stays 26 (38 centre / 13 edge), cooldown 15. Dark beat + desaturation grade → double deep boom → whiteout flash → layered fireball (core/ball/lick) → shock shells + pulse rings → racing fire wall, 5 swirl arms, ground rays, light pillars, comet arcs, burning debris, embers → 3-wave smoke column + cap → 9 lingering ground fires that die out over 2.4-4 s. Camera shake + grades local to each client within `ShakeRange` 190 / `FlashRange` 140.
- **Animation:** neck accent patched into BlenderBossCasts "Flame" frames 85-112; `Assets/Animation/flame_core.py` updated (FUGA=90). **Re-run the Blender v4 one-liner** so the .blend matches.
- **Tested (real input):** subtitle at +1.47 s, removed ~0.9 s after launch; damage exactly 38; aim flat (dirY 0); stun mid-draw cancels cleanly; peak 535 FX instances → 0 left, no leftover grades/sounds.
- **Not published.** Publish from Studio, then do a 2-client test.

### 2026-12-13 — Flame Arrow (Fuga) revamp: real fire, two-stage Blender cast, horizontal-only aim, v264
- **Also this session:** the Git sync left merge-conflict markers in Changelog / Bugs / 00 Start Here. Resolved by keeping BOTH sides (newest first by version); my clashing bug numbers 35-39 became #40-#44 (now #68-#72).
- **Animation (Blender, Rule 14):** `Assets/Animation/flame_core.py` + `flame_export.py`, keyed by `SukunaWalk_R6.py` **v4** as `SukunaFlameArrow_R6`.
  - Lives in `Shared.BlenderBossCasts` "Flame" (same name and loader, 60 fps, legs included, fadeOut 0.3).
  - Stage 1 (cocky ignition): weight onto the back leg, chin up, palm-up hand, fire at frame 20, slow admiring hold.
  - Stage 2 (bow draw): turns side-on, bow arm points straight down the aim (solved to 0-1° off), the flame hand nocks at frame 76 and draws back to his cheek; tension tremble.
  - Release at frame 126 = 2.10 s: snap, recoil, the bow arm kicks up, proud follow-through.
  - Blender v4 run done on the user's desktop (`SukunaWalk_R6.blend` now has `SukunaFlameArrow_R6`). Its read-back matches the game clip except the right leg at frames 124-128 (yaw ≈ -90°, gimbal lock: up to 4.8° leg twist in Blender's Euler round trip). The game keeps the exact authored version.
- **Longer draw:** `SukunaData.Flame.Windup` 1.67 → 2.10 s (EmberDraw lock = windup + 0.3). Damage, radius, fuse, speed, range and cooldown unchanged.
- **Horizontal-only aim** (new `SukunaAim` remote):
  - `MoveController.startFlameAim`: while drawing he turns smoothly to the mouse's flattened direction. Mouse height and camera pitch never matter.
  - A faint ember guide line on the ground (caster only).
  - The aim commits 0.12 s before the release (`AimLock`) so the server always has the final direction (no snap).
  - `SukunaService.runFlame` keeps only flat unit vectors and fires parallel to the ground (was the 3D click point).
  - Session ends on launch / cancel / death / failsafe; the server restores AutoRotate and movement.
- **Real fire VFX** (`Shared.SukunaFX` flame section rewritten; `pulse`/`ribbon` kept for World Cutting Slash):
  - New procedural textures (`Assets/VFX/Flame/texgen.py`): 4x4 flipbooks FlameLick 133743784818242, FlameBall 114775190882069, FlameSmoke 114058534774270; FireJet 118897593719761 (scrolling beam/trail); Ember 79649463698969. Registered in `Shared.FurnaceMaps` (`maps.flip`, built-in fallback).
  - Every fire is layered: white core / orange body / red outer tongues / dark smoke / stretched embers / flickering light. Flames lean away from motion (turning the aim drags them).
  - Stages: sparks pulled into the palm → ignition pop → palm fire → flame flows onto the bow hand and stretches into a white-hot shaft inside an orange sheath → grows and whitens through the draw, scorch ring, tremble → release: muzzle fireball, rings, recoil smoke, camera kick.
  - Flight: streaming fire, trail, wake fire, ember shedding → fuse implosion → detonation: flash, rolling fireball, rising column, ember arcs, pressure rings, burning ground patches that die down, smoke, crater slabs, firelight grade.
- **Sound:** new atlas FlameArrowSFX **71374256453469** (`Assets/Audio/flame_sfx_synth.py`): ignite, crackle, nock, charge (sucked in right before the release), launch, travel, gather, boom, tail. Late joiners skip to the right point; the old EmberCues slices are the fallback. The user allowed the game in the audio's Creator Hub Permissions.
- **Tested (solo, real input path: hotbar click / key 3 + real mouse):**
  - Events on time: draw → launch exactly +2.10 s → fuse → bloom.
  - Turn follows the mouse smoothly (110° turn eased in about 0.3 s). Mouse moved into the sky after the lock: no change. Arrow direction Y = 0, body tilt 0.
  - Dummy took exactly 38. Stun mid-draw: instant clean cancel.
  - Peak 298 short-lived FX instances, 0 left after, no leftover grades/sounds. Console clean. Backups: `ServerStorage.Backups.SukunaPreFlameRevamp`.
  - **Not tested with several clients yet. Not published.**

### 2026-12-13 — World Cutting Slash revamp (from the reference video), v253
- Reference breakdown: [[REF - World Cutting Slash (video)]]. **Server untouched**: `SukunaService` was not edited, so damage (55), the hit line, the 1.4 s windup, cooldown, stun, root ("SukunaWorld") and the `SukunaFx` remote messages (`WorldWindup` / `WorldCut` / `SlashHit`) are all the same. Everything new is client presentation that plays off those messages. Backup: `ServerStorage.Backups.SukunaPreWCSRevamp`.
- **Animation (Blender, Rule 14):** `Assets/Animation/wcs_core.py` + `wcs_export.py`, keyed by `SukunaWalk_R6.py` v3 as `SukunaWorldCut_R6`. The export is `Shared.SukunaWorldCut`: 65 frames at 30 fps, with a quick crouch, three hand signs (Scale of the Dragon, Recoil coil, Twin Meteors) and the release at frame 42 (= the server cut). Feet stay planted, the arms lead and the head lags. The animation plays from the elapsed time, so late clients stay in sync.
- **Chant captions:** `Shared.SukunaChant` (new). Small lower-centre captions (Michroma, letter-spaced, dark band, hairlines, red ticks), shown one phrase at a time with a fade and a chromatic settle. On the cut the phrase is split by a white slash. It scales to any screen size (UIScale from the viewport) and sits above the HUD. Only players within `ChantRadius` (260) see it.
- **VFX** (`Shared.SukunaFX`, `worldWindup` / `worldCut` rewritten):
  - Activation: hand glow, pressure motes, pulse rings, the telegraph line.
  - Chant: per-beat glints, the screen grades darker each beat and the FOV narrows −2 to −6.
  - Twin Meteors: sparkles plus two converging streaks.
  - Release: two-frame monochrome impact frame (silhouettes up to 12 characters), flat white crescent, rift blade + hairlines along the line, Glass "space split" sheets, speed streaks, vertical cuts along the line, FOV punch +9, distance-based shake.
  - Aftermath: red seam cooling to black, ground slabs rising then sinking, ash and embers, red wash fading out. Everything is gone within about 3 s.
  - Reduced Motion: wash only, no strobe.
- **Sound:** `SukunaData.World.Sound` has 9 cues (activate, drone, chant1-3, cut, boom, tear, after). Each cue has an atlas slice, a fallback to the existing SFX library, a volume and an optional `Id`. Paste any rbxassetid into `Atlas` (the whole sheet) or a cue's `Id` (overrides that one cue). The synthesized atlas is `Assets/Audio/WorldCutSFX.ogg` (+ slices json + `wcs_sfx_synth.py`). **It is not uploaded yet**: the Open Cloud upload needs the Audio folder approved. Until then the cues use the fallbacks.
- **Follow-up (same day), v257:** sound atlas rbxassetid://136066101241765 is live in `SukunaData.World.Sound.Atlas`. It needed the experience added in the audio's Creator Hub Permissions, because it was uploaded by a different account than the place owner (Bugs #72). Playtest: all 9 cues play from the atlas with the right slices, console clean. Blender run done on the user's desktop: `SukunaWalk_R6.blend` now holds walk, run, M1 and `SukunaWorldCut_R6`, and Blender's export matches the game module (max diff 0.00007 deg).
- Normal slash hits skip their own grey impact frame for 0.4 s after a WCS frame, so frames don't stack.
- **Tested solo**:
  - Real server path: the dummy took exactly 55 after the windup; cooldown and stun set.
  - Phase-2 X cast and a cast cancelled mid-chant: no leftovers (gui, highlights, sounds, effects all 0), grade and FOV back to normal.
  - Effect peak 73 for one line, 156 for the X; console clean.
  - **Not tested with several clients yet.**

### 2026-12-13 — Yuki: kick no longer "dancing", Blender gravity needles + glyph ring, v251
- **Cannon kicks v3** (yuki_moves.py): v2 read as dancing because the body tilted one way loading and flipped the other at contact, both arms flailed and she stepped forward then slid back. Now a grounded front thrust kick: one lean direction the whole move (back + away from the kicking leg), support foot planted, hips square (small yaw), left fist guards the chest, right arm back for balance, leg retracts into stance. Same timing (contact 0.75 / 0.40). Renders: `Assets/Animation/renders/yuki_v4/`.
- **Gravity streaks made in Blender** (`Assets/GravityFX/gravity_fx.py`): GravityShard (dark twisted needle, falls tip-first) + GravityShardGlow (neon sheath). They now fall from ~30 studs up at 55-85 studs/s, spinning, with a thin purple trail (cleared on respawn), and land with a small glyph splash + sparks.
- **Giant purple ring revamped in Blender:** GravityRing = thin broken glyph ring (9 tapered blades, hairline inner circle, 36 ticks). Replaces the thick neon shockwave for the slam rings, the inward pulses and the field rim (faint, slowly turning).
- Uploaded via Open Cloud (user approved Assets/GravityFX for uploads): GravityShard 118602228544096, GravityShardGlow 139174933363735, GravityRing 121269722167037 -> `ReplicatedStorage.YukiFXKit` (MeshParts; YukiFX falls back to plain shapes if the kit is missing). GravityFlecks.fbx exported but not uploaded (unused).
- Tested: field with needles / trails / splashes / glyph rings, kick load pose; console clean. **Not published.**

### 2026-12-13 — Yuki: gravity field like the user's refs, field buffs, heavier kicks + whip, v249
- **Gravity field visuals** (from [[REF - Yuki Gravity Field]]): the slam bursts a ring of 22 big broken floor slabs (the floor's own colour + material, tilted up, overshoot) round the edge + 10 smaller cracks inside; 18 dark gravity streaks rain through the field; pink-purple flares pulse out of the ground; Yuki gets a rising purple aura while she stands in it; subtle dark disc + faint rim (the bright magenta rim was toned down). Slabs sink back at the end.
- **Bigger:** radius 20 -> 26.
- **Victims:** enemies inside (GravityUntil) get a darker, purple-tinted screen (ColorCorrection) + slight camera shake (Humanoid.CameraOffset) on their own client; it fades out and cleans itself up. Still slowed (speed 6, no jump), pulled down if airborne.
- **Yuki in her field** (MassHasteUntil, set each tick by YukiService): M1s x0.7 time (swing anims 1.43x, gaps shorter; client CombatController + server CombatService both use YukiData.HasteOf) and move cooldowns -15% (setCd x0.85). The M1 7-damage boost stays.
- **Kicks re-animated in Blender** (yuki_moves.py v2, per the animation lessons): weight shifts onto the support leg, torso coils away and TILTS over it while the leg is drawn back (moving hold), hips fire first, she hops off the floor into the kick leaning back + tilting the other way (counterbalance), arms fling opposite, overshoot, long hold, heavy landing. Recast mirrors it with the left leg.
- **Whip re-animated:** rises tall + leans back with the whip cocked behind her head and the free hand sighting, lead foot steps in, hips fire, crunches down over the front leg with a side tilt, free arm yanked back, overshoot + recoil, long hold.
- **Hitstop** on the kick release and the whip crack (0.07-0.09 s) for weight.
- Tested: field + slabs + streaks + flares, haste flag on Yuki, victim view (dark + shake, cleans up), kick contact; console clean. **Not published.**

### 2026-12-13 — Yuki revamp: cannon kick, gravity, lash, slithering constriction, all purple, v247
- **Blender (Rule 14 fixed for Yuki):** `Assets/Animation/yuki_moves.py` on the r6_ik rig -> 5 clips baked at 60 Hz (`baked_yuki_moves.json`, key-reduced) -> **Shared.BlenderYuki**: YukiCannonKick (cock + trembling charge, fires at 0.75), YukiCannonKick2 (0.40), YukiWhipLash (cock over the shoulder, crack 0.60), YukiGravitySlam (slam 0.32, pinned until ~1.3), YukiConstriction (send / grip). AnimClips' old hand-keyed Garuda* entries now point at them. Preview renders: `Assets/Animation/renders/yuki_v2/`.
- **Constriction:** Garuda no longer breaks apart and re-forms. New `GarudaFollower.Slither`: the head slithers to the target (S-curve), enters low and spirals up round them; every vertebra follows the head's exact trail, the coil is anchored to the target and squeezes (pulses on each tick) and turns. Release unwinds it home the same way. Measured: neighbour gap never above 1.3x idle (= the planned stretch), all 36 pieces wrapped at 0.7 s.
- **Returning Kick -> cannon:** Form 0.35 -> 0.75 charge (she's slowed to 3, no jump), ball spins up + glows, rings collapse into it; on release a muzzle blast (rings, flash, back-blast, shake), ball 78 -> 115 studs/s, range 32. Knockback 38 / 62. Recast is a quicker left-leg cannon (0.4).
- **Star Rage: Mass -> Star Rage: Gravity:** slam (0.32) -> 5 s gravity well, radius 20: enemies inside crawl (speed 4, no jump), airborne ones are dragged down, 8 dmg on the slam + 2 per 0.5 s. Yuki is crushed by it herself: rooted 0.32 + 1.0 s (dragged down if airborne). M1 5 -> 7 kept while the well is up. Purple dark disc + rim, collapsing rings, falling streaks.
- **Whip -> overhead lash:** cocks back over her shoulder, then the whole body throws it down the aim line; hit is a lane (22 long, 3.6 half-width) at the crack: 22 dmg, knockback 70 (+18 up), 0.6 s stun. Ground split + crack flash at the tip. New `GarudaFollower` pose "lash" (`YukiData.LashPitch`).
- **Purple only:** YukiFX palette (no gold anywhere in Yuki's kit), ClassData Theme -> purple, move renamed "Star Rage: Gravity".
- Tested vs the training dummy: kick 12 + recast 16, lash 22, gravity 8 + ticks, constriction wrap; console clean. **Not published.**

### 2026-12-13 — Sukuna slash VFX rework (from 2 reference videos), v246
- Studied both videos frame by frame: [[REF - Sukuna Slash VFX (2 videos)]]. Kept the identity (black ink + white rim), rebuilt the look in `Shared.SukunaFX` (client visuals only; server, damage, hitboxes, cooldowns untouched). Old module backed up: `ServerStorage.Backups.SukunaPreRazorPass`.
- New pieces: `blade()` razor needle (instant full length, white -> red -> ink flicker, hold, snap-collapse into the tip), echo hairline, `slit()` lingering red cut, `flare()` 1-frame starburst, `glint()` 4-point star, `bloodSparks()`, `gash()` floor scar, `impactFrame()`.
- **Dismantle**: straight thinning needle instead of the wide crescent; floor scar instead of the big dust clouds; burst + glint at the hand; bite burst where a wall stops it. **Hits**: one clean cut + hairline + red slit + burst + glint + embers (the random 9-stroke scribble is gone); impact frame for the victim. **Cleave**: one cut per hit, slits build a web; finisher = full X, heavy burst, two glints, impact frame nearby.
- Tested solo on the training dummy (near, wall-stopped, ~90 studs away): peak 33 effect anchors, 0 left after, console clean. Video capture works again (see Bugs #11).

### 2026-12-13 — UI overhaul: DARK JJK / CURSED ENERGY, v243
- **Shared.UITheme** (NEW): palette (ink black glass, cursed red, violet, ember, gold, jade), Oswald headings, kanji watermarks, helpers `glass / panel / glow / button (primary, gold, jade, ghost, danger) / label / cursedText / kanji / vignette / rule`. One shared Heartbeat turns every glow (only while its ScreenGui is on). Text-carrying buttons get a solid body (a UIGradient would tint their own text).
- **RollUI rewritten** (same API): left YOUR TECHNIQUES (kanji crest per class, rarity strip, EQUIP) + SEAL TECHNIQUE (LOCK); centre INNATE TECHNIQUE (crest + big red-violet name + rarity), reel with ember->violet marker, LUCKY SPINS bar + big SPIN seal (封 印); right ODDS (NORMAL / LUCKY tabs, % bars), cash, BUY SPINS, SKIP ANIMATION.
- **Skill hotbar** (MoveController build): black-glass seal slots glowing class colour -> violet, red diamond key seals, faint class kanji (血 銃 拍 星, Sukuna 呪), ink cooldown with a red edge, "<CLASS> · TECHNIQUES" tag; DEV switcher as seal chips.
- Rethemed in place (helpers swapped, logic untouched): MatchHUD timer + announcements (UIController), ShopUI, EventSpinUI (Sukuna spin cards), EncounterController (defeated / results), MusicController button, LobbyWelcome hint, Kamo reload bar + mobile M1 button (CombatController).
- Not changed (as asked): BossHUD, MatchTransition, DevForceStart. RoleRevealUI not restyled (its old reveal path is unused while the Arrival is on). Mobile run / shift-lock buttons are image buttons (untouched).
- Old versions: ServerStorage.Backups.UI_Before_Overhaul. Tested: lobby, roll screen + reel, hotbar (Kamo + Sukuna kit), Sukuna spin, results; console clean. Kanji use Roblox's automatic CJK fallback (no Japanese font file loads in Studio).

### 2026-12-13 — Worst-case / exploit testing + server anti-cheat, v238
- **Remotes** (only 5 take client input: DevAction, RollAction, MoveCast, M1, GunShot): 460 junk fires (nil, NaN, inf, huge strings, deep tables, instances, other characters) + 700 spam fires -> 0 server errors, 60 FPS, no state change. Sukuna moves as a non-boss: refused. Dev actions: gated server-side by Config.Dev.UserIds (AllowInStudio only inside Studio).
- **Purchases** (in-game only; no Robux products exist yet): roll actions off the pad ignored; 60x Buy spam stops at 0 cash; 60x Spin spam = 1 spin (cooldown); unowned / junk equips rejected. Spend + grant are atomic (no yield) on the saved record, saved on leave / 60 s / shutdown, so leaving mid-roll can't lose or duplicate anything.
- **Movement**: before, a client could teleport 250 studs, run at 150 and fly - the server accepted it. NEW **AntiCheatService** (Main, before BossPhaseService): samples every 0.2 s; teleport (>45 studs/sample), speed (>34 studs/s + 60 burst per 1 s window; after a strike 5 s probation with no burst), fly (>3 s airborne not falling), noclip (through an anchored collidable part both ways). Snap back to the last safe calm grounded spot, strikes decay 1 / 15 s, 8 strikes = kick (Studio: logged). Server moves set `ACGraceUntil` first (MatchService, SpawnService, EncounterService, RoleService walk-out end, MoveService swap, SukunaService Cleave / knockback); roll cutscene + anchored are exempt.
- Tested: legit sprint / jumps / M1 lunges / forced round (spawn, arrival, KO, lobby return) = 0 strikes. Teleport, fly, noclip (through Lobby BoardFace) caught + snapped back; speed 150 held to ~80 studs, 4 strikes in 4 s.
- Note: Studio keeps re-entering Play a few seconds after every stop (something else is starting playtests).

### 2026-12-13 — PROJECT 1 Phase 9: cleanup, performance, full testing, v233
- Cleanup audit (before / after a full round incl. phase 2 + moves): fixed Sukuna move cooldowns carrying into the lobby (BossPhaseService clears CdEnd_* at round end), BossTelegraphs folder left on clients (BossHUD removes it), a MaxHealth listener leak in BossHUD. Re-run: server diff 0; client only empty SFX / VFX pools + SukunaFX's neutral colour grade.
- Performance audit: arena 5,265 parts (4,475 in buildings, no meshes), 730 collidable, 0 emitters, 97 lights (0 with shadows), streaming on. No changes needed to lights; merging buildings needs Blender (listed as manual work).
- Veil tested sealed (sideways / top / diagonal / ground). Spin maths measured. Full report: [[Shibuya Event - Final Report]].

### 2026-12-13 — PROJECT 1 Phase 7 completed + Phase 8 audit, v231 (no Blender used: Codex had it)
Audit first: SukunaService (kit), EncounterService / RewardService / DamageService / EncounterController (Phase 8) already existed from other sessions. Missing for Phase 7 and built now:
- **BossPhaseService** (NEW, Main after SukunaService): every Sukuna starts in phase 1 (player attr BossPhase). Phase 2 at `EventConfig.Boss.PhaseThresholds[1]` (50%), checked from real damage only (DamageService.OnDamage). Beat 1.6 s: invulnerable (PhaseInvulnerableTime), quiet-frozen, current move cancelled, `BossPhase` remote. Then cooldowns x0.7, damage x1.15 (`EventConfig.Boss.Phase2`). Boss's default regen script removed during the round (it healed 1%/s).
- **SukunaService** (edited): reads BossCdMult / BossDmgMult; red ground warnings (`BossTelegraph` remote) on every Dismantle line; phase 2: Dismantle = 3-way fan (16 deg), World Cutting Slash = an X (+-32 deg, one hit per victim). `SukunaData.Phase2`.
- **BossHUDController** (NEW client, in Client's order): Sukuna health bar for everyone in the round (name, KING OF CURSES + player, PHASE I/II, HP numbers, white damage trail, gold 50% marker); intro beat after the arrival (red flash, bar slams in and fills, SFX); phase 2 beat (red wash, shake, low close camera, PHASE II); draws the ground warnings.
- Health scaling: `Boss.Health.Exponent = 0.85` (diminishing per extra sorcerer, Min 3000 / Max 20000) and `Encounter.ScaleBossHealth` "Shibuya" -> "Always" (every Sukuna fight scales).
- Remotes pre-created: BossPhase, BossTelegraph, MatchTransition.
- Tested (solo): bar + intro; phase 2 at 45% HP (beat, invuln, multipliers); fan warnings (3 lanes); no false phase 2 at round start (fixed: MaxHealth 100->2000 looked like 5%); no regen; boss at 0 HP -> Ending -> Lobby; 30 s timeout -> Ending -> Lobby, role / scale / costume / anchor cleared; Sukuna leaving -> no contest -> Lobby; next round normal.
- Open questions for the user: a timeout in a normal (non-Shibuya) round is a Sorcerer win (TimeoutWinner "Sukuna" only applies to Shibuya rounds). Rewards / sorcerer win / defeat screens need a multi-client test.

### 2026-12-13 — Phase 8 (Sorcerer gameplay, rewards, end conditions) + Sukuna walk / sprint / M1s in Blender, v225-v228
- **Phase 8** (v225): DamageService (every hit goes through it: tallies, invulnerability, defeated players can't deal damage), EncounterService (Sukuna HP scales with sorcerers + rescales when they leave, defeat card + spectate, Sukuna disconnect = replacement or no contest, never a free win, victory sequence + results screen), RewardService (cash / spins / XP / titles / limited cosmetics, participation-gated, once per match id, saved in `data.Rewards`), EncounterController (client screens). `EventConfig.Rewards` / `EventConfig.Encounter`; `TimeoutWinner` = Sukuna. Sukuna's normal-character M1s, moves, Kamo bow and Mai guns are blocked while he is Sukuna.
- **Sukuna walk** (Rule 14, Blender): `Assets/Animation/SukunaWalk_R6.py` (+ `walk_core.py`) builds a plain R6 rig in `SukunaWalk_R6.blend` and keys a 36-frame loop: lean back, chin up, cocked head, shoulder counter-rotation + sway over the planted leg, loose uneven arms, slightly wide toe-out stance, heel strike -> flat -> toe off, R6 "knee" = leg sliding up into the torso. Feet exactly planted at the authored speed (2.0 studs/s x scale); numeric checks: no slip, no ground clipping. Exported (read back out of Blender) to `Shared.SukunaWalkCycle`; RigAnimator plays it for Sukuna (Role Boss / SukunaCostume / dev kit / `WalkStyle`).
- **Sukuna sprint** (v228): `run_style.py`, 20-frame loop (forward lean, pumping arms with follow-through, high knee recovery, short flight phase, steady head). Shares the walk's phase, so walk -> sprint blends step-for-step (max 7.6 deg per frame while ramping 16 -> 28 studs/s). `GameRunStride` 13 (x scale).
- **Sukuna M1s** (v228): `m1_core.py`, ONE continuous action cut at the hits (Rule 13): right straight, left hook, low lunging right body blow, chambered right push-kick (stun). Rubber-band loads (Rule 17), other hand yanked back, legs turn with the torso (Rule 15), arms lead / head lags, feet auto-planted. `Shared.SukunaM1` -> `AnimClips.M1.Sukuna`; CombatService/Controller use class "Sukuna" for him; damage 9/9/11/18 (`Config.Combat.ClassDamage`), gaps `ClassGap.Sukuna`; M1 hitboxes now scale with the character (Sukuna 1.4x). Red limb glow.
- **Bug fixes**: RigAnimator ground ray was a fixed 3.7 studs, so the 1.4x Sukuna (root 4.2 up) was always "airborne" (jump pose, walk switched off): now 3.7 x scale. Korblox / R6 body-part meshes (CharacterMesh) are stripped from Sukuna.
- Tested solo: Sukuna's animator output = the Blender walk and sprint exactly (0.000 deg); his class M1 is refused; Sukuna combo on the training dummy: 9 / 9 / 11, finisher stunned; Sukuna win paid 400 cash / 1 spin / 390 XP + King of Curses + both cosmetics; idle Sukuna got nothing (anti-AFK). **Not tested yet with several clients** (sorcerer damage, sorcerer win, disconnect replacement, spectate).
- Pending: the run + M1 actions are not in `SukunaWalk_R6.blend` yet (the PC was locked during the Blender run). The game modules came from the same code (exact round trip). Re-run `SukunaWalk_R6.py` in Blender to add them.


### 2026-12-13 — No dizzy stars during the arrival, v208
- The intro freeze (RoleService "Reveal" stun) used `StunnedUntil`, so CombatController drew the hit-stun dizzy stars + stun pose on everyone, Sukuna included. RoleService now also sets `QuietStunUntil`; CombatController skips the stars and the stun pose for a quiet stun (combat stays locked the same). Tested: frozen, no stars.

### 2026-12-13 — PROJECT 1 Phase 6: spawn placement + round transition, v207; placeholder creatures
- **SpawnService** (NEW, `ServerScriptService.Services`, in Main's SERVICE_ORDER after ArenaBuilder):
  - Sukuna: the arena's designated **BossSpawn** (just inside the city veil, facing the crossing), so his arrival walk still carries him in **through the veil** (user: keep that). Extra Sukuna stand beside him (14 / 28 studs).
  - Sorcerers: candidates on rings of 34 / 46 / 58 studs around the crossing (24 each) + the arena TeamSpawns, spread evenly by angle, facing the boss.
  - Every spot validated on the server: ground under it (ray ignores non-collidable paint), nothing overhead (not in / under a building), level enough, a clear standing box, MinGap 6 between players, 14 from Sukuna.
  - Safe placing: waits for the character (fresh LoadCharacter if missing / late, 2 tries), streams the area in, moves + anchors, checks they arrived (6 studs); 2 retries, then a spare valid spot, then the lobby. Never left in the void.
- **MatchService.startMatch**: fires `MatchTransition "out"` (black) to participants, plans + places everyone in parallel, **waits for all placements** (bounded) before the round hooks run, so the arrival / role cards / combat only start once everyone is down. Players sent to the lobby get `"in"`.
- **MatchTransition** (NEW LocalScript): fades to black with a red line while placing; hands over to the arrival's title card once it is up (StartAt + 0.55 s); fades back by itself after 20 s at most.
- Config: `EventConfig.Spawns` (Centre, Rings, PerRing, MinGap, BossClear, CharLoadTimeout, ArriveTolerance, Retries).
- Tested solo (Force Start): 80 valid street spots, 0 rejected after the paint fix; 12-player plan min gap 17.6 studs; Sukuna walks from outside the veil wall (z 1861) to BossSpawn (z 1849.5) through it. Not yet tested with several real clients.
- Note: `EventConfig.Arena` / `Veil` (the 2x ShibuyaEvent map at z 3500) is still unused; spawns use the live ShibuyaArena.
- **Placeholder creatures** (static, no rig / animation per user; original blocky designs): `Assets/Placeholders/` placeholder_creatures.py, Placeholders.blend, Placeholder_Stag / Ox / Owl / Wolf .fbx (422 / 248 / 338 / 224 tris), renders/placeholders.png. Not imported into Studio yet.
- The user's reference images for these were Jujutsu Kaisen shikigami; declined modelling those designs, made generic stand-ins instead.

### 2026-12-12 — Meguna V2 set fits the 1.4x boss, v205
- User: "the outfit doesnt fit". v203's fix pre-scaled late pieces, so body pieces ended up 1.4 x 1.4 (haori 6.5 studs) while head pieces still reset to 1x.
- RoleService `fitCostume`: every costume accessory stores its scale-1 size (`BaseSize`, `BasePos` on its attachments). After the costume goes on and after `grow`, each piece is set to exactly BaseSize x character scale, its `OriginalSize` value is updated to match, and the AccessoryWeld C0/C1 are reset from the attachments. Pieces are never detached (Roblox snaps a detached accessory back to OriginalSize).
- Tested solo: all 10 pieces ratio 1.40, head centred on the Head, front view fits.

### 2026-12-12 — Phase 1 boss wears the Meguna V2 set, v203
- User-provided catalog set (rigid R6 accessories, used as-is) added in RoleService `MEGUNA_V2`: 2D Head 112907702267077, Ears 125442520305369, Hair 87632774611140, Torso 129733963711609, Arm L 105131449979177, Arm R 73020432769130, Sleeve L 112256645997087, Sleeve R 80147870813748, Haori 98233180782983, Pants 135679436670414. Replaces the v1 head accessory; the old shirt/pants stay underneath as a base layer.
- Real head + face hidden (the V2 head is a full head mesh). Pieces are non-colliding and massless.
- Pieces that finish loading after the boss has grown are pre-scaled to his current size (the head was 1.2 studs on a 1.4x body).
- A first 3D outfit was built in Blender (`Assets/SukunaOutfit/`: sukuna_outfit_build.py, .blend, .fbx, renders; 2.4k tris). It is **not used** (superseded by the V2 set) and was never imported.
- Tested solo: all 10 pieces on, head 1.68 studs at 1.4x, arrival plays normally.

### 2026-12-12 — Dev Force Start button, v202
- `StarterPlayerScripts.DevForceStart` (NEW): gold **FORCE START** button, top right. Only for dev users (`Config.Dev.UserIds`, or anyone in Studio). Only shows in the lobby / intermission.
- Sends `DevAction "ForceStart"`. ClassService checks dev again (3 s cooldown) and calls `MatchService.ForceStart()`. That starts a normal-length round with any player count; from intermission it skips straight to the roll. The Sukuna roll + arrival still play. Everyone gets an "X force started the round" announcement.
- Tested solo in Studio: Lobby → Intermission → InMatch in 11.6 s, rolled Sukuna, button hid in the match, console clean.

### 2026-12-12 — R6 arrival follow-up
- Corrected the imported BugMan halo pivot, lowered it to 3.28 studs above the root before scaling, and kept the spring follow, bob and spin. Removed unused rooftop casting and catalog wheel loading.
- Raised the veil to hide the halo before emergence. The title covers streaming requests for distant Sorcerers. Adjusted exposure and framing, restored previous CoreGui settings and added a cleanup timeout.
- Re-baked the 191 Blender frames at 30 fps and verified the original JSON hash. Tested the solo boss round, late accessories, all six skin colors and a simulated Sorcerer reveal through cleanup. Two-client streaming remains unverified. Saved in Studio without publishing.

### 2026-12-12 — Sukuna Arrival replaces Red Hour, v181
- **Red Hour scrapped** (user). Cinematic off (`EventConfig.Roles.Cinematic.Enabled=false`). RedHourCinematic + the Cinematics folder archived in `ServerStorage.Backups.RedHour_Scrapped`. The Blender files stay in `Assets/RedHour/`.
- **Arrival (new, 10.6 s, every player after the roll)** `StarterPlayerScripts.Controllers.SukunaArrival`:
  - Title card from [[REF - Sukuna Arrives title card]] (0–3.9 s).
  - Then a dark veil dome (ForceField shell, black core, ink rim) and phase 1 Sukuna (1.4x) walks out of it toward camera.
  - Cocky walk (chest out, chin up, loose arms), stops, cracks his neck, throws his arms open, drops into a stance.
  - Camera: low wide on the veil → low tracking shot → push-in on the neck crack → pulls back wide for the show-off.
  - HUD + CoreGui held off the whole time (property guard, the match HUD turns itself back on otherwise). Everyone is stunned for the arrival.
- **Animation made in Blender** (Rule 14): `Assets/Animation/sukuna_walkout.py` (scene "Sukuna Walkout" in RedHour.blend, 30 fps, 190 f) → `BlenderSukuna.lua/.rbxmx` → `ReplicatedStorage.Shared.BlenderSukuna` (`SukunaWalkout`, 6.33 s, events crack 4.5 / show 5.27, WalkSpeed 2.75).
- **Server** (RoleService): anchors the boss, puts him behind the veil, walks the same eased path the clip expects, then releases him at 10.6 s. Ground found by raycast.
- **Wheel = BugMan's halo**: cut from the BugMan model in Blender → `ReplicatedStorage.SukunaAssets.Halo` (MeshPart + SurfaceAppearance). 2.8 studs at scale 1 (3.9 at 1.4x). Same spring follow / bob / spin as before. Catalog wheel is only a fallback.
- **Phase 1 look**: every own accessory removed (only the costume head stays), skin #FFDBAC on all parts. AvatarService no longer re-dresses a costumed character, and RoleService repaints if anything changes the BodyColors.
- **Tested** (solo forced round): card, veil, walk sync, neck roll, arms open, settle, skin ffdbac on every part, 1 accessory (costume), halo 3.9 studs, boss unanchored after, console clean (only the #28 notice). Not yet tested with several players.

### 2026-12-12 — Phase 3 and Red Hour, v169
- Eligibility rechecked at Shibuya start, separate server feeder draw from living Sorcerers, participant-specific reveals, stale reel closes and disconnect role cleanup. [[REF - Red Hour rooftop]] records the Blender and Studio versions. Solo cutscene playback and simulated draw tests passed. Multi-client synchronization pending. No Phase 4.

### 2026-12-12 — Mai motion polish, v165
- Blender mai_polish.py / mai_polish.json uses the original baked_mai.json as input. Eight 60 Hz body clips, bounded smoothing and matched loop ends. Same lengths, masks and event times. Kamo remains 30 Hz. Fixed RigAnimator stride helper shadowing the action sampler. Isolated Studio R6 joint motion confirmed for all eight Mai clips and four Yuki M1s.

### 2026-12-12 — R6 stride v6, place v164
- Shared.RigAnimator uses two Blender cycles (Assets/Animation/stride6.py and stride6.json), phase-blended with speed. Straight arm paths, counter-rotation, weight transfer, longer sprint. No speed changes. Checked Studio DbgVel walk 16, run 28, reverse, strafe, idle and Yuki hit events at 1x and half speed. Awaiting live player feedback.

### 2026-12-12 — Yuki heavy M1 v8, place v163
- v162 (yuki7.py) replaced the jab and body shot. Player felt the first looked like a chop and disliked the uppercut. v163 (yuki8.py) replaces 1 with a horizontal hook and 3 with a driving cross. Retains v7 body hook and original kick. Studio tested all 4 events at normal and half speed. Awaiting feedback.

### 2026-12-12 — M1 v6, place v161
- Blender yuki6.py + yuki6.json in Assets/Animation. Yuki punches 1–3 only. Short left jab, right body hook, rising left. Stance and leg smoothing revised. Original kick and hit frames 6/20/35/49 preserved. Studio RigAnimator playtest fired all 4 events at 1x and 0.5x. Awaiting player feel feedback.

### 2026-12-12 — Lobby polish (v160, saved)
- Dimmed 41 paper lanterns. StarterPlayerScripts.LobbyWelcome adds a dismissible 16-second training dummy direction and distance cue. Client-only mist, motes and 24 tumbling leaves pause outside the lobby or on role assignment. Solo check: 20 emitters active, zero leaf overlaps sampled, no leaf collisions.
- DataService selects Studio_PlayerData_v1 in Studio. Live store unchanged. [[Bugs]] #28 still open. Shibuya deferred.

### 2026-12-12: Phase 3 — Sukuna assets, role reveal, floating wheel (v157)
- **Assets wired in** from user-provided Roblox catalog items:
  - Head: `96441451632606` (Sukuna Meguna head accessory)
  - Shirt: `18731614418` (Meguna)
  - Pants: `18731616491` (Meguna)
  - Wheel: `17257802298` (Mahoraga Divine General Gold Wheel)
- **RoleService** (`ServerScriptService.Services.RoleService`): on round start, every Sukuna gets the costume (shirt, pants, head) swapped in and a floating wheel spawned above them. The wheel uses a critically-damped spring follow with gentle bob (0.6 stud amp, 1.8 Hz) and slow spin (0.4 rps). Wheel is anchored, non-colliding, and auto-destroyed when the character despawns. Assets are cached with InsertService.
- **RoleRevealUI** (`StarterPlayerScripts.Controllers.RoleRevealUI`, NEW): client-side reveal screens.
  - **Sukuna:** darken overlay → red vignette (UIGradient) → at the rise (1.3 s) a red flash + camera shake → "YOU ARE SUKUNA" / "THE KING OF CURSES" → fade out.
  - **Sorcerer:** light darken → blue-bordered card "YOU ARE A SORCERER" with who Sukuna is → fade out.
  - **World FX (everyone sees):** red Highlight + PointLight on the Sukuna character. Burst particles at the rise. Attempts to play the SukunaReveal anim via LoadAnimation.
- **EventController** updated: now listens to `RoleReveal` remote in addition to `EventRoll`.
- **Note:** the SukunaReveal clip is keyframed in AnimClips, not Blender-baked. This is a deviation from Rule 14 (animate in Blender); logged here for tracking.
- **Tested (solo forced round, v157):** Role = Boss, Scale = 2, shirt/pants swapped, head accessory applied, SukunaWheel in Workspace with correct spring position (Y≈16). Console clean (only the expected DataStore Studio warning, Bug #28).

### 2026-12-12: Sukuna spin v2 (a reel of the players, every round)
- **The user's notes:** "The roll should be between players, either they are Sukuna or a Sorcerer, not regular 1vAll or Sukuna". It should play every round and be weighted: "the more matches they played not getting Sukuna the higher the chance, in that one server".
- **Every round,** 10 s before it starts, the server draws who becomes Sukuna.
  - Weight = 1 + 0.5 × matches completed **in this server** without being Sukuna (cap 20, so max weight 11). Chance = weight ÷ everyone's total.
  - Last round's Sukuna gets weight 0 if anyone else is in the server.
  - The counter is **per server, in memory, not saved**. It goes up for every Sorcerer in a counted round and back to 0 when the player is picked (`EventConfig.Boss.Selection`).
- **MatchService:**
  - `SetNextBoss` (spun player) plus the `NextBossUserId` attribute.
  - `SetBossPicker` fallback (weighted redraw if the spun player left).
  - The started hook now passes `Boss`.
  - The random pick is replaced.
  - `Progress.TimesSukuna` is now counted.
- **The Shibuya Incident chance** is still rolled at the same moment, and the event is activated first.
  - On a hit, the same spin ends with "SUKUNA HAS AWAKENED / THE SHIBUYA INCIDENT HAS BEGUN".
  - Otherwise: "THE KING OF CURSES / <NAME> IS SUKUNA".
- **Spin UI (`EventSpinUI` rewritten):**
  - **Cards:** player cards with avatar headshot, name and "% SUKUNA" odds; your cards have a gold edge and "YOU". Each player appears about as often as their odds.
  - **Landing:** the chosen card turns crimson with a SUKUNA stamp. Then "YOU ARE SUKUNA" or "YOU ARE A SORCERER".
  - **Header:** your odds and matches without being Sukuna, plus the Shibuya chance breakdown.
  - **Confirmation:** the Sukuna is only named if `NextBossUserId` matches, and Shibuya is only announced if `EventState` / `EventRollId` match. Otherwise "ROLL CANCELLED".
- **Tested:**
  - 100k weighted draws matched the expected odds (5 / 7.5 / 12.5 / 20 / 55 %).
  - Real round loop: spun player → `Role = Boss`, `NextBossUserId` cleared, counter reset to 0, `TimesSukuna` 1.
  - Screenshots: solo landing, and a 6-player Shibuya landing with pretend players (headshots, odds, "YOU ARE A SORCERER").
  - Console clean.
- Place saved as **version 153**. **Remind: Publish.**

### 2026-12-12: Shibuya event Phase 2 (event chance + server roll + boss spin UI)
- **New chance formula** (`EventConfig.ChanceBreakdown`, returns every step):
  1. average = eligible players' total points / eligible count.
  2. bonus = MaxBonus 25% × (1 − e^(−avg/8)): diminishing returns, never reaches its cap.
  3. population factor = min(eligible / 8, 1).
  4. chance = clamp(5% + bonus × factor, 0, 35%).
  5. The chance is 0 when the event is disabled, there are fewer than 5 eligible players, or the server is on cooldown.
- **Tested table:**
  - At 8 or more eligible players, adding players changes nothing. 5 players get 62.5% of the bonus.
  - avg 0 → 5%, 1 → 7.9%, 4 → 14.8%, 8 → 20.8%, 16 → 26.6%, 25 → 28.9%, even 1000 → 30% (never guaranteed).
  - The random generator matched its odds (5% / 20% / 35% → 4.96% / 20.09% / 34.90% over 100k draws).
- **New `Services/EventService`:** rolls once per intermission, 10 s before the round (`MatchService.OnBeforeRound`, new hook).
  - One server random number decides. On success `EventState = "Activated"` and `EventRollId` are set **before** clients are told.
  - The server builds the reel itself: card order, landing card and landing offset. The share of Sukuna cards follows the real chance, and failed rolls get a near miss.
  - It sends the `EventRoll` remote with a shared start time.
  - No duplicates: one roll per intermission, no roll while an event is activated or running, cooldown of 20 min and 2 rounds.
  - Round start (new `OnMatchStarted` hook) → `Running`, and the eligible players' points are spent. Round end → cleared. Aborted intermission (new `OnRoundAborted` hook) → cancelled and the cooldown given back.
- **New client `EventController` + `EventSpinUI`:** plays exactly the server's reel.
  - Look: charcoal plate, crimson SUKUNA (宿儺) cards vs steel NORMAL ROUND cards, gold marker.
  - Motion: 6.5 s quartic slow-down with ticking clicks and a wobbling marker.
  - Success: red flash and shake, "SUKUNA HAS AWAKENED" / "THE SHIBUYA INCIDENT HAS BEGUN".
  - Failure: "NORMAL ROUND".
  - Success is only shown if the replicated attributes confirm it; otherwise it shows "ROLL CANCELLED".
- **User request:** Shibuya will be built **2x bigger**. `EventConfig.Arena.SizeScale = 2` (520 × 520); spawns and veil radius (280) are already doubled.
- **Tested in play:**
  - Forced success: activated before the spin, the second roll was refused, Running at round start, points spent, cleared at the end.
  - Next intermission on cooldown: no roll.
  - Forced failure: normal round, no state.
  - Spoofed success packet with no activation: the UI showed ROLL CANCELLED.
  - Screenshots of the success landing taken. Console clean.
- Role assignment is **not** done (waiting for approval). Place saved as **version 151**. **Remind: Publish.**

### 2026-12-12: Save system + Shibuya event Phase 0 (inspection) and Phase 1 (config + match progression)
- **Phase 0:** read-only inspection of the whole place. Report: [[Shibuya Sukuna Event - Phase 0 Inspection]].
- **Save system (new `Services/DataService`):** one DataStore record per player (`PlayerData_v1`, key `u_<UserId>`).
  - Session lock (`Lock = { Session, JobId, Time }`, 180 s timeout, refreshed by the 60 s autosave). Loads wait for another server's lock and take it over after 6 tries or once it is stale. A server that lost the lock stops saving.
  - Failed loads give TEMPORARY data that is never saved, so it can't wipe real progress; the player is told.
  - Saves: autosave, on leave (releases the lock), BindToClose, and `SaveNow` after a match is credited.
  - Schema `Version` + reconcile (new fields are filled in on old saves).
  - Saves `Classes` (owned, equipped, locked, spins, lucky spins, cash), `Progress` and `Stats`.
  - **Studio:** API access is OFF, so DataService uses an in-memory stand-in with the same code path (see [[Bugs]] #28).
- **ClassService now persists:** the profile IS `data.Classes`. It waits for the data to load, drops classes that no longer exist, and dev overrides never lower a real balance.
- **New `Shared/EventConfig`:** every event setting in one place, plus `Validate()` and the formulas `BossHealth`, `BossDamageMultiplier`, `ChanceFor`.
  - Settings: chance (base 5%, +1% per average point, max 35%), progression, eligibility (5 players), duration (7 min max), cooldown (20 min and 2 rounds), Sukuna health/damage scaling, phase threshold 50%, rewards, arena spawns (centre 0,0,3500), veil (radius 140), boss selection rules.
- **MatchService:** every round gets a unique id (`MatchId` attribute).
  - `OnMatchCompleted(info)` fires once per round. `Counted` follows `EventConfig.Progression`: at least 60 s and at least 2 players at the start; timeouts count.
  - `OnParticipantLeft` hook; `IsParticipant`, `GetMatchId`.
  - Studio-only `ServerStorage.DevTools.MatchDebug` (force or end a round, simulate a leave).
- **New `Services/MatchProgressService`:** credits completed rounds, server-side only.
  - +1 event point per completed round, capped at 25. Saved `RecentMatchIds` plus an in-server set block duplicates.
  - Leavers and rejoiners are never credited for that round. Hourly cap of 12. Idle decay (3-day grace, then -1 per day, anchor moves so days are never charged twice). Optional leave penalty (off).
  - `SpendForEvent` (for Phase 2), `GetEventChance` and the `EventChance` / `EventEligible` attributes.
  - Player attributes `MatchesCompleted` and `EventPoints`.
- **Fixed** [[Bugs]] #27 (YukiService never started).
- **Tested in play (all pass):**
  - 3 s round: not counted.
  - Completed round: 0 → 1 point and saved.
  - Replay and re-credit of the same id: ignored.
  - Leave mid-round, then rejoin: participant false, 0 points, `MatchesLeft` +1.
  - Hourly cap: round 3 credited, round 4 gives 0 points.
  - Decay: -3 after 6 idle days, second pass 0, within grace 0.
  - Release save clears the lock; reload works.
  - Fresh foreign lock: load refuses and our save is refused (LostLock).
  - Stale lock and last-try steal: load OK.
  - Console clean.
- **Not tested yet:** the real DataStore, because Studio API access is off.
- Place saved as **version 149**. **Remind: Publish.**

### 2026-12-10: Garuda v2 (lifelike model, red-dot eyes, 20% smaller) + Yuki moveset rework (server-driven)
- The user's notes:
  - Rework Yuki; make Garuda more lifelike, show the red eyes (they never showed on the old model), a little smaller so he curls into a ball, keep the idle animation.
  - Eyes were too big: they should be red dots inside a black circle.
  - New kit from the pasted master prompt: Returning Kick, Star Rage: Mass, Whip, Constriction.
- **Garuda v2 model:** new smooth 20-sided skull + curved prongs (Blender), model asset `97832906058944`, palette image `84905264084307`. The old model is backed up at `ServerStorage.Garuda_v1_backup`. `GarudaFollower` scales it by `GS = 0.8`; loop, wave and idle are unchanged.
- **Eyes:** separate neon piece `GarudaEyes` riding on the head (asset `82650488746225`): a small red dot inside a black circle per side. Verified in play.
- **New shared data:** `Shared.YukiData` holds every number (damage, cooldowns, timings).
- **New server module `Services/YukiService`** (started from Main; `MoveService` hands Yuki's casts to it). States: Idle, TransformingIntoBall, BallReady, Traveling, Returning, TransformingIntoWhip, Whipping, Constricting, Recovering. Cooldowns are published as player attributes `CdEnd_<moveId>`; the hotbar reads them (`ServerCd = true` in ClassData). Death / class change / leaving cancels the sequence, the buff and any restraint.
  - **1 Garuda: Returning Kick:** ball forms (0.35 s), kick 12 dmg, ball returns, recast window 1.8 s, second kick 16 dmg; the 13 s cooldown starts after the whole sequence.
  - **2 Star Rage: Mass:** 8 s, 20 s cooldown; M1 5 -> 7 (`CombatService` reads `StarRageUntil`); no stacking, no speed change. Yuki's base M1 is now 5 per hit.
  - **3 Garuda: Whip:** 15 s cooldown, 16 dmg, 150 degree horizontal sweep, range 18, one hit per target.
  - **4 Garuda: Constriction:** 23 s cooldown, single target, restrained 1.5 s, 4 x 5 = 20 dmg. `StatusService.Clear` added for cleanup.
- **Client:** `GarudaFollower` got a pose layer (`SetPose` ball / whip / coil, `ReleasePose`; head arrives first, body wraps in behind). New `Shared.YukiFX` draws the server's `YukiFx` events (hooked in `GarudaController`). New R6 clips in `AnimClips.Moves` (keyframe tables, **not Blender-baked yet**, a deviation from Rule 14): GarudaReturningKick, GarudaReturningKick2, GarudaWhip, GarudaConstriction.
- **Old moves:** Crushing Strike, Binding Assault and Mass-Enhanced Kick are gone from the kit; their MoveVFX / AnimClips entries still exist, unused.
- **Verified (server numbers, in play):** kick 12 then 16, recast works, cooldown after sequence; Rage M1 5 -> 7, 8 s, 20 s cd, no refresh; whip 16 once and spam rejected; Constriction 4 x 5, WalkSpeed 0 during, cleared after.
- **NOT yet verified visually:** Studio was minimized, so no 3D screenshots of the ball / whip / coil. Check the ball size, whip crescent orientation and coil radius by eye.
- Place saved as version 145. **Remind: Publish** for players to see it. Blender scene saved to `Assets/Garuda/GarudaV3.blend`.

### 2026-12-10: R6 animation master standard added to the vault
- The user's notes: analyze the pasted "Professional Roblox R6 Character Animation Engine" instruction and put it in Obsidian.
- New note [[TRAIN - R6 Animation Master Standard]] (References/): structure, distilled requirements, how it maps to rules 11-15, tensions to resolve, per-attack template, QC checklist, starting timings (marked as a proposal), takeaways. Listed in [[References Index]].
- Takeaway: the master standard is the quality bar; delivery stays Blender -> `BlenderClips` -> `RigAnimator` (Rule 14), not published KeyframeSequences.
- Next: run its QC checklist on the Todo + Yuki M1s and try a Sukuna 3-hit light combo under it.
- No game or place changes this session (nothing to save or publish)

## 2026-12-09 (session 41): shouldered AR aim, body follows the mouse, AR run fade, stuck-trigger fix
- The user's notes:
  - The AR hold looked bad. Bring it to the shoulder, lean into the stock, aim down the sights, off hand on it.
  - The body follows the mouse while the AR is up. The hands don't move with the mouse.
  - Use the same run fade as the six-shooter.
  - Don't worry about collision; the hands must meet the gun.
  - The legs looked crab-like and spread out. Walk really slow when shooting.
- **AR mount:** the AR is now welded to the RIGHT ARM (`AR_HAND_C0` = (0, -0.95, -0.36), grip in the fist) instead of the torso mount.
- **Shouldered aim:** the procedural Rifle stance (`RigAnimator.RifleHold`) replaces the ARHold and ARFire clips.
  - The values were solved numerically in Studio using the real Motor6D geometry: left hand 0.03 studs from the handguard, barrel dot 0.999 with the facing.
  - Torso turned 70 degrees right (bladed), neck turned back +66 and tipped down onto the stock.
  - Right arm (80, -10, -72), left arm (124, 50, 11).
  - The legs turn with the bladed body (`rifleFollow` uses the RigAnimator `_follow` path), and their steps are 60% shorter while the rifle is up.
- **Mouse follow:** while the AR is up and not faded, the local client calls `face()` toward `aimDir` every frame and sets Humanoid.AutoRotate = false, then restores it. The hands don't pitch with the mouse (user).
- **Run fade:** `st.arAlpha` fades the AR over 0.55 s while running, and the trigger is blocked until it's back. Verified: Transparency 1 at run speed 28, 0 after stopping.
- **Shooting slow:** AR shots set `ShootSlowFactor` 0.3 (really slow); MovementController uses it in place of 0.55.
- **Fixed:** the trigger could stick when a mouse-up was lost, and the AR would fire by itself. `MaiGun.Trigger(down, "mouse")` now releases itself if MouseButton1 isn't actually pressed.
- **Fixed:** the session 41 spawnBig rewrite briefly dropped `weld.Part1`; caught in testing.
- Debug-only attributes: `DbgFaceLock`, `DbgRifle`.
- Saved as **v137**. Remind the user to **Publish**.

## 2026-12-09 (session 40): two-handed aim shot, run fade, AR drop + rocket fixed
- The user's notes:
  - Shoot with both hands up, with recoil, and transitions that flow.
  - The raise into the aim should be slowish, and she can't shoot during it.
  - Shooting while walking reset the animation every shot, so the walk looked frozen.
  - Running with the gun looked goofy: fade the gun out while running and back in after, with no shooting during the fade or while it's gone.
  - The AR didn't drop when empty, and the rocket had no projectile.
- **Fixed:** [[Bugs]] #26, which was behind both the AR and rocket bugs.
  - The session 38/39 recoil helper `gunKick` used `wrists`, which was declared further down MaiGun, so it was nil there.
  - Every shot threw "attempt to index nil with Instance" inside `kickback`.
  - That aborted the rest of the shot code: the AR loop never reached `finishAR` or the server shot, and the rocket never sent `GunShot("Rocket")`.
  - Fix: `wrists` and `setAlpha` are forward-declared above the per-frame loop.
  - Verified in play: a full 30-round mag empties, the AR drops into MaiGunRuntime and the revolver returns. The rocket body and trail fly.
- **Two-handed aim (procedural):**
  - `MaiGun.Fire` sets the character attribute `GunAimUntil`. The `RigAnimator` aim layer (`gunAim`) raises both arms to `AimHold` (pitch 88, roll 58; hands meet, gap measured at 0.01) over 0.32 s and lowers over 0.45 s, 1.3 s after the last shot.
  - The wrist aim (pitch 10, yaw -58, 0.25 forward) points the barrel straight ahead; it was solved in Studio.
  - A click while raising fires once the aim reaches 0.97 (`st.pendingShot`); further clicks during the raise are ignored.
  - There's no per-shot clip any more (MaiShot is no longer played), so the legs keep walking.
  - Recoil: the gun spring plus `KICK.M1`, which now kicks both arms plus the torso and neck.
  - Remote clients set `GunAimUntil` on GunFx M1, so everyone sees the aim.
  - Verified: clicks at 0, 0.1 and 0.7 s gave 2 shots; the click during the raise was ignored.
- **Run fade:**
  - While running (gunRun > 0.5) the held six-shooter fades out over 0.55 s and back in when she slows.
  - One per-frame place now sets the revolver's visibility: `max(outAlpha, runAlpha)` (outAlpha is dropped or reforming).
  - `canShoot` is false while runAlpha > 0.
  - While running the gun arm uses the normal run arm.
  - Verified: running at 28 the revolver has Transparency 1 and a click doesn't fire; after stopping it's back to 0.
- Saved as **v134**. Remind the user to **Publish**.

## 2026-12-09 (session 39): smoother gun transition, calmer walk and run, free arm, Kamo's bow back
- The user's notes:
  - The gun "randomly shifts" when pressing W.
  - Slow down the transition from the low hold to the up position.
  - Running arms "aren't straight" and the character shakes too much.
  - The walk still looks goofy.
  - Mai's non-gun hand doesn't move when walking or running.
  - Kamo's bow is missing.
- **RigAnimator v5 gait (everyone):**
  - The arms swing straight forward and back with no roll wobble (constant 5 degree relax).
  - Smaller shoulder turn (5), torso roll 1.5, bounce 0.05, and no hip-pitch rocking.
  - The run leans 12 degrees with bigger strides and arms pumping from +14. Measured torso roll while running: under 1 degree.
- **Mai's gun blend:**
  - New eased weights on the animator: `gunUp` (rate 4/s, about 0.6 s) and `gunRun` (rate 6/s). All arm blends are slerps (`lerpJ`) instead of Euler Vector3 lerps; the Euler lerps caused the odd in-between "shift".
  - MaiGun's wrist reads the same `anim.gunUp` and `anim.gunRun`, so the gun and the arm move together. Measured: at most about 7 degrees per frame through the transition.
  - The free hand leaves the gun as she starts walking and swings or pumps like everyone else's. Measured: -20..+28 degrees walking, -26..+68 running (it was about 0 before).
- **Fixed:** [[Bugs]] #25, Kamo's bow missing. The `Weapons.KamoBow` template had the same WeldConstraint problem as #23. Every template in `ReplicatedStorage.Weapons` now uses explicit `PartWeld` Welds. Verified: the bow shows on his back.
- Saved as **v133**. Remind the user to **Publish**.

## 2026-12-09 (session 38): Shift to run for everyone, Ctrl for shift lock, livelier walk, Mai's gun holds
- The user's notes:
  - The dropped six-shooter still showed in her hand.
  - Make the walk more lively, with the gun and in general.
  - Move the gun up and forward in the hand so it looks held.
  - Shooting while walking or running slows you.
  - Shift is run, Ctrl is shift lock.
  - Running and the gun should blend smoothly.
  - Every character can run with the same animation, Mai with her gun stays close to it.
- During the session the user changed the hold twice:
  - First: "both hands down, between the legs".
  - Then: "when she starts walking return to the up position but move it down a little".
- **Fixed:** [[Bugs]] #24. The revolver stayed visible after she dropped it.
  - Hiding used `LocalTransparencyModifier`, which Roblox's camera resets every frame for anything inside the character.
  - MaiGun now hides and fades with `Transparency` (`setAlpha`, with each part's base stored in a `BaseT` attribute).
  - Verified: the held revolver reads Transparency 1 while the AR is out, and the prop drops.
- **New `Controllers/MovementController`** (added to `Client` CONTROLLER_ORDER):
  - Hold Shift (or gamepad L3) to run at 28; walking is 16. On mobile there's a RUN toggle button.
  - The server's WalkSpeed is the base: it only multiplies a normal base, so slows and stuns win.
  - Speed eases in and out.
  - The player attribute `ShootSlowUntil` (set by MaiGun on M1 and AR shots) drops speed to 0.55x and stops the run.
  - Ctrl is shift lock. The new PlayerModule uses the Input Action System: `StarterPlayer.PlayerModule.InputContexts.CameraContext.MouseLockSwitchAction` Keyboard{Primary,Secondary}Binding are set to Left/RightControl. The old BoundKeys fallback is kept.
  - Tested: Shift gives WalkSpeed 28 with no mouse lock; a shot drops it to 9, then it eases back to 27.8; Ctrl gives MouseBehavior LockCenter.
- **RigAnimator v4 walk and run (all characters):**
  - Springier bounce, bigger shoulder turn and arm swing, and a hip pitch on each step.
  - `runF` now goes from 18 to 26 studs/s. The run leans in, takes longer strides and pumps the arms.
  - Debug: the character attribute `DbgVel` fakes the speed on an anchored rig for Studio checks.
- **Mai's six-shooter stance** (procedural, `GunStance = Pistol`):
  - **Standing:** two-handed low hold. Both hands meet in front of the hips, and the gun hangs straight down between the legs.
  - **Walking:** gun back up beside the head, a little lower than before (arm 114 degrees), bobbing and rocking with the stride, free arm calmer.
  - **Running:** the gun arm pumps low and forward, the muzzle stays ahead, and the free arm pumps.
  - All three blend by walk and run weight.
- MaiGun:
  - `HAND_C0` changed to (0, -1.08, -0.3): the grip sits in the fist and the frame rides above the knuckles.
  - New wrist layer: pitch is 10 degrees standing, 44 walking and 48 running, plus a -26 degree yaw while standing so the barrel hangs straight. It eases to 0 whenever a clip plays (shots and moves aim along the arm) and stacks under the kick spring.
- Hold changed again from the user's photo refs (`References/Media/Mai Guns v2/mai-hold-ref-1/2`) and "don't turn the body, just make both hands meet in the middle, don't worry about collision":
  - **Standing:** both arms reach down and forward (pitch 34) and roll in (58) until the hands meet in the middle (measured gap 0.01 studs). No body turn. The wrist (pitch 50, yaw -46) aims the muzzle forward and 25 degrees down; those angles were solved numerically in Studio.
  - **Walking:** gun up beside the head. **Running:** run arm. Unchanged.
  - Tuning hooks (Studio only): character attributes `DbgLowHold` (Vector2) and `DbgWrist` (Vector2).
- Saved as **v130**.
- Follow-up, "move the gun forward a bit in the hands and point downwards more":
  - The standing hold slides the gun 0.4 studs forward along the barrel (`HOLD_FWD`, part of the wrist layer).
  - The muzzle now points 45 degrees down. The wrist was re-solved to pitch 26, yaw -54.
  - Saved as the next version after v130. Remind the user to **Publish**.

## 2026-12-09 (session 37): Mai guns v2 (low-poly cartoon remodel, feel pass, gun walks)
- The user's feedback on Mai v1:
  - No camera recoil.
  - The AR looked bad with its "double mag" and needs one big mag.
  - Make every gun more low-poly and cartoony.
  - Chamber rounds should be grey with a gold striker pin; gold rounds stay fully gold.
  - The sniper bipod was trash; then it was removed entirely.
  - The sniper stock should be longer and "10x better".
  - The rocket launcher needs two open ends.
  - Kickback should feel lively.
  - Add different walk and run animations while she holds a gun.
  - Mai drops her six-shooter whenever she conjures another gun.
  - After a move gun is dropped, the six-shooter fades back into her hand over 1 s, and she can't shoot until it's back.
  - Screen shake should be VERY minimal and grow a little with gun size.
  - Shot regen is now 5.6 s.
- The user sent new references for the revolver, AR-15, sniper (Barrett / .50 cal, then a Beretta Corvus for the mag) and rocket (AT4 / LAW / RPG-22): [[REF - Mai Guns v2]].
- `Assets/Guns/guns.py` v2 to v8 (renders in `Assets/Guns/renders/v3_*` to `v8_*`):
  - New helpers:
    - `prism()`: extrudes a side-profile polygon, so stocks and mags have real silhouettes.
    - `bar()`: a strut stretched between two points.
    - `tube(... r_out2, r_in2, liner)`: flared and open tubes with a dark inner sleeve.
    - `Gun.scale`.
  - **Revolver:** stainless frame, fluted round cylinder, full-length underlug, vented rib, red front sight, curved wood grip.
  - **AR:** black AR-15 with a flip rear sight, an A-frame front sight, an M-LOK slotted handguard, ONE curved mag and a collapsible stock.
  - **Sniper:** black/gunmetal; skeleton stock built from extruded profiles (comb, strut, open triangle, tall butt, recoil pad, cheek riser). No bipod. The mag went through several iterations and is now Corvus-style: short, boxy, grey, flush, slight slant, sitting deep in the gun. The pistol grip is longer.
  - **Rocket:** AT4-style. Open at both ends, thick mid body, octagonal flared rear bell and front cap, tan straps, yellow band, pop-up sights.
  - Asset ids:

    | Gun | Asset id |
    |---|---|
    | Revolver | 118471553980705 |
    | AR | 74714445247606 |
    | Rocket | 110313920065717 |
    | Sniper (final) | 106268367231822 |

  - Templates were rebuilt in `ReplicatedStorage.Weapons.Mai`. The v1 models are kept in `ServerStorage.MaiGunsOld`.
  - Muzzles:

    | Gun | Muzzle | Other |
    |---|---|---|
    | Revolver | (0, .36, -1.78) | |
    | AR | (0, .43, -2.31) | |
    | Sniper | (0, .4, -4.32) | |
    | Rocket | (0, .5, -2.4) | Backblast (0, .5, 1.89) |

- **Feel (`MaiGun`):**
  - Camera recoil is removed. A tiny jitter shake remains (degrees): M1 .16, AR .2, Sniper .42, Rocket .55, explosion .9.
  - Lively kickback:
    - A weld spring on the gun: it snaps back and the muzzle flips up, then it springs home with overshoot.
    - New `RigAnimator:Kick()`: underdamped body recoil on the arms, torso and neck, on top of any clip.
- **Six-shooter flow:**
  - `spawnBig` drops a copy of the revolver, which free-falls and fades like the move guns.
  - `dropBig` calls `revolverBack()`: the revolver fades in over `Config.Mai.RevolverBack` (1 s) with a cursed-energy outline, then a snap sound.
  - `Fire()` is blocked until the revolver is back. The server mirrors this with `st.revolverAt` (DropAt + 1 s - 0.15).
- **Gun walks (`RigAnimator`):** a new character attribute `GunStance`, set by MaiGun.
  - `Pistol`: low-ready gun hand that barely swings, gun shoulder bladed forward, free arm swings. When running, the gun arm tucks up, the torso leans in and the free arm pumps.
  - `Rifle`: shorter leg swing. Hold clips with `walkSway` (ARHold 1, ARFire .6, MaiShot .7) get the walk's torso bob and sway, so the gun bobs every step.
  - Note: this is procedural, like the rest of the locomotion. It extends the JJS walk and is not a Blender clip.
- Chamber UI: normal rounds are grey (150,153,160) with a gold primer; gold rounds are fully gold.
- Config: `RegenTime 5.6`, `RevolverBack 1`, `DropAt` for AR .35, Sniper 1.92 and Rocket 1.34.
- Fixed: [[Bugs]] #23, gun parts floating away from the hand (WeldConstraint offsets). The templates now use explicit `Weld`s (PartWeld).
- Tested in Play:
  - Revolver welded correctly, pistol idle and walk poses, chamber UI colours.
  - AR summon drops the revolver and fires.
  - No console errors.
- Also tested: Heavy Sniper via the real key. The six-shooter drops as a prop, she kneels with the sniper, it drops and lies on its side, and the revolver fades back. No console errors.
- Sniper final asset: 106268367231822 (MaiSniperV8).
- Saved as **v125** (v122 before this work). Remind the user to **Publish**.

## 2026-12-09 (session 36): Mechamaru removed, Mai Zenin added, Kamo reload
- Mechamaru was removed from every script; backups remain in ServerStorage.
- **Mai Zenin** (Uncommon) was added:
  - **M1:** revolver shots from a 6-round chamber with server-side ammo (MaiChamber, MaiIdx).
  - **Secret 5th move:** each round has a 15% chance to be gold, which does double damage.
  - **Move 1, Assault Rifle:** 30 rounds, full auto, then she drops it and it fades over 3.7 s. 20 s cooldown.
  - **Move 2, Rejuvenation:** a full reload with a fast-spinning chamber UI. 12 s cooldown.
  - **Move 3, Heavy Sniper:** kneel, one 45-damage shot, stand, drop. 35 s cooldown.
  - **Move 4, Rocket Launcher:** shoulder-fired homing rocket, 70 damage plus 25 splash. 40 s cooldown.
- New and changed scripts: `MaiService` (server), `MaiGun` (client), `BlenderMoves` clips (`Assets/Animation/mai_anims.py`), guns (`Assets/Guns/guns.py`), and the gun SFX atlas.
- **Kamo:** a 5 s blood reload after every 4th M1, with an animation and a bar.
- No auto-aim for Kamo's bow or Mai's guns.
- Fixed: [[Bugs]] #22, the rocket orbiting the target. Homing is now distance-scaled, with a 3.5 stud capture radius.
- Saved as **v120**, then **v122**.

## 2026-12-09 (session 35): v5 rubber-band punches, Yuki hand-plant kick, two engine fixes
- The user reviewed v4:
  - Yuki's spin kick was good, but she should **plant her hands** to show weight, and it did "a weird 180 twice" at the end.
  - A missed 4th M1 made every character do "a weird stomp".
  - The punches looked like **swings**. They must be **rubber bands** (new **Rule 17**, lesson 0 in [[TRAIN - Animation Lessons (read before animating)]]).
- New file: `Assets/Animation/combos5.py`. Bake: `baked_v5.json`.
- Changed: every punch is a rubber band:
  1. Start down.
  2. Tilt and pull back, with the arm leading and the body following.
  3. Loaded creep.
  4. A 2-frame cannon release straight at the target.
  5. Overshoot, then settle.

  The other hand comes forward on the load and yanks back on the release.
  - **Todo:** R straight, L straight, R uppercut, then a heavy L straight finisher (long load).
  - **Yuki:** L straight, R body shot, L uppercut.
- Changed: Yuki's 4th is now spin, dive, **both hands planted on the floor**, a mule kick straight back into the target, a held kick, then she pushes up off her hands and finishes the turn to face front.
- Fixed: [[Bugs]] #20, the double 180 flip. `RigAnimator.lerpJ` blends rotations (slerp) instead of Euler numbers. This affects every fade and mask in the game.
- Fixed: [[Bugs]] #21, the stomp on a missed finisher. The `Whiffed` clip no longer plays on a miss. The finisher's own follow-through plays, and the miss lock still applies.
- Fixed in the Blender tools: planted R6 feet now slide out along the floor instead of driving through it (`r6_ik.solve_leg`). Hit events land on the first frame at or after contact.
- Yuki's gaps are now 0.42 / 0.42 / 0.42 s. Todo's are unchanged.
- Checks: checksum matches, the worst joint step is 109 degrees in one frame, no console errors, and a full combo for both classes was played on the dummy.
- Saved as **v114**. Remind the user to **Publish** after approving.

## 2026-12-09 (session 34): Todo + Yuki M1s rebuilt from scratch (v4: IK feet, one spline, overlap)
- The user asked Claude to redo the M1s on its own, using the training lessons ("try to invision what gets the person there and create the fluid movements").
- New Blender tooling in `Assets/Animation/`:
  - `r6_ik.py`: planted **IK feet**; the root sinks on its own when the stance gets wide; one **cubic spline** through the whole combo; arms lag the torso by 0.025 s and the head by 0.05 s.
  - `combos4.py`: both combos, written as key poses.
  - `v4tools.py`: contact sheets with colour-coded limbs and a dummy target.
  - Bake: `baked_v4.json`. Renders: `renders/v4/`.
- **Aoi Todo:**
  1. Right hook: the arm swings out wide and crashes into the target.
  2. Left hook.
  3. Right uppercut from a dip.
  4. Heavy left straight: long coil, big step-in, held impact. No kick.
- **Yuki Tsukumo:**
  1. Left straight, chambered at the hip.
  2. Right body hook.
  3. Left uppercut (the user asked for this).
  4. Spinning back kick: pivots on the left foot, leans away, and the right heel drives straight back into the target. The spin carries on round to face front (no reset).
- Every hit runs load, release, a 2-frame strike, overshoot, settle, then a slow drift that becomes the next hit's load (Rule 13). The free arm pulls back to the hip, and guards stay low (no raised hands).
- Changed: clip lengths and gaps.
  - Todo clips: 0.53 / 0.50 / 0.53 / 1.17 s. Gaps: 0.48 / 0.45 / 0.48 s.
  - Yuki clips: 0.47 / 0.47 / 0.50 / 0.83 s. Gaps: 0.42 / 0.42 / 0.45 s.
  - Hit events land when the fist arrives (torso contact + 0.025 s).
  - `SWING_LIMB` for Todo is now R, L, R, L.
- Checked:
  - Baked data checksum matches.
  - No joint flips (fixed the arm solver, see [[Bugs]] #18).
  - In Play, the kick foot sits 2.2 studs in front of the hips at waist height, the same as in Blender.
  - No console errors.
- Playtest only: the user's Korblox leg was removed (and the avatar reset) so the leg work is visible. This is not saved in the game.
- Saved as **v112**. Remind the user to **Publish** after approving.

## 2026-12-09 (session 33): studied the user's 6 animation training videos
- The user put together training videos after being unhappy with the Todo/Yuki M1s. All 6 were studied frame by frame (contact sheets and zoomed sequences). The narration was transcribed offline (rough).
- Added: [[TRAIN - Animation Lessons (read before animating)]], the hub with every lesson and a pre-show checklist, linked from [[00 Start Here]].
- Added one note per video:
  - [[REF - TRAIN Combo Research 1 (battlegrounds M1 tutorial)]]
  - [[REF - TRAIN Combo Research 2 (Blender punch combo walkthrough)]]
  - [[REF - TRAIN General Animation (12 principles, Devgrams)]]
  - [[REF - TRAIN Heavy Attack (Black Flash look)]]
  - [[REF - TRAIN Combat System Inspiration (Arczi)]]
  - [[REF - TRAIN Weird Cutscene Move (iai slash)]]
- Media: all 6 videos, frame sheets and rough transcripts are in `References/Media/Training/` (Rule 16: every video goes in the vault).
- Biggest finding: the reference workflow uses **IK legs** (feet planted while the torso twists), **torso first, then arms, then head**, and **anticipation, fast strike, overshoot, settle**. Our rig is FK-only, which explains the stiff, arm-only look.
- No game changes this session (Studio closed, last save v110).

## 2026-12-08 / 09 (session 32): Todo + Yuki M1s copied from the cyan/purple videos, then a weight pass
- Changed: **Aoi Todo** and **Yuki Tsukumo** M1s rebuilt from the user's two new JJS clips (cyan trail = Todo, purple trail = Yuki), keyed in Blender. Full breakdown + the user's feedback: [[REF - Video M1 Copies 2 (Todo cyan, Yuki purple)]].
  - v108: first copy (`refcombos2.py`). Todo: right hook, left hook, wide left, right hook finisher. Yuki: left straight, right low hook, left low punch, finisher.
  - v109: Yuki's finisher corrected to a **spinning back kick** (the user: "yukis is a spinning back kick ... on the last m1"; I had misread her foot as a fist).
  - User review (2026-12-09 00:00): too stiff, only the arms move; Todo 1-3 look like slaps; Todo 4 turns into a flourish kick; Yuki 3 must be an uppercut; Yuki 4 returns to a weird position; hands raise for no reason. New **Rule 15**.
  - v110: weight pass (`refcombos3.py`): legs twist with the torso, step-in + sink on contact, head follows, other arm pulls back, hooks land in front, Todo 4 = heavy punch, Yuki 3 = uppercut, back kick turns the whole body. **Not play-tested before the user stopped the session. The user is not happy with the M1s yet and will train Claude.**
- Added: the striking limb **glows** like JJS (`CombatController.M1_GLOW`: Todo cyan, Yuki purple, a `Highlight` on the limb) with a wider trail.
- Added: `Config.Combat.ClassGap` + `GapFor(class, i)`: per-class time between presses (Todo 0.52/0.55/0.55 s, Yuki 0.48/0.55/0.48 s), used by client and server.
- Fixed: arms spinning a full circle in one frame. See [[Bugs]] #16.
- Vault: Rules 15 and 16 added to [[00 Start Here]]; all reference videos copied into `References/Media/`.
- Saved as **v108**, **v109**, **v110** (Studio closed after v110). Remind the user to **Publish** once the M1s are approved.

## 2026-12-08 (session 31): Garuda modelled + animated in Blender, circling Yuki
- Added: **Garuda**, Yuki's shikigami, built from the user's 9 reference images and fully modelled and animated in Blender (Rule 14). See [[Garuda]].
  - Bone serpent: skull with a black and orange eye on each side and twin snout prongs, 34 plated vertebrae, crystal blades, forked tail. About 3.8k tris.
  - It circles any **YukiTsukumo** player like a dragon, close in, rising and dipping 3 times a lap. A wave ripples nose to tail, and it banks into the turn and trails her when she runs.
  - Runtime: `Shared.GarudaFollower` + `Shared.GarudaPath` (generated bake) + `Controllers.GarudaController`. 0.037 ms per frame, distance LOD, no collision.
  - The two Garuda moves send the companion away while the gold attack version is out (`MoveVFX.companionAway`).
- Fixed during the build (my own review passes):
  - Vertebrae separated into beads toward the tail → spacing now scales with vertebra size.
  - Blocky side stubs and box "handles" on the skull → rounded plates and a smooth crown.
  - Zebra stripes in Roblox → palette rebuilt at 256 px. See [[Bugs]] #15.
  - The snout pointed too far in at her → the head's inward glance is now capped small.
- Paused (the user switched tasks): the **video M1 copies**. Progress is in [[REF - Video M1 Copies (A and B)]].
  - Also fixed `r6_anim.key`: quaternion keys now stay in one hemisphere, so limbs no longer swing the long way round.
- Saved as **v105**.

## 2026-12-08 (session 29): M1s authored in Blender (Rule 14)
- Added: **Rule 14** in [[00 Start Here]]: always animate with Blender unless the user says otherwise.
- Added: Blender R6 animation pipeline, see [[Blender Animation Pipeline]] (`Assets/Animation/`).
  - `r6_anim.py` builds an R6 rig (6 joint empties + coloured parts) that uses the exact RigAnimator pose convention, keys poses with real Blender easing (snap/drift/bounce), samples it back and renders preview strips.
  - `combos.py` authors each class's M1 chain as **one continuous action**, cut at the hits, so each clip ends on the exact frame the next one starts (Rule 13).
- Changed: **M1 v6** for Todo, Yuki and Mechamaru is now the Blender bake. It lives in the generated module `ReplicatedStorage.Shared.BlenderClips` (30 fps, every frame keyed linear), and `AnimClips` swaps it in at the bottom. v5 stays as the fallback if the module fails to load. **Noritoshi is untouched.**
  - Todo: 0.40 / 0.40 / 0.47 / 0.83 s, hits at 0.13 / 0.13 / 0.13 / 0.37
  - Yuki: 0.43 / 0.43 / 0.53 / 1.00 s, hits at 0.13 / 0.13 / 0.13 / 0.47 (axe kick)
  - Mechamaru: 0.37 / 0.37 / 0.40 / 0.73 s, hits at 0.13 / 0.13 / 0.13 / 0.33 (side kick)
- Verified in play: fists land about 3.4 studs straight ahead of the root, and the kicks extend forward (the axe kick chops down). Saved as **v101**.

## 2026-12-08 (session 28): M1 v5 from the user's JJS tutorial video
- Analysed the whole 16:37 video (a Moon Animator tutorial building a JJS R6 M1 combo). Wrote the timeline, a frame-by-frame breakdown of the finished combo and the principles to [[REF - JJS R6 M1 Animation Tutorial]]. Contact sheets are in `References/Media/JJS tutorial/`.
- Changed: **M1 v5** for Todo, Yuki and Mechamaru (`AnimClips` "M1 v5" block). **Noritoshi is untouched** (bow shots, per the user).
  - Each hit goes: wind-up with the hand cocked high by the head, SNAP to full extension, HOLD + DRIFT the impact, then rebound through an open-arm guard bounce into the next wind-up (Rule 13: no resets).
  - The whole body moves: twist 40-60°, forward pitch 20-35°, a big drop, the rear leg kicked back about 60°, the off arm tucked back.
  - Hit 3 is a deep low lunging body blow, which flows straight into the finisher's **charge** (hunched, forearms crossed over the face). That charge explodes into the finishing kick; the stun-kick rule is kept.
  - **Todo:** full power. Right straight, left straight, low blow, charge into a push-kick.
  - **Yuki:** heavier and about 12% slower with deeper drops. Heavy right straight, **overhand hammer** (the tutorial's 12:36 heavy), the deepest low blow, charge into an axe kick.
  - **Mechamaru:** crisp and mechanical, about 12% snappier, with less lean and shorter holds. Right straight, left straight, low lunging double palm, charge into a thruster side kick.
  - Fixed: the punching arms now counter the torso twist, so the fist lands ON the target. Before, the fist ended about 74° off to the side; v3/v4 had a milder version of the same flaw. Verified: the fist direction is (−0.19, −0.26, −0.95), straight ahead.
  - `Config.Combat.Gap` is now 0.34 / 0.34 / 0.40 (JJS cadence, so the impact hold can be seen).
- Saved **v100**.

## 2026-12-08 (session 27): M1s flow into each other (Rule 13), Kamo shoots, more OOMF
- Added **Rule 13** to Start Here, in the user's words: M1 animations must flow into each other and never reset to a position.
- Changed: **M1 v4 flow chains** for all 4 classes (`AnimClips`, "M1 v4" block).
  - Hit k goes wind-up, IMPACT, overshoot, follow-through, and each follow-through IS the next hit's wind-up. A right punch ends twisted left, which is the load for the left hook.
  - No guard pose between hits; the body only eases back to idle after the last hit or when you stop.
  - **Todo:** right straight, left hook, heavy right, push-kick. Deeper lunges (up to 1.05 studs), 58-64° corkscrews, the off arm thrown back.
  - **Yuki:** heavy cross, spinning backfist, rise into a double-hand hammer smash, axe kick. The heaviest and widest set.
  - **Mechamaru** (was stiff): full-body diagonal chops right and left, a lunging double palm, a thruster side kick.
  - **Hit-stop** (JJS): when a hit connects, the swing nearly freezes for 0.065 s (finisher 0.1 s), on everyone's screen.
- Changed: **Noritoshi's M1s are BOW SHOTS.**
  - Three rapid shots, where each release recoil is the next nock and the stance shifts every shot (standing, stepping back, low crouch).
  - Shot 4 is a charged **power shot**: a long heavy draw, the body leans back, then a huge recoil slides him back. It stuns like the other finishers, and a miss still means can't-walk.
  - Aim: mouse on PC, screen centre on mobile/controller (and when the mouse is off-screen). Light aim assist snaps to a target within 14°. He turns to face the shot.
  - Glowing blood arrows (`MoveVFX.Arrow`) fly at 230 studs/s with a trail and fire from the bow; the string draws on every shot.
  - Server: a spherecast along the validated aim (80-stud range), with damage applied when the arrow arrives (`Config.Combat.Ranged`; damage 6/6/7/13).
  - Tested on the dummy at 18 studs: 6, 6, 7, then the power shot with the stun applied.
- Saved **v98**.

## 2026-12-08 (session 26): JJS influence pass
- **Rule 12: always take influence from JJS (Jujutsu Shenanigans)** for combat feel, animations and VFX.
- Changed: **M1 punches v3, JJS-style: the whole body moves.**
  - Wind-up: a big coil away.
  - Impact: the body lunges low over the front foot, with a long step and the rear leg driving back. The torso corkscrews about 45-60° and leans 20° forward, the off arm swings back for balance, and the punching arm crosses toward the target.
  - Then a follow-through and a loose recoil.
  - Hooks pivot the whole body. The lunge step is faster (19, finisher 26).
  - Todo is now: right straight, left hook, heavy right, push-kick.
  - Checked frozen at impact in play.
- Changed: **hit sounds are now SLAPS** (a band-limited skin crack, a fleshy smack and a low thud; no click).
  - **Punch whooshes are lower and airier** (centre around 540 Hz) and quieter in game (0.3, finisher 0.45).
  - New atlas `78970044711979` (Roblox status: Reviewing). The `SFX` slices were updated. Preview: `Assets/Audio/M1_sounds_preview.mp3`.
- Changed: **Noritoshi Kamo's bow animations, made lively.**
  - M1 1: a wide bow sweep (coil, full-body lunge, the bow scythes across).
  - M1 3: a crouch that explodes into an overhead bow smash.
  - M1 4: a crouch, then a higher 360 heel kick.
  - **Piercing Blood:** he steps back into a side-on archer stance with legs wide and leans into the draw (the string really draws). On release the recoil kicks the body back and the string hand flies off.
  - **Crimson Binding:** a snap quick-draw, then a two-handed yank back on the blood ropes.
  - **Blood Edge:** three alternating full-body lunging slashes.
  - Checked in play: the archer stance with the bow and the beam coming from the bow.
- Changed: **match HUD v2** ("waiting for players" plate). It's in the lobby-sign style: dark gradient, steel edge, gold accent, Oswald.
  - "WAITING FOR PLAYERS" with animated dots, one pip per player needed (count 1/5), and a breathing gold underline.
  - Countdowns are big gold numbers that turn red and pulse in the last 10 s.
  - Announcements slide in on their own plate with a red accent.
  - Scales down for phones and hides during the roll cutscene.
- Changed: **walk v3, JJS-style swagger.** Slightly hunched, with a bigger arm swing that goes further forward than back and trails the legs, the shoulders turn with the stride, weight rocks side to side, and there's a springy bob. The turning fix from v2 is kept.
  - JJS's own animation file can't be used: Roblox only plays animations owned by the game's creator. This is a recreation of the style.
- Saved **v96**.

## 2026-12-08 (session 25c): cutscene arms, per the user's photos
- Changed: in the **roll-screen stance**, the arms now hang naturally at the sides ("regular facing"). The retarget twist and outward angle are gone (`CutscenePlayer.ARM_REST`).
  - The end of Emerge blends into the same rest pose (`ARM_REST_BLEND`), so the switch to Stance doesn't pop; verified that the arm positions match exactly.
- Changed: **flying up over the portal**, the arms were "in my neck": R6 shoulders sit at the top of the torso and the head is 2 studs wide.
  - Emerge from about 2.9 to 6.3 s: arms swing 28° down and the shoulders slide 0.6 studs out, eased in and out.
  - Checked numerically: the inner end of each arm is at x 1.12 to 1.22, clear of the head (x ≤ 1). The below-shot in play shows the arms wide and clear.
- Saved **v94**.

## 2026-12-08 (session 25b): roll cutscene fixes for R6
- Fixed: on the roll screen, R6 players stood **inside the water**. R6 humanoids report HipHeight = 0, so the stand height came out 2 studs short. CutsceneController now measures the legs on R6. This also fixes the exit teleport after the roll screen, which was 2 studs low. Checked in play: standing on the portal surface.
- Changed: during the **fly-up** (Emerge about 2.9 to 4.4 s), the arms' **Y pose is wider**: each arm swings about 15° further out from the head, eased in and out (`CutscenePlayer.ARM_SPREAD`).
  - A first try widened the roll-screen stance arms by mistake; that was reverted.
- Saved **v91 / v92**.

## 2026-12-08 (session 25): R6 only, fluid animation, theme music, SFX, Kamo's bow, M1 combos
- **Changed: the game is R6-only.** Everyone spawns as `StarterPlayer.StarterCharacter` (an R6 rig).
  - New **AvatarService** (server) dresses that R6 body in each player's own avatar: clothes, accessories, face and colours.
  - Fixed: StarterCharacter's PrimaryPart was Head, so any `PivotTo` teleport sank players 1.5 studs. It's now HumanoidRootPart.
  - The training dummy was rebuilt as R6.
- Added: **fluid procedural animation** for every character. **Rule 11: always fluid animations unless told otherwise.**
  - `Shared.RigAnimator` writes Motor6D.Transform each frame. There are no uploaded animation assets and nothing to replicate.
  - The default Animate script is blocked by an empty `StarterCharacterScripts.Animate`.
  - `Controllers.CharacterAnimController` gives every player and the dummy an animator.
  - Locomotion: idle breathing; a stride-synced walk where the feet don't skate; jump/fall; landing squash.
  - Action clips use Catmull-Rom interpolation and fade in from the body's current pose, so combos flow together.
  - Legs stay planted when the torso twists, except during spin kicks (`legsFollow`).
  - Far characters update less often (mobile).
  - **The user disliked the walk, and specifically the turning**: v2 is calmer, has no lean into turns, and turning no longer reads as sideways or backwards steps.
- Changed: **the domain cutscene was copied to R6** (`Shared.CutsceneClipsR6`, generated). For every frame, the R15 pose is rebuilt and each straight R6 limb is aimed from the shoulder or hip at where the R15 hand or foot was. Arm direction error is 0.
  - CutscenePlayer picks the R6 clips automatically. The goo, drips and hand camera are mapped to R6 parts.
  - The walk animator pauses during the cutscene.
  - Checked in play: the splash shot and the final stance look right.
- Added: **theme music**, "No Hesitation" (best part).
  - The song was cut to one seamless 126.09 s loop, found at the exact repeat point. Asset `101275398402481`.
  - `Controllers.MusicController` loops it, fades in on join, ducks under the cutscene, and has a ♪ mute button on the left edge.
  - Volume: the user asked for 50% quieter and then 40% quieter again, so it's now **0.105**.
  - Roblox audio moderation: **Reviewing** at upload time.
- Added: **combat SFX**. 26 sounds were synthesized in Python (`Assets/Audio/combat_sfx_synth.py`) and packed into ONE atlas upload, `133822745528926`, played as slices with PlaybackRegion (`Shared.SFX`).
  - All 16 moves now have sound timed to their VFX; explosions and mass impacts carry their own sounds.
  - M1s have swing, hit and metal-hit sounds.
- Added: **Kamo uses a bow**. It was modelled in Blender (recurve, black limbs, red grip wrap, gold fittings; asset `114541972423786`) and lives at `ReplicatedStorage.Weapons.KamoBow`.
  - `Shared.KamoBow` (local, purely visual): the bow hangs on his back and moves to his left hand when he attacks. The string (two Beams through a Nock attachment) really draws back to his right hand.
  - Piercing Blood fires from the drawn bow; Crimson Binding is a bow release.
- Added: **M1 combos**, 4 hits per class, flowing into each other. Hit 4 is always a finishing kick:
  - Todo: jab, cross, lead hook, push-kick
  - Yuki: heavy cross, backfist, hammer fist, axe kick
  - Mechamaru: chop, chop, double palm, thruster side-kick
  - Kamo: bow bash, palm, rising bow strike, 360 spinning heel kick
  - A finishing kick that **connects stuns and slows** the target (1.6 s, speed 4, no jump, dizzy stars and a wobble animation).
  - A finishing kick that **misses** means the attacker **can't walk** for 1 s and stumbles.
  - **Controls:** left click (PC), a round M1 button (mobile), or R2 (controller).
  - Hits are predicted locally and checked by the server (`CombatService`, `StatusService`). Clicks are buffered so mashing still chains.
  - Who can be hit: the dummy and NPCs always; players only in a match, boss vs sorcerers.
  - Numbers live in `Config.Combat`.
  - Tested on the dummy: 7, 7, 8, 14 damage, and the stun was applied.
- Changed: **punches v2** (the user said they looked stiff). Based on their boxer reference photo:
  - an orthodox stance held through the combo
  - an anticipation dip and twist before each punch
  - the arm slides from the chin out to full extension
  - hips and shoulders turn, weight shifts, a follow-through, then a fast snap back to guard
  - the other hand guards the face
  - Checked from a side view in play.
- Added: a body animation for all 16 moves (bow draw, slashes, clap, beam stance, slam and more).
- Saved **v89** (systems) and **v90** (punch v2 + pivot fix).

## 2026-12-08 (session 24): lucky spins, dev access to every class, training dummy, Blood Edge polish
- Checked: the sorcerer move work from the last session was all still in the place (ClassData roster, MoveVFX, MoveFX kit, MoveService, MoveController). No "clauderanout" file was found in Downloads; nothing was missing.
- Fixed: **MoveService was never started**: it wasn't in Main's SERVICE_ORDER, so moves only showed on the caster's screen and Boogie Woogie never swapped. Added. Swap now works on the dummy (tested: positions trade, dummy walks home).
- Fixed: hotbar showed moves in alphabetical order (3,1,2,4). UIListLayout now sorts by LayoutOrder, so keys 1-4 go left to right.
- Fixed: **lucky spins** (see [[Bugs]] #8). The server side worked; the UI made it look broken.
  - The gold "LUCKY SPINS: n" bar is now a button: tap it to do a lucky spin straight away.
  - With LUCKY ODDS selected, the big spin button reads "LUCKY SPIN (n)" in gold, and the odds toggle shows which mode is on.
  - The result toast says "LUCKY - RARITY!". It drops back to normal odds when lucky spins run out.
  - Tested: 3 lucky spins in a row, all counted as lucky, and the counter went down.
- Added: **dev access to every moveset**. `Config.Dev.UserIds = { 3350812505 }`; everyone in a Studio playtest counts too (`AllowInStudio`).
  - Devs own all 4 classes, get 999 spins and 99 lucky spins.
  - A **DEV class switcher** sits above the hotbar (4 chips in rarity colours). Tapping one equips that class instantly, even if locked; it goes through the `DevAction` remote and is checked on the server.
  - Remove the user id from Config to take it away.
- Added: **permanent training dummy** `Workspace.Lobby.TrainingDummy` at (-30, -350), the open corner of the plaza by Daily Spins, facing the spawn.
  - Canvas-fabric R15 rig with wrapped hands and a red sash, on a slate and gold base disc, with a "TRAINING DUMMY / Test your moves here" sign in the lobby sign style.
  - Root anchored, 1000 HP, auto-heals. The `DummyReset` script inside it walks it home 2.5 s after it's moved (Boogie Woogie).
  - Collision: the area was clear. **Remove it only when the user asks**: delete the TrainingDummy model (everything is inside it).
- Changed: **Blood Edge** is bigger. Crescents are about 2x the size, with a dark outer layer, a longer blade with a hot edge and a trail, and a 3rd wide finisher slash with an impact star and a small shake.
- Added: `MoveVFX.Paused` debug flag (freezes mesh animations for screenshots).
- Remotes list now also creates MoveCast, MoveFx and DevAction up front.
- Saved **v81** (lucky / dev / dummy / MoveService) and **v83** (Blood Edge).
- Problem: Studio's MCP screenshots and video capture started timing out mid-session. Output says the Assistant plugin version changed: **restart Studio**.

## 2026-12-08 (session 23): polished orbiting streaks
- The user DOES want orbiting parts around the portal; the old ones just looked bad.
- Added: **OrbitFX** (Blender, asset 139102947986372): smooth, tapered crescent water streaks with a lens cross-section, arched like a wave lip, each with a 3-droplet trail.
  - Two rings: OrbitInner (9 white streaks, spin 0.95) and OrbitOuter (11 pale-cyan streaks, spin 0.6), turning the same way as the vortex.
  - Stored in `CutsceneFX.Portal` and driven by PortalFX's SPIN table.
- Changed: at the user's request they sit further out. Radial scale 1.3 (inner radius about 14, outer about 16); `OrigSize` / `OrigCFrame` attributes keep the unscaled values.
- Test video `Emergence_test8.mp4`, no errors. Saved **v75**.

## 2026-12-07 (session 22): no spinning pieces around the portal
- User feedback: the spinning pieces around the portal looked bad.
- Removed:
  - the old dashed `Domain.Swirl` marks; they're now hidden locally during the cutscene and roll screen, and restored in Finish
  - the broken white Foam strips (hidden)
  - the spin on the cyan Rim and the Pool
- Added: a static white surf crest (Blender WaveRing) on the rim, gently heaving. The outward-rolling white wave rings stay. The swirl inside the black vortex itself stays.
- Test video `Emergence_test6.mp4`, no errors. Saved **v74**.

## 2026-12-07 (session 21): sound fade + Blender white water
- Changed: about 1 s after the roll menu opens (0.3 s delay + 1 s fade), every cutscene sound fades to 0 and stops. Before, the water kept looping quietly. Tested: water_loop reaches 0 and stops.
- Added: **WhiteWaterFX** (asset 90011752487386), made in Blender, in `ReplicatedStorage.CutsceneFX.Water`:
  - WaveRing: a white crest with foam clumps (unit radius)
  - SplashJet: 11 water tongues with droplets
  - Droplets: a dome of 36 drops
- Changed: `PortalFX` uses them.
  - Ripples are now rising white wave crests that roll outward and settle (they used to be flat decal rings).
  - `Splash()` adds the jet and droplet meshes (shoot up and out, droplets fall, fade).
  - Sprite spray cut to 18 × power, using the droplet texture instead of the snowflake-looking splash.
- Test video `Assets/DomainFX/Emergence_test5.mp4`, no errors. Saved **v73**.

## 2026-12-07 (session 20): cutscene sound effects
- The user asked for synthesized sound effects (option 2). Ripping audio from the anime YouTube clip was declined: it's copyrighted and Roblox moderation flags it.
- Added: 8 sounds generated in Python (numpy/scipy; script in vault `Assets/DomainFX/sfx/synth.py`) and uploaded as Audio. IDs are in `ReplicatedStorage.CutsceneFX.Sounds` attributes:
  - vortex_open 122292762075685
  - fall_whoosh 91815895887894
  - water_loop 119567421503864
  - hand_emerge 113571808031773
  - burst_splash 91048554041644
  - launch_whoosh 70720616586339
  - land_splash 126337904166112
  - goo_drips 90291173791814
- Wired into `CutsceneController` with `sfx(name, volume, speed, looped)`, non-positional:
  - lobby: vortex opening and fall
  - domain: water loop (quieter under the roll screen), vortex, hand, burst, goo, launch, fall and landing
- Test: all 10 cues fire, no errors. The sounds were still "Reviewing" in Roblox moderation, so they're silent until approved. Saved **v72**.
- Note: the user doesn't like the cube/shard debris (see [[Domain Emergence]]).

## 2026-12-07 (session 19): domain emergence cutscene v2
- Request: turn the 10 Toji "invades the domain" screenshots ([[REF - Domain Exit (Toji)]]) into the domain-entry animation, made in Blender, with VFX for the black portal and moving water.
- Added: Blender VFX meshes.
  - **DomainPortalFX** (asset 84623552356114): pool, funnel, swirl arms, light streaks, cyan rim, foam, rays, splash crown.
  - **DomainGooFX** (120687803831243): goo head cap, goo arm sleeve, drop.
  - Both in `ReplicatedStorage.CutsceneFX`.
- Added: 5 particle/decal textures (droplet, splash, ripple, streak, spark). Image IDs are in `CutsceneFX.Textures` attributes.
- Added: animation made in Blender on an R15 mannequin (`Assets/DomainFX/DomainEmergence.blend`).
  - Clips: Emerge 7.8 s, Fall loop, Stance loop.
  - Baked into `ReplicatedStorage.Shared.CutsceneClips` (compact 12-bit data, checksum-verified).
- Added: `Controllers/CutscenePlayer`. It plays the clips by writing joint Transforms (AnimationConstraint or Motor6D).
  - **Fixed bug:** the old cutscene used KeyframeSequenceProvider, which only works in Studio, so its animations most likely never played in the live game. See [[Bugs]] #7.
- Added: `Controllers/PortalFX` covers the vortex, ripples, spray, sparks, splash crown and light.
- Changed: `CutsceneController` rewritten (same API). Old version in `ServerStorage.Backups.Cutscene_v1`.
  - Lobby: the vortex opens and he falls in.
  - Domain:
    - A: top-down vortex.
    - B: a hand breaks the black water (head hidden, body lifted 1.2 studs).
    - C: inverted burst, goo dripping and falling off, splash crown, white flash.
    - D: top-down launch with arms spread.
    - E: fall, crouch landing, stance on a black puddle; the roll screen opens.
- Tests: 4 playtest videos (vault `Assets/DomainFX/Emergence_test1-4.mp4`).
  - Fixed along the way:
    - The Blender funnel renders inside-out in Roblox, so a flat black Neon core is used instead.
    - Light rays were too opaque.
    - Goo was reflective and looked blue.
    - Spray was too big.
    - The hand was hidden under the surface.
  - No errors.
- Saved **v69** and **v71**.

## 2026-12-07 (session 18): lanterns only around the edges
- Changed: hanging lanterns now frame the slab only. Saved **v65**.
  - 16 poles: x ±38 on 6 rows down the sides, plus (±20,-340) and (±20,-434).
  - Strings run down both sides and across the south (entrance) edge. The north edge runs from the corners to x ±20, leaving the middle open so the torii and Main Hall stay clear.
  - 41 lanterns, 10 lights. Collision check: 0 hits.
- The sides sit at x ±38, not at the slab edge (±56), because the crates, wheel, shop zone and donate pad take up the real edge there.
- Backup: the v2 layout (whole slab) is in `ServerStorage.Backups.HangingLanterns_v2`; v1 (avenue) is in `HangingLanterns_v1`.

## 2026-12-07 (session 17): lanterns across the slab + stronger wind
- **Mistake:** a build script with an infinite loop froze and crashed Studio. Nothing was lost (v62). Added rule 10 to [[00 Start Here]].
- Changed: hanging lanterns now cover the whole concrete slab. Saved **v63**.
  - 18 poles: x ±38 on rows z -340/-358/-378/-398/-418/-434, plus x ±12 on rows -340/-358/-420.
  - Strings run down the outer columns and across rows -340/-358/-419, with a star over the seal.
  - 107 lanterns, one about every 5 studs; 21 lights; lowest tip y 9.8.
  - Collision check: clear. The old layout is in `ServerStorage.Backups.HangingLanterns_v1`.
- Fixed: trees "not moving". The wind only runs in Play mode, and it was too subtle (about 0.4 studs). Saved **v64**.
  - New values: TreeLean 2, TreeGust 5, new TreeSway 1.8 (constant slow sway), ShrubGust 6, ShrubSway 2.5, Flutter 0.6, GustSpeed 30, GustLength 110. Lantern values moved into Config.
  - Playtest: canopies now move about 0.9 studs on average and up to 1.6 studs within 4 s.

## 2026-12-07 (session 16): lanterns + plaza
- Checked the "didn't save" report: everything from sessions 12–14 **was** in the place. It most likely just wasn't **published**. See [[Bugs]] #6.
- Changed: all 12 stone lanterns are now a kasuga-doro style lantern (hex base, shaft, firebox with warm glow, curled hex roof, jewel top, moss). Built in Studio as a single union per lantern, with one invisible collider each. Old parts are in `ServerStorage.Backups.StoneLanterns_old`. Saved: **v60**
- Added: plaza paving `Lobby.PlazaPaving`: 389 flagstones, a dark granite border inside the curbs, dark edging along the walkway, a 36-stone granite ring and a red inlay around the spawn seal. Visual only; Gravel stays the floor collider. Saved: **v61**
- Added: hanging red paper lanterns `Lobby.HangingLanterns`: 10 red poles (x ±12; z -340, -357, -372, -418, -430), 5 strings across the avenue, strings along each side, and an X over the seal. 58 lanterns, 14 with lights, lowest tip at y 10 (above heads). They sway with the wind (new "lantern" kind in [[Wind]]). Saved: **v62**
- Collision: poles are clear of everything; lanterns are clear. Playtest: no errors; lanterns sway.
- Notes: Blender was closed, so all three models were built from Studio parts instead. See [[Lanterns]].

## 2026-12-07 (session 15): save problem
- User reports the Roblox work from sessions 12–14 did **not save** (shrubs, rocks, wind, wheel animation, chests/wheel/boards/roll station). Obsidian notes did save.
- Added rule 9 to [[00 Start Here]]: save after anything major, verify the save, commit Team Create script drafts, log it right away, remind to publish.
- Plan: reopen the place, check what's missing, restore it (assets are already uploaded, so no Blender rebuild needed), saving after each step.

## 2026-12-07 (session 14): chests, wheel, boards, roll station
- Changed: crate chests, pads, Donate stand (offering box), leaderboards (notice boards), wheel frame and Roll Station pavilion rebuilt in Blender. See [[Stations and Roll Station]]
- Added: [[Wheel Spin]] client animation (idle → eased 3–5-turn spin → rest; pointer ticks, chasing bulbs); removed old server WheelSpin tween
- Tested: roll pad through the new pavilion → domain → back ✓; no script errors
- Saved: place version 57

## 2026-12-07 (session 13): rocks + wind
- Added: 13 rock types modelled in Blender (boulders, mossy, slabs, stepping stones, standing stones, clusters, feature stone). See [[Rocks]]
- Added: 159 rocks placed (38 courtyard, 121 hills), embedded + slope-tilted, 0 overlaps; big courtyard rocks are solid
- Added: [[Wind]] system: all trees + shrubs lean one way with travelling gusts (client-only, phone-friendly). Tunable in `Config.Wind`
- Saved: place version 56

## 2026-12-07 (session 12): shrubs
- Added: 14 shrub variations modelled in Blender (round, hedges, tall, cloud-pruned, azaleas, white flowers, fern, boxwood). See [[Shrubs]]
- Added: 209 shrubs placed (111 courtyard, 98 outside) with collision checks, 0 overlaps
- Saved: place version 54

## 2026-12-07 (session 11): every lobby building revamped
- Changed: Pagoda, Gatehouse, WestHall, EastHall, Kura, Shop, Walls and both red torii rebuilt in Blender (same footprints, same style, polished). See [[Lobby Buildings Revamp]]
- Optimized: lobby buildings 941 parts + 109 SurfaceGuis → 274 parts
- Added: reusable tools: Blender helper library + `ServerStorage.DevTools.BuildingSwap` (marker placement, swap, precise overlap check). See [[Building Revamp Pipeline]]
- Changed: wall caps unified to slate blue (were mixed blue/black/green)
- Fixed: 2 courtyard trees nudged off the new wall cap
- Tested: gate/walls block, steps & verandas walkable, torii passable; roll pad → domain, shop UI, shop sign/lights all OK
- Saved: place version 53

## 2026-12-07 (session 10): building revamp starts
- Changed: **MainHall rebuilt in Blender**: curved roofs, rafters, brackets, lattice shoji; same footprint. 533 parts + 70 SurfaceGuis → 45 parts. See [[MainHall Revamp]]
- Added: invisible colliders from the old hall; old hall backed up to `ServerStorage.MainHall_OLD_Backup`
- Fixed (during build): v1 body was 2.8 studs too far forward. Caught by the walk test; v2 uploaded
- Tested: stairs, wall, balcony rail; overlap check clean (ground contact only)
- Added: [[Building Revamp Pipeline]] for the remaining buildings

## 2026-12-07 (session 9)
- Fixed: 2 courtyard trees were standing on the stone plaza (one hid the CRATES sign). Moved onto grass: (29,-406)→(114,-403), (-39,-396)→(-56,-468)
- Placement rules now also: trunk ≥10 studs off the plaza, ≥18 studs from any sign
- Precise collision re-check of all 241 trees: 0 overlaps, 0 on stone

## 2026-12-07 (session 8): big optimization pass
- Changed: trees darker (new shared 512² textures)
- Optimized: 225 out-of-reach trees → low-poly LODs (~820 tris), no physics/shadows, streaming imposters; tree tris 760k → ~240k
- Optimized: Domain + Island no longer Persistent, so 0 domain parts loaded in the lobby; CutsceneController updated (CenterPosition attribute)
- Optimized: CanTouch off on ~2,200 parts, shadows off on ~2,100 small/decor parts
- Added: PerformanceController (turns off DoF + SunRays on phones / low graphics)
- Fixed: GreenTree was unanchored; canopy now non-collidable like the rest
- Tested: roll pad → cutscene → domain → roll screen → back to lobby → shop all working; 0 overlaps, 0 floating
- Details: [[Performance]]

## 2026-12-07 (session 7)
- Added: `Workspace.BackgroundForest`: 197 trees in 60 natural clusters on the hills (240–740 studs out), incl. 4 umbrella trees on hill shoulders
- Skipped steep slopes (normal.Y < 0.8) and kept the road from spawn to the gate clear (|x| < 35)
- Collision re-check of all 241 trees: 0 overlaps, 0 floating
- ⚠️ Performance: ~241 trees × ~3.15k tris ≈ 760k tris total. Test on mobile; consider StreamingEnabled / fewer far trees / impostor LODs

## 2026-12-07 (session 6)
- Added: uploaded 8 trees to Roblox (IDs in [[Tree Variants]]); templates in `ServerStorage.TreeTemplates`
- Added: 44 trees in `Workspace.ScatteredTrees`: 2 umbrella landmarks by the gate approach, 16 small trees in the courtyard, 26 big trees ringing the walls
- Collision: every tree checked against buildings, walls, paths, bamboo, lanterns + each other. 0 overlaps, 0 floating. Kept clear: spawn, shop, roll pad, Hakari, gate entrance
- Trunks collide (Hull), canopies don't (players walk under/through)
- Fixed: Studio screenshot hang was a hidden "Modifying packages" dialog
- New rule in [[00 Start Here]]: always check collision

## 2026-12-07 (session 5)
- Added: reference [[REF - Umbrella Blossom Tree]] (shape only)
- Added: new landmark tree **TreeUmbrella** (~3.15k tris, green), see [[Tree Variants]]

## 2026-12-07 (session 4)
- Changed: optimized all 7 [[Tree Variants]], ~7.1k to ~3.15k tris each; FBX files re-exported; 7k backup kept

## 2026-12-07 (session 3)
- Added: 7 tree variants (Tall, Wide, Leaning, Young, Lumpy, TwoTier, Ancient), same colors, see [[Tree Variants]]
- Added: `Assets/` folder + [[Assets Index]]; .blend saved for the first time as `GreenTree_Variants.blend`

## 2026-12-07 (session 2)
- Fixed: domain teleport + roll GUI + shop GUI not working (see [[Bugs]] #1–#3)
- Changed: `ServerScriptService.Main` now starts ClassService, RollService, LobbyNPCs
- Restored: `ReplicatedStorage.Shared.Remotes` (Remotes.Get + RemoteEvents folder)
- Added: `Config.Roll` section; Config.Match set to MinPlayers 5 / Intermission 45

## 2026-12-07
- Added: vault set up (Start Here, Game Idea, Bugs, Changelog, Systems, Scripts, References, Inbox)

<!-- Template:
## YYYY-MM-DD
- Added:
- Changed:
- Fixed: (link to [[Bugs]])
- Notes:
-->

### Shibuya crossing first pass, supersedes the orb arrival
- ServerStorage.Maps.ShibuyaArena contains the Blender layout and CityVeil. ArenaBuilder remains the fallback. Previous blockout in ServerStorage.Backups.Crossing_Blockout.
- SukunaArrival uses a street tracking shot and a quiet stare. Shared.BlenderSukuna updated. Source and R6 export under Assets/ShibuyaCrossing. Solo Studio tested, unpublished.

### Shibuya West
- 729 studs across (90% of 810), 24 separate architectural designs, empty central avenues, perimeter skyline. Studio additions include lettering and street lighting. Previous map under ServerStorage.Backups.District_810. Source in Assets/ShibuyaCrossing/West.
- Halo holds steady heading with spring follow and bob. Solo tested and saved without publishing.

### Shibuya towers
- WestBeforeTowers archived. Same 729 stud crossing with 24 towers, 32 billboard graphics and 24 vertical signs. Blender source in Assets/ShibuyaCrossing/Skyline. SurfaceGui graphics and lights are Studio additions. Solo playtest and road clearance checks passed. Saved without publishing.

### R15 veil walk
- VeilActor and ReplicatedStorage.SukunaAssets.ArrivalR15 present the intro locally. R6 stays authoritative for gameplay. No pull strands or halo bob. Blender and in-place KeyframeSequence in Assets/ShibuyaCrossing/R15. Solo tested, saved without publishing.
