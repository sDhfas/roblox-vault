---
tags: [bugs]
---
# Bugs
Back to [[00 Start Here]] · see also [[Changelog]]

## Resolved in v165
- RigAnimator walk helper in v164 shadowed the action sampler. Renamed to sampleStrideChannel and verified Motor6D motion on an isolated rig.

## Open
| # | Bug | Steps to reproduce | Where (system/script) | Priority | Found |
|---|-----|--------------------|-----------------------|----------|-------|
| 154 | A hit in the middle of a punch or move throws the animation away. The punch then also loses its step and the hit effect on one's own screen (user: "the animations break sometimes") | Punch, get hit 0.05 s later. Measured: the arm turns 19 degrees instead of 105, step 0 instead of 19 studs/s | `RigAnimator:Play` puts Flinch / HeavyHit in the place of the running clip. Only Flame Arrow and World Cutting Slash are protected (`SteadyUntil`). **Idea:** while a clip runs and he is not stunned, a hit only shakes him (`Kick`), a stun still breaks it off | High | 2026-12-25 |
| 153 | Snapped back when a cast starts while moving (user: "i go backwards sometimes when the animation plays") | Studio with `settings().Network.IncomingReplicationLag = 0.1`, walk at 16 and cast. One frame: Flame Arrow 7.3 studs back, World Cutting Slash 7.1, Dismantle 0. More with a worse connection or out of a dash | `SukunaService.face` sets the whole CFrame of a body the player's own machine moves, so he lands where the server last saw him. Cleave starts from the server's position too (`KaiService`, not measured). **Idea:** the client turns him (MoveController already does), the server only sends the direction | High | 2026-12-25 |
| 128 | Phones: the card "1 FREE CRATE" covers the first two moves, the AURAS button stands where the right thumb is | iPhone 13 in the emulator | AuraHUD / LobbyCrates | Medium | 2026-12-24 |
| 127 | Pressing a move that needs a target looks through the whole world for one, and moves can be pressed while stunned (the server refuses them) | Yuki's Constriction, Sukuna's Cleave | MoveController (belongs to the other Claude) | Low | 2026-12-24 |
| 126 | Joining builds 8,503 screen objects of the shop and 1,279 of the quick menus at once, nobody has opened them yet | Join, count PlayerGui | ShopUI, QuickMenus | Medium (slow phones) | 2026-12-24 |
| 46 | Yuki's and Sukuna's cooldowns clear when the player changes class (Reggie's and Kamo's don't) | Use a move, change class and back | YukiService, SukunaService | Low (ask the user first) | 2026-12-21 |
| 28 | v160 uses Studio_PlayerData_v1 for tests. Real DataStore saving can't be tested in Studio: Game Settings > Security > **Enable Studio Access to API Services** is OFF (DataService uses an in-memory stand-in in Studio until it is on) | Play in Studio | DataService | Medium (testing) | 2026-12-12 |
| 85 | The 108 fire / ink meshes (v345) were uploaded by 1371724734, the place belongs to 3350812505. They load in Studio for the uploader, and the pictures in [[Flame Arrow]] (version 346) show them on sDhfas's PC too. **2026-12-24:** all 2,578 meshes of the game load for the account that owns the place (3350812505), which did not upload these, so the place may use them. Not checked: other players in a live server | Join the published game with an account that is neither of the two and cast Fuga. No fire = no permission: paste `Assets/VFX/Flame/fire_meshes/mesh_ids.txt` into the game's Creator Hub page > Configurations > Permissions. Also still open: a real two-client test of both moves | MoveFX.Fire | Medium until checked live | 2026-12-21 |
| 88 | Sukuna's (and Yuki's) legs slide up into the torso when they drop low or turn: up to 0.94 studs in Dismantle, 0.72 in Cleave and Sukuna's M1s, 0.71 in Yuki's M1s, 0.74 in the get-up. User: "the legs are looking goofy they are like clipping within the body" | Run `python3 legs8.py` in `Assets/Animation/v8/`, or look at the hips in the moves | `SukunaClips`, `CombatClips`, `GetUpClip`. Flame Arrow is already fixed (`air8.py`, `Take.hips`). **The fix for the other six clips is ready, waiting for the user's yes** (2026-12-23): film `References/Media/Legs before and after.mp4`, files and how to put it in: `Assets/Animation/v8/legs fixed/README.md` | Medium | 2026-12-22 |
| 89 | The 174 aura and crate meshes (v390) were uploaded by 1371724734, the place belongs to 3350812505. They load in Studio. **2026-12-24:** all 2,578 meshes of the game load for the account that owns the place (3350812505), which did not upload these, so the place may use them. Not checked: other players in a live server | Join the published game with an account that is neither of the two and open the aura shop. Empty crate pictures = no permission: paste `Assets/VFX/Flame/aura_meshes/mesh_ids.txt` into the game's Creator Hub page > Configurations > Permissions, together with the list of #85 and the 8 meshes of the dagger ([[Donation Box]], `Assets/VFX/Flame/donation_box/mesh_ids.txt`) | MoveFX.Aura | Medium until checked live | 2026-12-23 |

## Fixed
Numbers 68 to 87 were #40 to #59 in Ac3sz's copy until the two vaults were joined (2026-12-22). Next free number: 155.

| # | Bug | Fix | Fixed on |
|---|-----|-----|----------|
| 152 | The default Roblox face showed through Sukuna's head accessory | The real head under it still had its face. `RoleService.wearPerson` takes the face off and keeps it off. **Next time:** do not hide the whole head, the accessory has gaps and one looks through him. | 2026-12-25 |
| 151 | With shift lock on, one stayed stuck looking in one direction after a move | Every move and the dash remembered `AutoRotate` and put it back. When two overlapped, one put "off" back for good. `Shared.Turning` counts who holds: nobody holds = he turns. **Next time:** never save and restore AutoRotate, use `Turning.Hold / Release`. | 2026-12-25 |
| 150 | At the class spin a black square with a note looked out from behind the slots | `MusicController` only hid its button during the old cutscene. It now hides while somebody is at the station (attribute `Rolling`) and during the film. | 2026-12-25 |
| 149 | FORCE START alone on a live server: "Round cancelled: not enough eligible players" | `MatchService` allowed a round with one player only in Studio. A round a developer forces may start with one everywhere now. | 2026-12-25 |
| 148 | FORCE START, MAP and ADMIN did not take a click in the live game (in Studio they did) | They stood at the top right, where Roblox's own player list lies. They are at the bottom left next to DEV now and go away while a big screen is open. **Next time:** nothing of ours at the top right. | 2026-12-25 |
| 147 | Live, Roblox's player list covered the X of the shop, the chances at the class spin and LEAVE in the AFK world | New script `PlayerListKeeper`: the list is off while one of our big screens is open. | 2026-12-25 |
| 146 | Whoever walked into the class spin just stood there, the flight out of the pool was gone | It got lost when the scene was rebuilt on 23 Dec. New clip and film, see [[Changelog]]. | 2026-12-25 |
| 145 | The AFK gate fell apart into jagged pieces on low graphics, and walking through it did nothing | Roblox simplified its thin round meshes: `RenderFidelity` Precise. `AfkController` now notices whoever steps into a gate. | 2026-12-25 |
| 144 | A second you stood where you had spawned | The copy for the emote of the day is made at your place and was only put on its pad once the camera came near. It is put there at once. | 2026-12-25 |
| 143 | Kamo's bow stood upside down through his arm and wobbled while he ran | The carrying position `CARRY` in `KamoBow` was a mirror image, not a rotation (first axis -1). | 2026-12-25 |
| 142 | Thumbstick and jump button lay over every shop window on a phone | Roblox draws its touch controls above everything. `PhoneHud` switches `GuiService.TouchControlsEnabled` off while a big window is open. | 2026-12-24 |
| 141 | One ran through the overturned bus and two cars in the city | They were turned over around a point at their wheels, but their blocks stayed where they were before the turn. Blocks measured from what one sees. Slabs and sandwich boards are solid now, too. A street lamp went through the fallen screen, the screen lies between two lamps now. **Next time:** a block for something that has been turned is measured after the turn. | 2026-12-24 |
| 140 | The bulbs of the daily wheel were half inside the rim, and hollow | They sat 0.3 studs too deep and their faces only show from behind. 0.3 forward, `DoubleSided`. | 2026-12-24 |
| 139 | The main hall had only half of its stairs | The upper flight ended inside the upper terrace: two steps, then a wall of 1.5 studs. Four real steps in front of it, the ramp fits them. | 2026-12-24 |
| 138 | One walked with the feet inside curbs and stone tiers | The invisible blocks of the halls were up to 2 studs smaller than the stone one sees, and curbs had none. The blocks are as wide as the stone, 294 low ledges have blocks of their own (`Lobby.Ledges`). **Next time:** compare what one sees with what one stands on by script, not by eye. | 2026-12-24 |
| 137 | Faces that lie in one another flicker (user: "weird like part fusion") | Boards, tiles and trims were built at exactly the same height as what they lie on: 14,000 pairs of faces closer than 0.06 studs. Every upper layer 0.02 further out, never in another order than before (`assets_src/lobby3/layer3.py`). About 290 small pairs are left, 208 square studs of the whole lobby. **Next time:** the first try only pushed the upper face and turned paper strips behind their posts. Work out the order of all layers first, then move. | 2026-12-24 |
| 136 | Stones beside the stream hung in the air (user: "random floating parts like the rocks near the river") | Every stone had a flat underside at the height of its middle, but the bank falls away towards the water. 105 of 114 stones were up to 3 studs above the ground. They also had no collision. Lower corners pulled into the real ground (heights measured in Studio), 82 bigger stones are solid (`Courtyard.Solid.Stone`). **Next time:** things on a slope get their feet from the ground under each corner, not from the ground under the middle. | 2026-12-24 |
| 135 | Champions stood up to their hips in their stones | A model made from an avatar has the head as its `PrimaryPart`, so `PivotTo` put the head where the hips belong. The HumanoidRootPart is the PrimaryPart (`LobbyStatues`). **Next time:** look at `PrimaryPart` before pivoting a character one has not built oneself. | 2026-12-24 |
| 134 | Kagari's blade stuck out of the side of the sheath, and out of her back, while she took hold of it | What is still in the sheath is not there: the blade is cut at the mouth of the sheath (`CharacterBody`: `steel`) | 2026-12-24 |
| 133 | Kagari's left arm was glued to her hip | Her old clips held the end of a sheath that had moved to her back in the meantime. New clips, and she stands like the Sorcerer Killer | 2026-12-24 |
| 132 | For one picture the whole weapon stood in the air before it had come out of the creature's mouth | Pieces were hidden with `LocalTransparencyModifier`. Roblox's camera script writes that one too, as soon as something new comes into the character (same thing as #24). `KuroFX` uses `Transparency` now (`veil`) | 2026-12-24 |
| 131 | Sorcerer Killer: weapons went through his face, chest and arms when he took them out or put them away (user, 16:47) | A blade lies on the line from his fist to the creature's lips and only the part that is out is there, the staff is a rope with three rods (`KuroRope`) that stays out of his body, wide guards are pressed together between the lips, and what goes on behind his fist (first rod, grip) is led past his arm (`Rope.Beside`) | 2026-12-24 |
| 130 | **Sounds came late**, nearly half a second, above all the first time (user, 16:47: "the sfx are delayed") | A sound whose file nobody holds takes 0.35 to 0.43 s until it runs. The old preloading threw its sounds away again. `SFX` keeps one silent sound for every file now (`SoundService.SFXBank`): 0.02 to 0.04 s. About 45 MB more on a PC, phones keep the last 60 | 2026-12-24 |
| 129 | Whoever fell out of the city was lost: he fell for seconds, died and was out of the round | `Services/FallGuard` puts him back where he last stood, within a second, without damage ([[Options Card and Guide]]) | 2026-12-24 |
| 125 | "14 pictures of the quarry are missing" (written down by mistake on 24 December) | They are not. The output complains about packed copies (`TexturePack`) that Roblox makes by itself. Checked: 61 of 61 pictures load | 2026-12-24 |
| 124 | The hit flash of all classes could throw an error in a big fight (`InkMesh:127`), then that flash stayed away | Came in the same afternoon and was found by the test with four clients: an effect made in the middle of a step was younger than nothing and asked for picture 0 (`InkKit.flash`). Never in a published version | 2026-12-24 |
| 123 | Glowing cubes flew right into the camera and covered half of the picture | They get smaller close to the lens (`InkKit`) | 2026-12-24 |
| 122 | Kagari's entrance: the head flew in a circle over her hand when she lifted it | It hangs and swings a little (`KagariFilm`) | 2026-12-24 |
| 121 | `CastKit:76: attempt to index nil with 't0'` | One effect waited in the middle of the loop while another round of it ran. The loop looks again now | 2026-12-24 |
| 120 | Sorcerer Killer: the blade rolled over after every stroke | The rest pose had the edge on the other side: [[Sorcerer Killer - Weapons]] | 2026-12-24 |
| 119 | Kagari could not walk (24 Dec, about 11:45 to 14:30) | A piece of her hair was anchored in the model. `CharacterLook` lets go of every part now | 2026-12-24 |
| 118 | Films did not cover the whole screen on phones with a notch, the halves of the title and the ink lines stood beside their place | `ScreenInsets = None` (`KagariFilm`, `KagariFX`) | 2026-12-24 |
| 117 | Sounds were cut off in the middle when much happened at once | A limiter on the group of all effect sounds: 0.864 % -> 0.049 % of the time (`SFX`) | 2026-12-24 |
| 116 | Stones that flew up looked like speckled dice | Splinters and wedges in the tone of the floor (`ReggieFX.Kit.chunks`) | 2026-12-24 |
| 115 | The fire at the muzzle of Mai's guns ran after the recoil | It belongs to the barrel now (`MaiGun`) | 2026-12-24 |
| 114 | Phones: the M1 button lay over the fourth move and the awakening | One place for all round buttons: `TouchLayout` | 2026-12-24 |
| 113 | Phones: RUN lay on the jump button | It stands above the jump button now (`MovementController`, `TouchLayout`) | 2026-12-24 |
| 112 | A round could stay without services if one of them failed while starting | `Main` starts each service on its own. One that fails says so in the output, the others still start | 2026-12-24 |
| 111 | Kagari / Iwao: stones flew out of the heads of whoever stood in the way of a hit on the ground | The search for the floor leaves out everybody with a Humanoid (`InkKit.floor`) | 2026-12-24 |
| 110 | Mai lost shots of the rifle: rounds that reached the server a little too close together were thrown away, the server thought the rifle still had ammunition and refused the revolver for up to 14 s | Every round is counted, the pace is checked with a small reserve (`MaiService`) | 2026-12-24 |
| 109 | `MaiGun:747: attempt to index nil with 'CFrame'` on every client when Mai's body was exchanged in the middle of a shot | The gun waits for its handle (`MaiGun`) | 2026-12-24 |
| 108 | A boss's stun did not stop Mai and Yuki: they went on shooting and kicking | Both listen to `StunnedUntil` now, what Mai calls meanwhile comes afterwards | 2026-12-24 |
| 107 | Normal players could hold a boss or each other: nearly every hit had a hidden stun (4th punch 1.6 s, Reggie's house 1 s, bat 0.7 s, whip 0.6 s) | Only bosses stun, everything else slows: [[Only Bosses Stun]] | 2026-12-24 |
| 106 | Smoke and stones of the new effects looked like lumps of coal at night | Drawings are unlit and take the tone of the floor under them | 2026-12-24 |
| 105 | Lobby: one could look into the houses and lanterns from below and behind, all paper lanterns were inside out | Houses and lanterns rebuilt as closed meshes, checked with millions of rays from everywhere a camera can be: 2.9 % -> 0.3 % of all views | 2026-12-24 |
| 104 | Lobby: a pit beside the front gate, a wall end in the air, a gap behind the storehouse | Filled and solid | 2026-12-24 |
| 103 | The camera went through walls and floors in the lobby and the city | `CameraWalls` | 2026-12-24 |
| 102 | Kamo's bow was missing for a moment after a spawn, or stayed at the old body | The bow waits for the body (`KamoBow`) | 2026-12-24 |
| 101 | Thin drawn effects (cracks, lightning, slashes) fell to splinters a few studs away or with low graphics | `RenderFidelity` Precise for all 1,730 drawings. 22 drawings of Fuga in `MoveFX.Fire` are still on Automatic (not mine to change) | 2026-12-24 |
| 100 | On phones and small windows the BACK button of the shop, the aura page and the roll station did nothing: nobody could close them | Roblox's own buttons (menu, chat, more) lie over the top left corner and swallow every click there. Screenshots don't show them. `UITheme.freeX` moves the button to the right of them. Every new full screen menu needs it | 2026-12-23 |
| 99 | The whole lobby stayed dark after several classes one after the other: four filters named `InkDim` were still on | A filter takes itself away after 9 s at the latest, whatever happens to the one who switched it on (`InkKit.dim`) | 2026-12-24 |
| 98 | Signs in the lobby (shop, crates, daily spins) had the old font again after the player had been far away and came back | Roblox takes far things away and brings new copies back, and those were not skinned. `VoxelSkin.Again` skins them again (`VoxelUI`) | 2026-12-23 |
| 97 | G did nothing after the character had spawned again: after every round start, round end and death, often from the start (versions 390 to 419) | The key (an InputContext) was stored in `PlayerGui`, and Roblox empties that at every spawn. It lives in `PlayerScripts` now (`AuraController`). Tested with the real key after dying and after a round, and with a scripted press in two rounds in a row | 2026-12-23 |
| 96 | When a player pressed G, the big shrine (Malevolent Shrine), the slot machine (Jackpot) and Rika's hands stood between him and his own camera for more than a second. The clapping hands of Boogie Woogie hid the boss again and again | On the player's own screen they stand beside him or higher up now (`s.own` in the looks). Everybody else sees them where they were | 2026-12-23 |
| 95 | Every message in the aura screens left a dark outline of its text behind, over the buttons (versions 390 to 409) | The outline did not fade with the text. Messages have their own box at the top right now and it goes away completely (`AuraUI`) | 2026-12-23 |
| 94 | Ryu's second muzzle ring appeared behind him instead of in front of him | Sign turned round in `RyuFX`. Found with the new effect preview (`Assets/VFX/Preview`) | 2026-12-23 |
| 93 | Kashimo's Lightning Burst: a stun during the wind-up still let the first strike through (11 damage) | Every strike checks that the wind-up was not broken (`KashimoService`). Never in a published version | 2026-12-23 |
| 92 | "N sorcerers left" was one too high after somebody fell | `EncounterService` leaves the fallen one out when it counts | 2026-12-23 |
| 91 | While a player's window was minimized, the effects of everybody's moves piled up on his PC (over 1,700 blocks after 28 casts) and only went away when he opened it again | Nothing is drawn then, so the effects never ended. `MoveVFX` and `CastKit` go on without drawing now. Measured again: 0 left | 2026-12-23 |
| 90 | Opening an aura crate threw an error every frame after the reveal (the rays were deleted, their loop kept running) | The loop checks that the rays still exist. Found in the first test, never in a saved version | 2026-12-23 |
| 59 | Sukuna's head twitched after Cleave's throw | It was a neck crack plus a quick jump into his stance. Both out: one slow turn, the clip hands over to the stance while he still moves (`exit` / `out` in SukunaClips) | 2026-12-22 |
| 58 | Slash drawings burned out into white light bars | Neon at full white glows too much. Drawn at a grey tint, white only for the first 0.03 s. Impact frames can't overlap any more | 2026-12-22 |
| 57 | Thrown body hung in the air for 0.2 s and jerked for other players | The server sends its own stream of the fall, screens play it back a moment later (Shared.Ragdoll) | 2026-12-22 |
| 56 | Sukuna shook with every cut of Cleave | He stands still now, only the victim takes the cuts | 2026-12-22 |
| 55 | Sukuna's and Yuki's M1s spun the chest 113 to 189 degrees per hit, contact pose only visible for 0 to 1 frame | New combos v7 in the game (version 364) | 2026-12-22 |
| 54 | Big pale spiral hanging in the sky over the lobby | `YukiMassDisk`, a leftover upload from the gravity field, sat loose in Workspace. No script used it. Moved to `ServerStorage.Backups` | 2026-12-22 |
| 88 | Vault sync from Ac3sz's PC stuck from 2026-12-13 to 2026-12-22: both sides had added lines at the same spot in four notes, and the Git plugin stops until such a merge is finished | Both versions joined, merge finished with the command `Git: Commit-and-sync`. Since then `.gitattributes` keeps both sides' lines in those notes. How to notice it next time: a small merge icon next to the branch name at the bottom right of Obsidian | 2026-12-22 |
| 67 | Parts of the pillar could be missing for a frame for someone who had not seen him draw the arrow (freshly made mesh parts miss their first frame) | The explosion's drawings are made ready again when the arrow lands (`Fire.Warm(BLAST)` in `FugaFX.Gather`) | 2026-12-22 |
| 66 | A Fuga that went off right next to the camera blanked the whole screen yellow | Pillar and burst fade to see-through when the camera is inside or close | 2026-12-22 |
| 65 | Drawn flames looked flat, like stickers | The place's Bloom is off; a temporary glow is added while Fuga burns | 2026-12-22 |
| 64 | Fuga's pillar was hidden behind a crown of tall flames and did not read as a cylinder | Pillar and foot redrawn from the reference: straight streaks, white core, low burst | 2026-12-22 |
| 53 | Feet went up to 0.95 studs through the floor when stunned in the middle of a kick | Floor guard in RigAnimator lifts the hips by that much | 2026-12-21 |
| 52 | The combat stance popped out in two frames when starting to walk | RigAnimator `stLeg` / `stTop`: legs change over first, chest and arms follow | 2026-12-21 |
| 51 | Garuda circled Sukuna when the boss player's class was Yuki | GarudaController checks Role / DevKit, same rule as Kamo's bow | 2026-12-21 |
| 50 | Garuda's ball rolled the wrong way on the way back | `YukiFX.SPIN.return` is negative | 2026-12-21 |
| 49 | Yuki's kick hit the air: the ball hung 1.2 studs beside and 1.3 above her foot | The ball slides to where the foot lands (`MEET` in YukiFX), then joins the server's line | 2026-12-21 |
| 48 | Punches: both feet hopped 0.2 studs on the click, feet skated while attacking and walking | The shove comes with the strike (`stepIn`), planted feet, walking legs under an attack | 2026-12-21 |
| 47 | The body stopped dead for a moment between two M1s (each clip faded in over a frozen pose) | The old pose now fades away on top of the running clip (RigAnimator, `bodyScale` clips) | 2026-12-21 |
| 45 | Kamo's hips / legs flipped up to 98 degrees in one frame when a clip ended (feet crossed under the body) | `kamo_anims.plant` keeps each foot on its own side of the hips, plus recovery keys | 2026-12-21 |
| 44 | Arms rolled up to 176 degrees in one frame in Reggie's and Kamo's clips (IK picks either roll) | `Assets/Animation/arm_twist.py` untwists the baked arm before export; use it for every new clip | 2026-12-21 |
| 43 | Start menu intro stuttered on first load: it started at 1.2 s while the rest of the game was still loading (10 stalls, up to 250 ms) | ShrineMenu waits for smooth frames before the intro (`settle()`) | 2026-12-21 |
| 42 | Gravity read as rain, then goop; its lines and grey view also spilled outside the field | v9: violet lines clipped to a dome (domeTop), view effect only inside the sphere | 2026-12-21 |
| 41 | Garuda whip moved as one straight stick (tip only 0.05 s behind the hand) | LashDir replayed later down the body (Lag 0.10), so a loop rolls to the tip | 2026-12-21 |
| 40 | Yuki kicks looked stiff: all parts keyed on the same frame, contact pose parked, angles rounded to whole degrees | Flow bake (leading hips, spring arms/head, 0.1 deg) | 2026-12-21 |
| 63 | Black / white impact frames came out in bright cyan and green | Every other ColorCorrection is switched off for those frames: at that contrast the slightest tint of another grade turns into colour (`CastKit.ink`) | 2026-12-21 |
| 62 | Fuga's voice and explosion clipped | Voice 1.6 to 1.3 with the fire ducked further, explosion layers lowered; measured on a capture | 2026-12-21 |
| 61 | Moving the camera over his shoulder during a cast moved the aim (the arrow passed next to the dummy) | The shifted view is turned so the spot under the cursor stays under the cursor | 2026-12-21 |
| 60 | View slowly tipped over during a cast: Roblox's camera script reads the current camera each frame, so any rotation added after it piles up | The player's own camera is put back just before that script runs (`CastCameraUndo`) | 2026-12-21 |
| 87 | A flame vanished mid-cast when an earlier clean-up timer fired | The mesh pool is only thrown away while nothing burns (`FireMesh.trim`) | 2026-12-21 |
| 86 | Fuga v3 copied Jogo's fireball between the palms | Removed; formation redrawn from Sukuna's shots only | 2026-12-21 |
| 84 | Glass "bent air" sphere hid the World Cutting Slash blade: Roblox Glass does not draw beams, particles or highlights that are behind it | Removed the glass; the warp is done with the camera (push-in + field of view) | 2026-12-21 |
| 73 | Flame Arrow could be aimed into the sky / ground (server used the 3D click point) | Horizontal-only aim: SukunaAim + flat unit vectors on the server | 2026-12-13 |
| 74 | Flame Arrow snapped ~15° at release when the mouse moved in the last instant (server's last aim lagged) | AimLock: aim commits 0.12 s before the release and the final direction is sent once | 2026-12-13 |
| 75 | "Heat haze" Glass ball rendered as a visible dark bubble | Removed; heat is sold by flicker, embers, scorch ring, firelight | 2026-12-13 |
| 83 | Replacing a code block can drop helpers defined inside it: `tube`/`tubeSet` lived in the old pillar block → "attempt to call a nil value" in fugaColumn | Restored from the backup. Before splicing, grep for every function the new code calls | 2026-12-13 |
| 82 | Playtests now open on the ShrineMenu title screen (Play/Credits, DisplayOrder 5000). It covers the view and recordings until Play is clicked | Click `ShrineMenu.Black.Layout.Choices.Play` first | 2026-12-13 |
| 81 | The dev Sukuna kit (DevKit attribute) can lag or reset after the title screen; hotbar clicks do nothing until it settles | Click the SUKUNA (BOSS) dev switcher, wait about 2 s, verify the cast fires | 2026-12-13 |
| 80 | Fuga test blasts landed off-camera: the horizontal aim follows the mouse, so a parked cursor steers the arrow | For filming, jump the camera to FlameGather's `d.pos`, or fire the FX directly (FX-only test) | 2026-12-13 |
| 79 | New Cel* textures showed as fallback fire right after upload ("Asset content representation is being generated"); FurnaceMaps drops ids that fail its one-time preload | Wait about a minute after uploading, then restart Play | 2026-12-13 |
| 78 | Fuga subtitle never visible: `AlwaysOnTop=true` BillboardGuis don't render in this place (even a plain test frame) | Subtitle uses AlwaysOnTop=false; it floats above his head anyway. Avoid AlwaysOnTop on billboards here | 2026-12-13 |
| 77 | Fuga subtitle invisible: CanvasGroup inside a BillboardGui doesn't draw | One NumberValue alpha drives every element's transparency | 2026-12-13 |
| 76 | Flame Arrow recoil smoke went backward into a camera behind Sukuna (screen went dark) | Smoke goes up / out, fewer puffs | 2026-12-13 |
| 72 | WCS sound atlas wouldn't load: uploaded by account 1371724734, the place is owned by 3350812505, so the game had no permission | The user added the experience (universe 10782017786) in the audio's Creator Hub Permissions; Atlas set to rbxassetid://136066101241765, all 9 cues play (v257). Lesson: audio for this game must be uploaded by the owner or shared with the experience | 2026-12-13 |
| 70 | WCS white impact frame came out garish, hue-inverted (red turned cyan) | Two ColorCorrections at Saturation −1 add up to −2 = inverted hue. The WCS grade is parked at Saturation 0 during the frames (see [[Tips and Tricks]]) | 2026-12-13 |
| 71 | WCS chant caption overlapped the HUD class bar | Caption moved up to Y 0.66 of the screen | 2026-12-13 |
| 11 | MCP screen_capture / video_capture timed out | Both work again (2026-12-13). Recordings land in `AppData/Local/Roblox/tmp-capture-storage/mcp` (15 fps) | 2026-12-13 |
| 69 | The 1.4x Sukuna was always in the jump pose and his walk never played: RigAnimator's ground ray was a fixed 3.7 studs, his root stands 4.2 up | Ray length 3.7 x character scale | 2026-12-13 |
| 68 | Sukuna showed the player's Korblox leg (R6 CharacterMesh survives the costume) | RoleService strips CharacterMesh on transform and when one is added later | 2026-12-13 |
| 39 | Yuki's cannon kick looked like dancing: torso roll flipped sides between load and contact, both arms flung wide, step forward + slide back on landing | Kick v3: one lean direction, planted support foot, guard + balance arms, leg retracts in place | 2026-12-13 |
| 38 | Yuki's Constriction: Garuda fell apart and re-assembled round the target (each piece blended on its own from the idle loop to the coil) | GarudaFollower.Slither: the body follows the head's trail and wraps | 2026-12-13 |
| 37 | No movement anti-cheat: client teleport / speed / fly were accepted by the server | AntiCheatService + ACGraceUntil on every server move | 2026-12-13 |
| 35 | Sukuna regenerated 1%/s (Roblox default Health script), undoing sorcerer damage | BossPhaseService removes it from the boss during the round | 2026-12-13 |
| 36 | False phase 2 at round start (MaxHealth 100 -> 2000 read as 5% HP) | Phase checked from DamageService damage only | 2026-12-13 |
| 34 | Dizzy stars around Sukuna's head (and everyone's) during the arrival: the intro freeze is a StunnedUntil stun | QuietStunUntil marks intro freezes; CombatController skips the stars / stun pose for them | 2026-12-13 |
| 33 | Meguna V2 set didn't fit the 1.4x boss: body pieces double-scaled, head pieces snapped back to 1x (detaching resets to OriginalSize) | fitCostume sizes from stored BaseSize, updates OriginalSize, fixes the weld in place | 2026-12-12 |
| 32 | Meguna V2 head/ears/hair stayed 1x on the 1.4x boss (loaded after the grow) | Costume pieces are scaled to the character's current scale before attaching | 2026-12-12 |
| 29 | Phase 1 Sukuna kept the player's skin (#F8F8F8) instead of #FFDBAC: AvatarService's ApplyDescription repainted BodyColors in place after the costume | AvatarService skips characters with `SukunaCostume`; RoleService re-skins on BodyColors.Changed | 2026-12-12 |
| 30 | Match HUD (timer, hotbar) showed over the arrival: its controllers re-enable their ScreenGuis | SukunaArrival guards Enabled until the arrival ends | 2026-12-12 |
| 31 | BugMan halo came in 10 studs wide (template scale x Sukuna scale applied to the raw size) | Wheel scales relative to the template's own scale | 2026-12-12 |
| 1 | Remotes module overwritten with a copy of Config, so `Remotes.Get` was nil (broke all remotes, client + server) | Rewrote Remotes with `Get(name)` creating RemoteEvents in ReplicatedStorage.RemoteEvents | 2026-12-07 |
| 2 | Main didn't start RollService/ClassService, so stepping on the roll pad did nothing (no GUI, no domain teleport) | Added them to SERVICE_ORDER | 2026-12-07 |
| 4 | GreenTree unanchored (physics simulating a static tree) | Anchored | 2026-12-07 |
| 5 | Domain + Island Persistent: every client loaded 10.5k parts | Streaming on demand + cutscene uses CenterPosition attribute | 2026-12-07 |
| 7 | Roll cutscene body animations used KeyframeSequenceProvider:RegisterKeyframeSequence, which only works in Studio, so in live servers the player probably didn't animate | New CutscenePlayer writes joint Transforms from baked Blender data ([[Domain Emergence]]) | 2026-12-07 |
| 6 | Work from sessions 12–14 reported as not saved | It was saved (all present in v57+); players only see it after **File → Publish to Roblox** | 2026-12-07 |
| 14 | R6: stood inside the water on the roll screen (HipHeight is 0 on R6) | Stand height uses leg length on R6 | 2026-12-08 |
| 12 | R6 StarterCharacter PrimaryPart was Head: PivotTo teleports put players 1.5 studs underground | PrimaryPart = HumanoidRootPart | 2026-12-08 |
| 13 | Custom R6 StarterCharacter spawned all black (no avatar) | AvatarService applies the player's HumanoidDescription | 2026-12-08 |
| 8 | Lucky spins "don't work": the gold LUCKY SPINS bar wasn't clickable, and a lucky spin needed LUCKY ODDS toggled first and then the green SPINS LEFT button | Gold bar is now a lucky-spin button; spin button shows LUCKY SPIN (n) in lucky mode; lucky toast | 2026-12-08 |
| 9 | MoveService not in Main SERVICE_ORDER: moves never relayed to other players, Boogie Woogie swap never happened | Added to SERVICE_ORDER | 2026-12-08 |
| 10 | Move hotbar in alphabetical order instead of keys 1-4 | UIListLayout.SortOrder = LayoutOrder | 2026-12-08 |
| 27 | YukiService was missing from Main SERVICE_ORDER: Start() never ran, so no cleanup on death / class change / leave, and YukiFx wasn't pre-created (GarudaController waited on it until the first Yuki cast) | Added to SERVICE_ORDER + Remotes pre-create list (found in the Phase 0 inspection) | 2026-12-12 |
| 3 | Config.Roll section missing, so ClassService/RollService crashed | Re-added with default values (check them) | 2026-12-07 |

## #15 Garuda looked zebra-striped / untextured in Roblox (fixed, session 31)
- **Symptom 1:** all pieces were plain white. MeshPart.TextureID was set to the **Decal** asset ID. Roblox needs the **image** ID behind it.
  - Fix: `InsertService:LoadAsset(decalId)`, then read `Decal.Texture`.
- **Symptom 2:** black stripes across the bone. The palette had 16 px colour cells, and Roblox's mip-maps blended the black eye cell into the bone-shade cell next to it.
  - Fix: 256 px palette (64 px cells) and lighter shade colours.
- Lesson: palette textures for Roblox must be at least 256 px with 64 px cells, and always use the image ID.

## #16 M1 arm spun a full circle in one frame (fixed, session 32)
- **Symptom:** in Play, Todo's left shoulder jumped about 300 degrees in a single frame mid-combo.
- **Cause:** `RigAnimator.sample` blended keys as raw Euler degrees. A channel going 144 -> -176 (same direction, just wrapped) was blended the long way, through 320 degrees.
- **Fix:** clips flagged `baked` precompute a CFrame per key and blend with `CFrame:Lerp` (slerp), then convert back with `ToEulerAnglesXYZ`. Afterwards the worst step over a full combo was 79 degrees in one 60 fps frame (the authored 2-frame whip).
- **Lesson:** never blend raw Euler numbers for dense baked data.

## #17 Spinning back kick twisted the body in half (fixed in v110, needs the user's check)
- **Symptom:** the user: "yukis last m1 is completely broken its returning to a weird position".
- **Cause:** RigAnimator legs are relative to the HumanoidRootPart, not the torso. The torso turned 180 degrees for the kick but the legs kept facing forward, so the body screwed round on its hips.
- **Fix:** `refcombos3.py` gives every leg key the torso's yaw (`hip` factor: 0.8 on punches, 1.0 on spins), so the hips and legs turn with the body.

## #18 Arm flipped about 170 degrees between two frames in the v4 bake (fixed before install, session 34)
- **Cause:** the arm was solved as Euler X/Z from a direction. When the arm passed sideways, the same direction came out with the opposite roll, which made a 108-172 degree jump in one frame.
- **Fix:** `r6_ik.solve_arm` now uses the shortest swing from hanging-down to the target direction (`rotation_difference`). It has no roll flips.
- **Lesson:** aim limbs with a swing quaternion and never decompose a direction into Euler angles. Run the per-frame joint-jump check (`jumpcheck` in the session notes) before installing.

## #19 Spinning back kick leaned INTO the target and crumpled (fixed before install, session 34)
- **Cause 1:** root pitch is applied in the **parent (world) frame**, because CFrame.Angles applies X last. With the body turned 180 degrees, a negative pitch still leans toward the target. A back kick needs a **positive** pitch.
- **Cause 2:** the auto-sink counted the kicking foot as a planted foot and pulled the whole body down 1 stud. Lifted feet (lift > 0.3) are now ignored.
- **Cause 3:** R6's root joint is the torso centre, so a spin orbits the hips around it. `spin_p` now solves the root offset so the left hip stays over the pivot foot.

## #20 Yuki's spin kick did "a weird 180 twice" when it ended (fixed, session 35)
- **Cause:** `RigAnimator.lerpJ` blended poses as raw Euler numbers. That covers fade in, fade out, the leg mask of 0.95 and stops.
  - A turned-round pose such as (x 94, y -180) or a leg at (55, -174) lerped as numbers swings through bogus half-turns.
  - Bug #16 had only fixed the blend between baked keys.
- **Fix:** `lerpJ` converts both sides to CFrames, `:Lerp`s them and converts back. It returns early when the weight is 0 or 1.
- **Lesson:** every rotation blend in the game must slerp, not only the keys.

## #21 A missed 4th M1 made every character do "a weird stomp" (fixed, session 35)
- **Cause:** `CombatController.onMiss` played `AnimClips.Whiffed` (a stumble) whenever `MissLockUntil` was set. It cut the finisher off.
- **Fix:** no clip on a miss. The finisher's follow-through plays out, and the miss lock (can't walk) is the only penalty.

## #22 Mai's rocket orbited the target and never hit (fixed, session 36)
- **Cause:** the homing turn rate was constant, which gave a turn radius of about 12 studs. Up close the rocket circled the dummy.
- **Fix:** the turn rate scales with distance: `k = dt * Turn * (1 + 30 / dist)`. Server and client use the same formula. A 3.5 stud capture radius was added, and a ray hit within 5 studs of the target counts as direct.

## #23 New gun models: parts floated hundreds of studs away from the hand (fixed, session 37)
- **Cause:** the templates were assembled in ReplicatedStorage (never in Workspace) with `WeldConstraint`s. Their offsets were not stored, so on the client the meshes sat at stale positions.
- **Fix:** gun templates use explicit `Weld`s (`PartWeld`, C0 = grip:Inverse() * part).
- **Lesson:** build welded templates with `Weld` and C0, never with WeldConstraint, unless the parts sit in Workspace while you weld them.

## #24 Mai's dropped six-shooter stayed visible in her hand (fixed, session 38)
- **Cause:** the held gun is a child of the character. `LocalTransparencyModifier` on character descendants is rewritten every frame by Roblox's camera TransparencyController, which reset it to 0.
- **Fix:** hide and fade with `Transparency`, restoring each part's base from a `BaseT` attribute (`MaiGun.setAlpha`).
- **Lesson:** never use LocalTransparencyModifier to hide things parented inside a character.

## #25 Kamo's bow missing (fixed, session 39)
- **Cause:** the same as #23. `ReplicatedStorage.Weapons.KamoBow` used WeldConstraints between its Handle and the mesh parts.
- **Fix:** every model in `ReplicatedStorage.Weapons` was converted to explicit `Weld`s (`PartWeld`).

## #26 AR never dropped when empty, the rocket had no projectile (fixed, session 40)
- **Cause:** in MaiGun, `gunKick` (recoil, session 37/39) indexed `wrists`, a local declared lower in the file, so it was a nil global there. Every `shootFx` and `kickback` threw, which skipped the code after it: AR `finishAR` and the server shots, and the rocket's `GunShot` remote.
- **Fix:** declare `wrists` (and forward-declare `setAlpha`) above the first function that uses them.
- **Lesson:** in Luau a `local` is only visible BELOW its declaration. Check the console after every gun change; the error was spamming there.
