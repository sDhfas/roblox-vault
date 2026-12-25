---
tags: [home]
game: "Cursed Throne: Jujutsu Showdown"
updated: 2026-12-25
---
# 00 Start Here — Cursed Throne: Jujutsu Showdown

> [!important] Claude: read this note first, every chat, before doing anything else.

## What the game is
- **One-line pitch:** Jujutsu Kaisen boss-vs-team game: one player is Sukuna, the rest are sorcerers.
- **Genre:** JJK PvP / class roll
- **Target players:** 
- Full details → [[Game Idea]]

## What's done
- [x] **THE GAME IS PUBLIC** (2026-12-25, 13:00, place version 655): [[Changelog]]. https://www.roblox.com/games/92799164919819/ . Tested on Roblox's real servers with the user's main account: both maps, both bosses, shop, code, group gift, saving, AFK world, no error. New way into the class spin (out of the pool, floats down; **no flip and no superhero landing, he does not want them**). Only players of 16 and older for now. **Still open: [[00 Start Here#What's next|the list below]].**
- [x] **Ready for the upload** (2026-12-25, morning, place version 649): [[Changelog]]. Game page with name, text, codes (CHRISTMAS is new) and his own thumbnail, 3 players start a round, five lucky spins for joining the group, **the game belongs to the group Cursed Throne Studios now**, no alcohol in any picture, rating form sent (Moderate). **Still open: [[00 Start Here#What's next|the list below]].**
- [x] **The order for the release** (2026-12-24, place version 629, **not published**): [[Changelog]]. Sorcerer Killer with his fists, Kagari in white and black, [[Boss Balance|big balance update]], [[Admin Panel]], [[Style Slots and Lucky Spins|four slots, spins, lucky spins]], [[Leaderboards and Champions]], [[Phone Layout]], [[Map Check 2026-12-24|maps checked]]. Lucky spins and slots are on sale on Roblox, every gamepass has an icon and a description. **Still open: a round with real people, a real phone, a purchase with real Robux.**
- [x] **Evening order: Sorcerer Killer and Kagari** (2026-12-24, place version 594, **not published**): [[Changelog]]. Kagari walks up with the head and draws from her back, both stand and walk alike, one weapon at a time with digestion, the staff in three pieces, flash step, throat stab, no late sounds. **Names of Kagari, katana, staff and dagger: `ReplicatedStorage.CHANGE_NAMES_HERE`.** Waiting for the user's look.
- [x] **The big overhaul before the release** (2026-12-24, place version 582, **not published**): [[Night Report 2026-12-24]]. Lobby faster and closed, Grand Patron out, **[[Kagari]]** as the boss of the quarry, **[[Sorcerer Killer - Weapons]]** (new strokes, three abilities per weapon, keys Z X C), Kamo, Mai, Reggie, Mechamaru, Yuki, Kashimo and Sukuna's entrance reworked, **[[Only Bosses Stun]]**, no boss has a second phase, **the spin draws the map and the map decides the boss** ([[Boss and Map Reel]]), **[[Options Card and Guide]]**. Tested with 3 to 6 clients on one PC. Waiting for the user's look.
- [x] **[[Quarry Map]]** (2026-12-24, place version 509, **not published**): a second map for the rounds, the quarry from the user's four pictures. Three levels, cave under a huge overhang, fallen stone beam, daylight. Rounds draw between city and quarry, the Shibuya Incident stays in the city. Dev button MAP under FORCE START. Waiting for the user's look.
- [x] **[[Four New Classes]]** (2026-12-23, place version 403, **not published**): Ryu Ishigori, Hajime Kashimo, Choso, Mechamaru, 16 moves, own M1 combos, in the class roll. Waiting for the user's look.
- [x] **Optimization night** (2026-12-23, versions 379 to 384, **not published**): `optimization/final-report.md`. Rounds survive errors, limits against cheaters, less work for server and phones.
- [x] **[[Shop System]]** (2026-12-23, place version 454, **not published**): 5 release bundles, 12 gamepasses, 6 Gold packs, promo codes at the very bottom, a locker, emotes (B), finishers, titles and name colors. All 23 products exist on Roblox with the user's prices.
- [x] **[[Donation Box]]** (2026-12-23, place version 467, **not published**): a shrine box with the user's own chain dagger stuck in the lid, on the donate pad, six amounts from 10 to 5,000 Robux, the TOP DONATORS board works. MOST WINS and ROUNDS SURVIVED are still empty signs.
- [x] **[[Aura System]]** (2026-12-23, place version 420, **not published**): 20 auras, 4 crates (80 / 150 / 240 / 400 Robux, the first one is free for everybody), a meter that fills from damage to Sukuna, G turns the aura on. The effects are decoration only, the bonuses do the work. Dev menu in the lobby: DEV: AURAS.
- [x] **Sukuna's cuts** (2026-12-22, place version 364, **not published**): new freestyle Dismantle (nine cuts, two backflips), new Cleave (uppercut grab, throat, careless toss), thrown bodies are ragdolls, last M1 = backflipping slash, new black and white slash effects and sounds. The v7 M1 combos of Sukuna and Yuki are in the game with it. See [[Sukuna Cuts]].
- [x] **Library** (2026-12-22, Rule 20): eight training videos studied frame by frame, five central notes in `Library/`: [[ANIMATION_PRINCIPLES]], [[VFX_PRINCIPLES]], [[REFERENCE_BREAKDOWNS]], [[ANIMATION_QUALITY_CHECKLIST]], [[VFX_QUALITY_CHECKLIST]].
- [x] **Animation engine v7 / v8** (2026-12-22, Rule 19): new Blender rig with real curves, 33 checks, new M1 combos for Sukuna and Yuki. In the game since version 364 (user: "Add those m1s to the game"). See [[Blender Animation Pipeline]].
- [x] Spiral in the lobby sky removed (2026-12-22, Bug #54)
- [x] **VFX standard set** (2026-12-22, Rule 18): [[VFX Standard (Fuga style)]]. Fuga is the minimum bar and the art style for all effects. Older effects (M1 hits, Yuki, Kamo, Reggie, Mai, Dismantle, Cleave) are below it; redo them only when the user asks.
- [x] **[[Flame Arrow]] documented** (2026-12-22). Its Blender and VFX source files came in with the sync of the same evening (`Assets/Animation/flame_core.py`, `Assets/VFX/Flame/`).
- [x] **Combat animation v6** (place version 346): Yuki's hand-plant back kick is the finisher again, new low stance, looser Sukuna punches, smooth stance to walk. See [[Combat Animation v5]]. Waiting for the user's review.
- [x] **Sukuna overhaul (2026-12-22, v345):** Fuga and World Cutting Slash completely redrawn from the anime clip and the Roblox reference as drawn cel-shaded meshes, both animations redone, small captions, camera, layered library sounds. Server unchanged. **Unpublished; needs a two-player test and a mesh permission check** ([[Bugs]] #85). See [[Changelog]] / [[REF - Fuga and WCS overhaul (2 videos)]].
- [x] **Combat animation v5** (v319, user's "Master prompt: animation overhaul"): new M1s for Yuki, Kamo, Reggie and Sukuna, all of Kamo's moves, Sukuna's idle / Dismantle / Cleave, combat stances, planted feet. Garuda moves better (same model). See [[Combat Animation v5]]. Waiting for the user's review; needs a 2-player test and a phone test. The prompt was cut off at "4.2 Sukuna": ask for the rest.
- [x] **World Cutting Slash, second pass (2026-12-21, v312):** new release (impact frames + giant arc), readable Sukuna and chant, no dead time before the cut, 8 sound layers, real aftermath. Server unchanged. Unpublished, needs a two-player test. See [[Changelog]].
- [x] **Noritoshi Kamo rework + real sounds + balance** (v308, "Project 2" phases 5-7): new Blender bow, four bow M1s, Piercing Blood / Blood Edge / Crimson Snare / Flowing Red Scale, all damage on the server. All generated combat SFX replaced with Creator Store audio + the user's own picks. Sukuna's Cleave waits for the grab sound. See [[Noritoshi Kamo]] and [[SFX Library]]. Waiting for the user's review; needs a 2-player test, a phone test and a listen.
- [x] **Reggie Star replaces Aoi Todo** (v301): thrown-knife M1s, Rental Agreement, Collateral, Pinch Hitter, Final Invoice, all damage on the server. See [[Reggie Star]]. Waiting for the user's review; needs a 2-player test and a phone test.
- [x] **Game title in the start menu** (v301), above Play / Credits. Mai's pistol charges are back to the original round look; Rejuvenation icon = voxel six-shooter chamber.
- [x] **Pixel UI + smooth intro** (v294): `Shared.VoxelSkin` skins every game screen, 29 pixel icons. Waiting for the user's review; check phone, role reveal and event spin.
- [x] **Start menu scenery** (v292): pixel shrine grounds fill the space round the shrine (`ShrineMenu.ShrineBackdrop`). Waiting for the user's review; check on a phone.
- [x] **Yuki v9** (v290): gravity = violet spiritual pressure inside a dome, grey-violet view only inside it, whip cracks at 0.42 s, kick v5. Waiting for the user's review; needs a 2-player test.
- [x] **Yuki v6** (v287): gravity = pressure beats (`gravity_press.py` meshes), kicks + whip on the new flow bake (`yuki_moves.py`), whip rolls hand to tip. Waiting for the user's review.
- [x] **Fuga v3 (2026-12-13, v284):**
  - formation animation re-authored from the anime reference (Sukuna only);
  - the column is built from Blender meshes (fluted shell, ground skirt, capsule) + a streak texture, matched to the Roblox reference;
  - audio verified untouched.
  - Unpublished. See [[Changelog]] / [[REF - Fuga v3 references]].
- [x] **Fuga pillar (2026-12-13, v277):**
  - the explosion is now one chaotic column of fire into the sky (300 studs, visible to 900);
  - anime arrow formation built from MoveFX meshes;
  - the real "Sukuna - Fuga" voice (113491080251833) and the formation fire SFX (75154004008813) from your inventory are wired in.
  - Unpublished. See [[Changelog]].
- [x] **Anime Fuga explosion (2026-12-13, v271):** rebuilt from the Shibuya clip. Cel-shaded stages: engulf → red crust → white sun → pillars, golden arc fountain, flame rivers, shards → red aftermath. New Cel* textures. Visual radius 56 (damage radius still 26). Unpublished. See [[Changelog]] / [[REF - Fuga Shibuya explosion]]
- [x] **Fuga upgrade (2026-12-13, v268):** "Fuga" subtitle over Sukuna at 1.5 s, voice slot (`SukunaData.Flame.Voice.Id` — still EMPTY, needs a clip you own), cinematic explosion (visual radius 46, damage radius still 26). Unpublished. See [[Changelog]]
- [x] **Flame Arrow revamp (2026-12-13, v264):** two-stage Blender cast (cocky ignition → bow draw → recoil release), draw 2.1 s, horizontal-only aim (SukunaAim, AimLock), real layered flipbook fire (FurnaceMaps Lick/Ball/SmokeFB/FireJet/Ember), new FlameArrowSFX atlas. Blender v4 run done. See [[Changelog]]
- [x] **Yuki v5** (v251): grounded kick (no more dancing), Blender gravity needles + glyph ring (`ReplicatedStorage.YukiFXKit`, uploads in `Assets/GravityFX`).
- [x] **Yuki v4** (v249): gravity field like [[REF - Yuki Gravity Field]] (slab ring, streaks, flares, bigger, victims' screen darkens + shakes, Yuki hasted M1s + -15% cooldowns in it), kicks + whip re-animated with tilt / hop / crunch + hitstop.
- [x] **Yuki revamp** (v247): Blender clips (Shared.BlenderYuki), cannon kick, Star Rage: **Gravity** well (pins enemies, roots Yuki 1 s), overhead lash, constriction that slithers + wraps, all VFX purple. Waiting for the user's review. See [[Changelog]].
- [x] **Sukuna slash VFX rework (2026-12-13, v246):** razor needles with white/red flicker + collapse, red slits, starbursts, glints, floor scars instead of dust; from the user's 2 videos: [[REF - Sukuna Slash VFX (2 videos)]]. Not published yet.
- [x] **UI overhaul** (v243): dark JJK / cursed-energy theme (Shared.UITheme) on the roll screen (rebuilt), skill hotbar, HUD, shop, spin, results, music, hints. Backups in ServerStorage.Backups.UI_Before_Overhaul. Server anti-cheat (v238). See [[Changelog]].
- [~] **Phase 9** done for everything testable solo (v233). Report: [[Shibuya Event - Final Report]]. **Still needs a multi-player test** + the open limitations listed there.
- [x] **Phase 7 complete** (v231): boss health bar + intro beat, two phases (BossPhaseService), phase-2 attack variants, ground warnings, scaled HP. Phase 8 systems (EncounterService etc.) audited: boss KO / timeout / Sukuna leaving all return to the lobby cleanly. Multi-client test + Phase 9 still to do. See [[Changelog]].
- [x] **Phase 8 + Sukuna walk / sprint / M1s (2026-12-13, v228):** sorcerer combat tallies, defeat + spectate, end conditions, disconnect handling, rewards; Sukuna's own Blender walk, sprint and 4-hit M1 combo (`Assets/Animation/SukunaWalk_R6.py`). See [[Changelog]]. Needs a multi-client test; re-run the Blender script to put the run + M1 actions into the .blend.
- [x] **Phase 6** spawn placement + round transition (SpawnService, MatchTransition), v207. Sukuna enters through the veil from BossSpawn. **Phase 7 (boss fight) awaits approval.** Placeholder creatures in `Assets/Placeholders/` (static, not imported). See [[Changelog]].
- [x] Dev **FORCE START** button (top right, dev users / Studio only), v202. See [[Changelog]].
- [x] **Sukuna Arrival, v181 + R6 follow-up** (replaces the scrapped Red Hour rooftop cinematic): title card → phase 1 Sukuna walks out of a veil, Blender walk-out clip, BugMan halo as the wheel, no accessories, #FFDBAC skin. [[Changelog]] · [[REF - Sukuna Arrives title card]]. Phase 4 remains on hold.
- [~] Red Hour rooftop cinematic v169: **scrapped** by the user, archived ([[REF - Red Hour rooftop]]).
- [x] Mai motion polish and action playback fix, place v165, [[Changelog]].
- [x] Walk and sprint v6, place v164, [[Changelog]].
- [x] Lobby atmosphere and training guidance, v160. See [[Changelog]]. Shibuya deferred at user request.
- [x] Vault set up (2026-12-07)
- [x] Lobby green tree model (see Green Tree Model note)
- [x] 7 tree variants made + archived: [[Tree Variants]]
- [x] Umbrella landmark tree from reference: [[REF - Umbrella Blossom Tree]]
- [x] Chests, wheel (+ spin animation), boards, Roll Station revamped: [[Stations and Roll Station]] · [[Wheel Spin]]
- [x] 13 rock types (159 placed): [[Rocks]] · wind sway: [[Wind]]
- [x] 14 shrub types, 209 placed: [[Shrubs]]
- [x] All lobby buildings + torii revamped: [[Lobby Buildings Revamp]]
- [x] MainHall revamped in Blender: [[MainHall Revamp]]
- [x] Big mobile optimization pass: see [[Performance]]
- [x] Background forest: 197 trees on the hills
- [x] 44 trees scattered with collision checks (2026-12-07): [[Tree Variants]]
- [x] Fixed roll pad, domain teleport, shop/roll GUIs (2026-12-07)
- [x] Sorcerer roster (Kamo, Mechamaru, Todo, Yuki) with 16 moves + VFX, hotbar, MoveService (2026-12-08)
- [x] **Mechamaru removed, Mai Zenin added** (gun class: revolver M1 + AR / Rejuvenation / Heavy Sniper / Rocket + secret gold rounds). Kamo has a 5 s reload after every 4th M1. No auto-aim on bow or guns (2026-12-09, session 36)
- [x] Mai guns v2: low-poly cartoon remodels from the user's refs, tiny scaled shake (no camera recoil), springy kickback, revolver drop and 1 s fade-back, Pistol/Rifle walk stances, 5.6 s regen (session 37): [[REF - Mai Guns v2]]
- [x] **Shift = run (everyone), Ctrl = shift lock**, livelier walk and real run, shooting on the move slows. Mai: two-handed low hold when standing, gun up beside the head when walking, gun run (session 38, v128)
- [x] R6-only, fluid procedural animation (RigAnimator), R6 cutscene, theme music, combat SFX, Kamo bow, 4-hit M1 combos with stun-kick finisher (2026-12-08)
- [x] Lucky spins fixed, DEV access to every class (switcher above hotbar), lobby training dummy (2026-12-08)
- [x] Garuda shikigami modelled + animated in Blender (2026-12-08): [[Garuda]]
- [x] Todo + Yuki M1s copied from the cyan/purple JJS videos, then a whole-body weight pass (v110, 2026-12-09). **The user is NOT happy with them yet**: see [[REF - Video M1 Copies 2 (Todo cyan, Yuki purple)]]
- [x] Todo + Yuki M1s **rebuilt from scratch (v4)** with IK feet, one spline per combo and torso-to-arms-to-head overlap (v112, 2026-12-09). **v5 (v114):** rubber-band punches + Yuki hand-plant mule kick. Waiting for the user's review: [[REF - M1 v4 (Todo + Yuki rework)]]
- [x] **Garuda v2 + Yuki moveset rework (2026-12-10, place v145):** lifelike Garuda with red-dot eyes, 20% smaller; server-driven Returning Kick (12/16), Star Rage: Mass (M1 5->7), Whip (16), Constriction (20): [[Garuda]] · [[Changelog]]. Server numbers verified; **visuals not yet checked by eye**

- [x] **Save system + Shibuya event Phase 1 (2026-12-12, place v149):** DataService (session-locked DataStore; classes, spins and cash now persist), EventConfig (all event settings), match ids and completion in MatchService, MatchProgressService (event points from completed rounds, anti-duplicate, anti-rejoin, hourly cap, decay): [[Save System and Match Progression]] · [[Shibuya Sukuna Event - Phase 0 Inspection]]

- [x] **Shibuya event Phase 2 (2026-12-12, v151):** fair event-chance formula, server-side roll before each round, boss spin UI (EventService, EventController, EventSpinUI): [[Event Roll and Boss Spin]]
- [x] **Sukuna spin v2 (2026-12-12, v153):** every round a reel of the players picks who is Sukuna (weighted by matches played in that server without being Sukuna); the Shibuya roll rides on it
- [x] **Phase 3 — Sukuna assets + role reveal (2026-12-12, v157):** user-provided Roblox assets (head, shirt, pants, floating Mahoraga wheel) applied to the Sukuna player on round start. RoleRevealUI: darken/vignette/flash/shake for Sukuna, blue card for Sorcerers, red world FX on boss. Wheel uses spring-follow with bob and spin. Rule 14 deviation: SukunaReveal clip is keyframed, not Blender-baked.
- [x] **World Cutting Slash revamp (2026-12-13, v253):** Blender hand-sign animation, chant captions (Scale of the Dragon / Recoil / Twin Meteors), impact frames, crescent, space split, fissure, layered sound cues with easy asset-id slots; server unchanged: [[REF - World Cutting Slash (video)]] · [[Changelog]]. Custom audio still to upload (Bugs #72)

## What's next
000000000. **After the release (2026-12-25), the game is public:**
    - A round with three real people, one of them on a phone. The user has a second account for it. Somebody who is not in the group presses YES in the group window.
    - **Ads: not yet** (user, 25 Dec 13:20: first a test with friends). Then create.roblox.com/advertise: at least 5 ad credits a day, 1 credit = 263 Robux, credits can't be turned back. He has 2,732 Robux. Show him the exact total first, the ad account and its terms need his yes too.
    - **A round keeps needing 3 players** (asked again on 25 Dec, his choice). Whoever is alone in a server can't fight.
    - Players under 16: 100 age-checked players who really play within 60 days, and a fee of 1,000 Robux that comes back after 90 days ([[Tips and Tricks]], Publishing).
    - An account in the AFK world for more than 10 minutes: is it sent into the game again and put back onto the island?
    - One real purchase with an account that is no developer, then look at the group's funds.
    - Payout 25 % Godzill0102, 75 % inthecenterofsolace: Creator Hub, group, Finances, Payouts. Roblox still blocks it for the new group (looked at on 25 Dec, after the move).
    - Take the code CHRISTMAS out after Christmas (`ServerScriptService.PromoCodes`), and its line in the description of the game page.
00000000. **Before publishing (2026-12-24):** the list with reasons is in [[Night Report 2026-12-24]], part 8.
    - Join a live server once with an account that has nothing to do with the game: does everything load ([[Bugs]] #85, #89)? For the owner's account all 2,578 meshes, 61 pictures and 151 sounds do.
    - Does saving work in a live server?
    - Questionnaire: paid random items, and violence (the cut-off head in Kagari's entrance).
    - One round with real people, one of them on a phone.
    - Listen to the new sounds (Sorcerer Killer, Kagari, Mai, Kamo). Claude can't hear them.
    - Ideas for more players and for things to sell: parts 6 and 7 of the report. Nothing of it is built, the user decides.
0000000. **Quarry map, open points (2026-12-24):** full note [[Quarry Map]].
    - The user should look at it (MAP: QUARRY, then FORCE START), then a round with several people. Only tested alone, as the boss.
    - Phone test and LOW graphics.
    - Before publishing: permissions for its meshes and pictures, together with [[Bugs]] #85 and #89. The numbers are in `Assets/VFX/Flame/quarry/asset_ids.txt`.
    - **Class for the #1 donator:** waits until the friend is done with Kurogane (user, 2026-12-23: do nothing with it for now). Then Kurogane goes to the #1 donator and the unfinished "Grand Patron" comes out of the scripts.
000000. **Shop, open points (2026-12-23):** full note [[Shop System]].
    - The user should look through it once: SHOP button in the lobby. His word on names and prices so far: "all look good".
    - Listen to the sounds of the emotes, finishers and the shop.
    - Checked as a normal player on 2026-12-23: all 12 gamepasses can be bought and work. Crates cost Gold as well now, and every round pays Gold (`EventConfig.Rewards.NormalCash`).
    - The money is called **Gold** now (user: "rename it to gold"). In the scripts and saves it is still `Cash`, leave it like that.
    - Before publishing: the questionnaire (paid random items: yes), together with the crates (00000a).
    - After publishing: one real purchase with an account that is no developer, then leave and come back.
00000a. **Aura system, open points (2026-12-23):** full note [[Aura System]].
    - Done on 2026-12-23: prices, the four products, one free Zenin crate for everybody, dev menu.
    - Before publishing: questionnaire (paid random items) and mesh permissions ([[Bugs]] #89, together with #85).
    - The user should look at all 20 auras (DEV: AURAS in the lobby) and listen to their sounds. Phone test.
    - G works again since version 420 ([[Bugs]] #97), the user's word on it: "awesome".
    - The Robux from the crates go to inthecenterofsolace's account, because the game belongs to it.
    - After publishing: look at the shop with an account that is no dev and check that saving works, before the first player pays.
00000. **From the night of 2026-12-23, for the user:**
    - **Look at Mechamaru in the game** (dev button above the hotbar). His effects were only seen in a preview, the PC's screen was off. Then the punches of all four.
    - **Yes or no:** own fighting stances for the four new classes. Ready, but they need one line in `RigAnimator`, which belongs to the other Claude. Picture and details: [[Four New Classes]].
    - Listen to the sounds of the four new classes, tell Claude which ones are wrong.
    - Flame Arrow, third body: is it loose enough now? `References/Media/Flame Arrow 3 flowing body.mp4`. Damage, 1.4x size and being stunned in the middle are tested by numbers, how a broken-off cast looks is not.
    - **Publish** (only the user does that). The aura system of the other Claude is in it too. Since version 410 its crates cost real Robux: do its questionnaire first (00000a).
    - **Yes or no:** Sukuna's and Yuki's legs without the clipping ([[Bugs]] #88). Ready, not in the game, because he approved those clips the way they are. Film: `References/Media/Legs before and after.mp4`. How to put it in: `Assets/Animation/v8/legs fixed/README.md`.
    - Then the open points in `optimization/known-issues.md`.
0000. **Sukuna's cuts, check first next time (2026-12-22):**
    - **Look at the backflip slash (4th M1) in the game.** It runs without errors and carries him back 4 studs, but nobody has looked at it in Roblox yet: the user had to go.
    - Listen to the new sounds. Test with a second player, on a phone and in a real round.
    - **Publish** (only the user does that).
    - Two Claudes work on Sukuna: the other one owns Flame Arrow (`FugaFX`, `SukunaFX`, `SukunaService`, `SukunaData`, `MoveController`, `RigAnimator`, `BlenderBossCasts`). Don't edit those without asking the user. The old Dismantle and Cleave code in there is dead and can go once Flame Arrow is merged.
    - Ask the user: should the big Dismantle slash also turn people into ragdolls?
000. **Waiting for the user's go (2026-12-22):**
    - start using the lessons from the videos on effects (first idea: M1 hit effects),
    - his answer on the look: Fuga shapes for the big things plus pixels for the small ones?
00. **Shibuya Sukuna event:** Phases 1-3 done. **Waiting on the user** for:
    - approval before Phase 4 (arena build + teleportation).
    - turning on Game Settings > Security > Enable Studio Access to API Services, so real saving can be tested.
    - **Build Shibuya 2x bigger** (user, 2026-12-12): `EventConfig.Arena.SizeScale = 2`.
    - The Kamo rework is **done** (v308, [[Noritoshi Kamo]]); Crimson Binding became Crimson Snare.
00b. **From Ac3sz: Fuga and World Cutting Slash (v345), came in with the sync of 2026-12-22.** Start at [[Changelog]], v345.
    - Play both moves with a second player. They were only ever tested solo.
    - Check the fire in a live server ([[Bugs]] #85). In Studio it shows on both PCs.
    - The `.blend` still holds the older versions of both animations: run `Assets/Animation/SukunaWalk_R6.py` in Blender once.
0. **M1 animation (2026-12-09):** before touching any animation, read [[TRAIN - Animation Lessons (read before animating)]]. Yuki punches are now **v8** (yuki8.py, v163). Todo and the original Yuki finisher are **v5**, made with `Assets/Animation/combos5.py` (rubber-band punches, Rule 17) + `r6_ik.py` (IK legs are done). Details and how to re-bake: [[REF - M1 v4 (Todo + Yuki rework)]]. Waiting on the user's verdict.
0d. **Yuki v3 (v247) awaiting review:** moves re-done in Blender (`yuki_moves.py`, Rule 14 done); tune from the user's notes; body plates on Garuda still look chunky; whole Garuda is ~4.8k tris (rule: ~3k near). Publish the place.
0a. **R6 + animation:** all character motion goes through `Shared.RigAnimator` + `Shared.AnimClips` (no uploaded animations). New clips go in AnimClips.
0. **Training dummy is permanent until the user says remove it** (`Workspace.Lobby.TrainingDummy`, delete the model). Dev access: `Config.Dev`.
0b. Mai's guns deal real damage (server-side). Other moves are still visual only: next is damage, Kamo blood ammo, Yuki stagger. Mai v2 is waiting for the user's review. Keep polishing VFX at close range (Blood Edge done).
0c. Restart Studio if MCP screenshots hang (plugin version changed).
1. Check the `Config.Roll` numbers (spins, cash, prices) are what you want
2. Hook the wheel animation to a real server-side Daily Spin reward ([[Wheel Spin]])
3. Test on a phone / Studio Device Emulator ([[Performance]])
4. **Publish** the place so players get sessions 12–19 (lanterns, wind, domain emergence cutscene)
4b. Watch the new cutscene in a live server once published ([[Domain Emergence]]); tweak shot timing if wanted
5. Next revamp idea: Domain island (9.5k parts) ([[Building Revamp Pipeline]]). Lanterns/plaza done ([[Lanterns]])
6. Fill in [[Game Idea]]

## Map of the vault
- [[Game Idea]] — the concept and core loop
- [[Bugs]] — open and fixed bugs
- [[Changelog]] — what changed, by date
- [[Systems Index]] — one note per game system (in `Systems/`)
- [[Scripts Index]] — one note per script (in `Scripts/`)
- [[References Index]] — reference images, videos and links (in `References/`)
- **`Library/`** — the central rules for animation and effects: [[ANIMATION_PRINCIPLES]] · [[VFX_PRINCIPLES]] · [[REFERENCE_BREAKDOWNS]] · [[ANIMATION_QUALITY_CHECKLIST]] · [[VFX_QUALITY_CHECKLIST]]
- [[TRAIN - Animation Lessons (read before animating)]] — what the user's training videos teach (in `References/`)
- [[Assets Index]]: 3D models and art (in `Assets/`)
- [[Inbox]] — quick ideas, sort later

## Rules for Claude (follow in every chat)
1. **Always read "00 Start Here" before doing anything else.**
2. **References:** whenever I send a reference image, video or link:
   - Save the file into `References/Media/` (links go in the note itself).
   - Create a note in `References/` from [[_Reference Template]], named `REF - <short name>`, and add it to [[References Index]].
   - **Describe** what's in it, **study** it, and **break down how it would work in Roblox**: mechanics, UI, layout, style and scripting ideas.
   - **Research** anything you don't recognise (the game it's from, how a feature is usually built) and add what you find **with sources**.
   - Add a short **"Takeaways for Cursed Throne: Jujutsu Showdown"** section.
   - **Link** the note to any related [[Systems Index|Systems]] notes (and add a backlink in those notes).
3. **After every session**, update:
   - this note (What's done / What's next),
   - [[Changelog]] (new dated entry),
   - [[Bugs]] (new, fixed or changed bugs).
4. Use [[links]] between notes; new systems/scripts use the templates in their folders.
5. Move anything sorted out of [[Inbox]] into the right note.
6. **ALWAYS check collision on anything I ask you to build or place.** Nothing may overlap buildings, walls, paths, spawns, interaction zones, or each other. Run a real overlap check (GetPartsInPart, excluding only the object itself + ground; with real shapes, see [[Performance]]). Trees/props go on grass, never on the stone plaza or in front of signs, re-check the final result, and report the numbers.
7. **Studio screenshots hanging = a pop-up dialog is blocking Studio.** Use computer use to look at the screen and close it (e.g. the "Modifying packages" warning; OK keeps changes).
8. **Performance rules:** follow the rules in [[Performance]] for anything new (no physics/shadows on unreachable things, never make big far areas Persistent, ~3k tris near / ~800 far).
9. **SAVE AFTER ANYTHING MAJOR** (user's rule, 2026-12-07). "Major" = any new/changed model, building, placement batch, script or system, or anything that took more than a few steps. After each one:
   - Save the place (save_place) **and check it worked**: note the version number it returns, and if it says Busy / NeedsUserAction / Failed, stop and tell the user.
   - This place is **Team Create**: script edits can stay as unsaved drafts. Make sure scripts are committed/saved, not just models.
   - Re-open check: after saving, confirm the change is really in the place (e.g. the folder/script exists) before telling the user it's saved.
   - Write it in [[Changelog]] right away (what changed + place version), not only at the end of the session.
   - "Saved" ≠ "published": players only see changes after the user **publishes**. Remind the user to publish when a batch of work is done.
11. **ALWAYS FLUID ANIMATIONS unless the user says otherwise** (user's rule, 2026-12-08). Every animation has anticipation, smooth easing, follow-through and fades from the current pose; no stiff snaps. The game is **R6 only**.
12. **ALWAYS TAKE INFLUENCE FROM JJS (Jujutsu Shenanigans)** (user's rule, 2026-12-08): combat feel, M1s, animations (whole body moves), hit effects and sounds. We can't use their asset files (animations/sounds belong to them), so recreate the style.
13. **ALWAYS MAKE MY M1 ANIMATIONS FLOW INTO EACH OTHER. THEY CANNOT RESET BACK TO A POSITION. THEY NEED TO FLOW INTO ONE ANOTHER.** (user's rule, 2026-12-08, in their words). How: every M1 hit's follow-through pose IS the next hit's wind-up (e.g. a right punch ends twisted left = the load for a left hook); no hit starts or ends in a fixed guard; only after the LAST hit (or when the combo stops) does the body ease back to idle.
14. **ALWAYS ANIMATE WITH BLENDER UNLESS SAID OTHERWISE** (user's rule, 2026-12-08, in their words). Pipeline: keyframe on the R6 rig in Blender (scene "R6Anim", builder `Assets/Animation/r6_anim.py`), render preview strips to check the motion, then bake to `ReplicatedStorage.Shared.BlenderClips` (generated) which RigAnimator plays. A whole combo is ONE continuous Blender action cut at the hit boundaries, so the M1s flow into each other (Rule 13). Full how-to: [[Blender Animation Pipeline]].
15. **ALWAYS MAKE THE MOVEMENTS FLOW WITH OTHER BODY PARTS** (user's rule, 2026-12-09, in their words). Arms never move alone. How:
   - The **hips and legs turn with the torso** on every punch (in Roblox R6 the legs do not follow the torso by themselves: give the leg keys the torso's yaw).
   - The **body steps in** and sinks on contact, then settles; weight shifts back on the wind-up.
   - The **head follows** the torso part of the way (eyes stay on the target).
   - The **other arm pulls back** to the hip as the punch lands (counter-motion). **No hands raising for no reason.**
   - Hits **land on the target in front** (a hook crashes into the target, it does not sweep past to the side: that reads as a slap).
   - Spins (back kicks etc.) turn the **whole body**, legs included.
16. **Write to the vault without being asked** (user, 2026-12-09: "do i have to say to write it for you to write it?"). Rule 3 notes are part of every task, not an extra step. **Every video file the user sends goes into `References/Media/`**, with a note.
17. **PUNCHES ARE RUBBER BANDS, NOT SWINGS** (user, 2026-12-09, "a very important lesson"): start down, tilt, pull back with the body following, load to the limit, then release like a cannon with the body following. The other hand is the momentum: forward on the load, yanked back on the release. Full lesson: [[TRAIN - Animation Lessons (read before animating)]] (lesson 0). **Again on 2026-12-22** ("you are still doing a slapping motion for the 2nd m1, it should be an actual punch"): a punch flies ALONG the arm, a slap flies across it. Cock the arm with the elbow behind the ribs and the fist already pointing at the target, then shoot it out in a straight line. An arm that swings round to the front is a slap. `look7.py` checks it.
18. **EVERY EFFECT AT LEAST AS GOOD AS FUGA, IN THE SAME ART STYLE** (user, 2026-12-22): "i always want that to be the minimum bar of vfx quality", "always use that weird art style of the vfx i like it a lot unless said otherwise". Drawn cel-shaded meshes played like a flipbook, flat colours, cream highlight, dark rim, impact frames. **Read [[VFX Standard (Fuga style)]] before making or changing any effect** and go through its checklist.
19. **ANIMATION ENGINE** (user's master prompt, 2026-12-22, full text: [[PROMPT - Animation Engine (2026-12-22)]]): never animate with whole-body snapshots. Every body part gets its own keys, with real curves in Blender. Look at rendered frames before calling anything good, score only with proof. **The preview rig is always the default Roblox R6 with the regular smile** (user, said twice). How: [[Blender Animation Pipeline]].
20. **LIBRARY** (user's reference prompt, 2026-12-22, full text: [[PROMPT - Reference Learning (2026-12-22)]]): read [[ANIMATION_PRINCIPLES]] before any animation and [[VFX_PRINCIPLES]] before any effect, and finish with the matching checklist. Every new video: study it frame by frame, add it to [[REFERENCE_BREAKDOWNS]], merge the lessons (no new notes), give the user the five best techniques. **Do not put these improvements into the game until the user says go.**
21. **NO LEPRECHAUN DANCE** (user, 2026-12-22, about Flame Arrow, in his words): "he also does like a weird little dance whenever he forms stuff ... i dont like when they look like they are doing a weird little leprecaun dance when they are doing animations check for bouncy weird dance looking within the animations". Goes for EVERY animation:
    - No bobbing: the body goes down for an impact and stays down, or rises once. Never down-up-down-up while the hands do something.
    - No rocking from side to side, no nodding along, no hands rolling round and round each other.
    - Steps only when he goes somewhere: one step into a stance, then the feet stay planted.
    - Slow, heavy moves are still. One long move in one direction, then a hold. The effect does the pulsing, not the body.
    - Always balanced: his weight stays between his feet, he never looks like he is about to tip over. Legs stay under the body, they never slide up into it.
    - Check it with numbers before showing anything: `dance8.py`, `balance8.py`, `legs8.py` in `Assets/Animation/v8/`, then look at the frames.
22. **TESTS: SILENT, AND NO WINDOWS WITHOUT ASKING** (user, 2026-12-24, 16:26 and 16:28, while he played another game: "why are you loading up a million tabs right now?", "turn off the volume"). A test with several players opens one Studio window for each of them on his screen: ask first when he is at the PC. Every playtest is muted: `SoundService` groups at 0 right after the start (the suite in `TestTools_20261224` does it by itself).
10. **Never write a loop that can run forever in execute_luau** (Studio freezes and must be force-closed). Check every loop count first, cap it (e.g. `math.min(n, 50)`), and add `task.wait()` in big loops.

**Shikigami:** [[Garuda]], Yuki's circling bone serpent (Blender model and loop, `Shared.GarudaFollower`).
**M1 history:** [[REF - Video M1 Copies (A and B)]] (first pair, replaced) → [[REF - Video M1 Copies 2 (Todo cyan, Yuki purple)]] (replaced) → [[REF - M1 v4 (Todo + Yuki rework)]] (current).

![[Assets/Garuda/Garuda_circling_preview.gif]]
*Garuda's circling loop (Blender, session 31). The user loved this one.*

**Read before modelling/animating:** [[Tips and Tricks]] · **[[TRAIN - Animation Lessons (read before animating)]]**
