---
tags: [tips, blender, roblox]
---
# Tips & Tricks (Blender -> Roblox)
Back to [[00 Start Here]] · [[Blender Animation Pipeline]] · [[Garuda]] · [[Bugs]]

Hard-won lessons from building Garuda, the M1s and the video copies. Read this before modelling or animating.

## Modelling for Roblox
- **One palette texture instead of many parts.** Put colours in a grid image, then point each face's UVs at a colour cell. Each piece becomes ONE MeshPart with many colours, which means fewer parts and better mobile performance.
- **Palette size: at least 256 px, with 64 px cells.** Small cells bleed into each other when Roblox shrinks textures at a distance (the black eye turned the bone zebra-striped). Keep shade colours close to the base colour.
- **TextureID needs the IMAGE id, not the Decal id.** After uploading a Decal, run `InsertService:LoadAsset(decalId)` and read `Decal.Texture`. That gives you the real image id.
- **Roblox recentres every imported mesh on its bounding box.** Export all meshes at the origin in one FBX, then read each part's position relative to the model pivot. That's its offset; store it as an attribute (`Offset`) and apply it every frame.
- **Axes after FBX import** (default Blender export): Blender +Y becomes Roblox **+Z**, and Blender +Z becomes **+Y**. Build the CFrame with `CFrame.fromMatrix(pos, up:Cross(fwd), up, fwd)`.
- **Reuse meshes.** 36 Garuda pieces use only 13 unique meshes. Size them per piece with `Size = BaseSize * scale`.
- **Turn collision off** for anything visual (CanCollide, CanTouch and CanQuery all false), and **give shadows to the main piece only**.
- **Chains (snakes, tails, ropes):** spacing between links must **shrink with link size**, or the small end turns into floating beads.

## Animating in Blender
- **Get timing right from video:** key at the video's real timestamps (frame = seconds x 30), and use fractional frames. Don't round.
- **Hard poses (big bend + twist):** don't guess joint angles. Give each limb the **world direction it points** in the video, and solve the joint angles from that (`refcombos.W(...)`).
- **Quaternion flips:** neighbouring keys must stay in the same hemisphere (flip the sign if `dot < 0`). Otherwise a limb swings the long way round between keys.
- **A big swing (windmill, over the head) needs in-between keys.** Blender always takes the shortest path between two keys.
- **Snake/dragon motion:** make the head follow a path and every segment follow the **same path a fixed distance behind**. Add a travelling wave (sin(k·distance − w·time)) that grows toward the tail. Bank into the turns. That reads as fluid and "wave-like".
- **Resample paths by arc length**, so the head glides at a steady speed instead of speeding up and slowing down.
- **Loops must be seamless:** use whole periods (the 7 s lap), and sin terms with whole numbers of cycles per lap.

## Whole-body weight (Rule 15, learned the hard way on Todo/Yuki)
- Full lesson list from the user's training videos: [[TRAIN - Animation Lessons (read before animating)]].
- **Use IK legs** (foot targets) so the feet stay planted while the torso moves. The reference animators all do this.
- **Legs do not follow the torso in R6 by default** (RigAnimator legs are relative to the root part). Give every leg key the torso's yaw, or the hips stay frozen and only the arms seem to move.
- **Step in and sink on contact** (root forward 0.5-0.9 stud, down 0.2-0.3), shift the weight back on the wind-up, settle after.
- **Counter-motion:** the arm that is not punching pulls back to the hip at contact. Never park it raised.
- **A hook crashes INTO the target in front.** If the fist sweeps past to the side, it reads as a slap.
- **The finisher must stay the attack it starts as.** Big leg poses during a punch's hold read as a kick.
- **Spins turn the whole body** (legs included) and keep turning the same way to face front again.

## Reading reference video
- **Read each move from the angle that shows it best:** hooks and spins from the top-down view, heights and punches at the target from the front (a white hand end facing the camera = the arm points at the target).
- **Check which joint a glowing block hangs from** before calling it a fist. Yuki's back kick foot looked like a hammer fist.
- **JJS M1 template:** 1-frame snap (limb starts glowing), wind-up twist about 0.2 s, 2-4 frame whip with an arc trail, held follow-through, guard. About 0.58 s per press.
- **Dense bakes blend as rotations, never as Euler numbers** ([[Bugs]] #16).

## Checking your own work
- **Render from the reference's camera angle** and lay the renders side by side with the video frames. You spot wrong arms in seconds.
- **Render a GIF of the loop** before going to Roblox. It's cheap and shows the motion problems.
- In Studio, **measure things** (distance to the player, head movement, ms per frame), don't just look at them.
- Teleporting a test player? **Don't drop them on the roll pad.** It starts the cutscene and rolls a new class.

## v4 M1 toolkit (session 34)
- Author poses, not joint angles:
  - root: pitch / yaw / roll;
  - `p`: body offset;
  - feet: floor targets;
  - arms: world directions `W(fwd, right, up)`;
  - head: world pitch / yaw.

  `r6_ik.py` solves the legs (IK), the arms (swing) and the neck.
- Key modes:
  - `sharp` on the contact key: arrive fast, leave from rest.
  - `stop` on the settle key.
  - Everything else is a smooth spline.
- Contact: aim the punching arm horizontal (up 0 to 0.1) straight at the target. Wind-ups stay low (up about -0.55 to -0.8) or the hands look like they randomly rise.
- Turning the body 180 degrees flips what root pitch means: pitch is world-frame.
- Check every bake with:
  1. A contact sheet: side, front and top, with the dummy at z = -4.2.
  2. The joint-jump check: under about 110 degrees per frame and no flips.
  3. In Play, read limb positions numerically with `HRP:PointToObjectSpace`. Screenshots of dark avatars are hard to read.

## Roblox runtime
- **`PlayerGui` is emptied at every spawn,** and every round start and end spawns everybody. Only ScreenGuis with `ResetOnSpawn = false` stay. Keys (InputContext), folders and values belong into `PlayerScripts`.
- **Move many parts with one `workspace:BulkMoveTo(parts, cframes)`.** Never set `.CFrame` in a loop.
- **Distance LOD:** hide far-away pieces, and update at half rate in the middle distance.
- **Smooth the follow target** (`centre += (target - centre) * (1 - exp(-dt*7))`). The creature trails a beat behind, and it feels alive.
- **Bake once, replay the same math.** Blender exports a small table (`GarudaPath`), and Roblox runs the identical formula. That keeps the file tiny and the motion exactly like the Blender preview.
- **Uploads:** copy files to `%TEMP%\GreenTreeExport`, then use Open Cloud `/assets/v1/assets`. Poll the operation until `done` to get the asset id.
- **Never stack two ColorCorrection effects with negative Saturation.** They add up: −1 + −1 = −2, and that inverts the hue (red turns cyan). Park the other effect at 0 first.
- **Impact frames:** Highlights ignore ColorCorrection. CC Brightness ±1 + Contrast 1 + Highlight (AlwaysOnTop, fill black or white) = a clean silhouette frame. Don't use PointLights for 1-frame flashes: under Future lighting they smear over several frames.
- **Real fire in Roblox = flipbooks, not PNGs.** ParticleEmitter FlipbookLayout Grid4x4 + FlipbookMode OneShot: each particle plays one 16-frame life (ignite → lick → tear into wisps). Keep particle Color near white so the colours baked into the texture show; FacingCameraWorldUp keeps flames upright; VelocityParallel makes tongues trail behind a moving source. Generator: `Assets/VFX/Flame/texgen.py`.
- **Glass "heat haze" doesn't work:** a Glass ball renders as a visible dark bubble, not refraction. Don't use it.
- **Testing trap:** `require` from execute_luau (command bar) gives a SEPARATE copy of a module (own state, own RigAnimator stepping). Client-direct FX tests can fight the game's animator and server-side calls don't see the game's remote state. For real tests use the real input (user_mouse_input on the hotbar button / user_keyboard_input).
- **Audio/images uploaded by the user's account** need the experience added in Creator Hub → asset → Permissions (the place is owned by another account).
- **Gimbal lock in exports:** a leg yaw near ±90° (side-on stances) makes Blender's Euler read-back drift a few degrees. Compare exports as rotation matrices, not raw numbers, and keep the authored (dry-run) data if they differ there.
- **Anime (cel) fire:** posterise the noise into flat bands (white / cream / yellow / orange / red / deep / crust) and add a dark crust rim. Use LOW-frequency noise (FFT beta 3.4-3.8); grainy noise looks like static, not anime. Keep particle LightEmission low (~0.1) and Color white, or the bands wash out to a generic glow. Generator: `Assets/VFX/Flame/celgen.py`.
- **Flat ground beams:** with FaceCamera off, a beam's width runs along the attachment's **Y axis**. To lie flat, set the attachment CFrame to `CFrame.fromMatrix(pos, flowDir, flowDir:Cross(up))`.
- **Gold trails stay gold only at low Brightness** (~1.2-1.8). With LightEmission 1 and Brightness 3 every colour burns out to white.
- **Best-looking fire so far = drawn mesh flipbooks** (v345), better than particle flipbooks: each drawing is a solid mesh with colour bands as nested shells and a dark outline, shown at 13-16 fps by `Shared.FireMesh`. Holds up from every side and distance. How-to and traps: `Assets/VFX/Flame/fire_meshes/README.md`.
- **Drawn neon needs bloom:** without it flames look like stickers. `CastKit.glow(1, 0.3, 2, 1)` (Intensity 0.7, Size 48, Threshold 0.5) only while the effect runs. If two BloomEffects are on, Roblox shows only the newest one.
- **Straight pillar that always looks composed:** paint only the front and turn it to the viewer each frame, with a full inner wall for whoever stands inside.
- **New MeshParts can miss their first frame:** clone them invisible half a second ahead (`FireMesh.Warm`).
- **Impact frames as ink:** ColorCorrection contrast -12 + saturation -1 = white page with black ink; contrast 8, brightness -1, saturation -1 = black page with white ink; contrast -12 alone = inverted colours. Switch every other ColorCorrection off meanwhile. Use `CastKit.ink({ { "white", 0.05 }, ... })`.
- **Shapes make an impact frame, not the filter:** give it big readable silhouettes (a ring, needles, one diagonal stroke, spires).
- **Any script that rotates the camera** must put the player's own CFrame back before `RenderPriority.Camera`, or the rotation adds up.
- **Filming tests from outside:** save the camera at `Last + 5`, set your view, restore at `Camera - 3`. Then the aim stays the player's. `user_mouse_input` y is 58 px above the viewport y (top bar).
- **Teleporting the test character:** set `ACGraceUntil` (server time + 4) on it first, or the anti-cheat puts it back.
- **Finding library sounds:** search in the style of their descriptions ("Category: Swishes, Asset Type: Sound Effect"), take the ones by ProSoundEffects, record them once and measure where the hit is before setting Start.

## Testing with several players, alone
- **Test keys as keys, and once more after a respawn.** A test tool that calls the function directly skips the key. `user_keyboard_input` presses the real one. In the windows of a test with several clients a script can press it: `InputAction:Fire(true)`, then `Fire(false)`.
- **Real clients without clicking:** put a temporary Script into ServerScriptService that starts with `StudioTestService:GetTestArgs()`, then run `StudioTestService:ExecuteMultiplayerTestAsync(3, "MyTest")` from Edit. The script finds the players, forces a round (`MatchDebug`), deals damage with `DamageService.Deal`, asks the clients what they see through a RemoteFunction, and hands the result back with `EndTest(text)`. Takes about 80 seconds. Delete both scripts afterwards.
- **The windows of such a test can be driven from outside.** `list_roblox_studios` shows them as extra Studios without a name, `get_studio_state` says which one is the server. Mouse, screenshots and `execute_luau` work in all of them. Test players (Player1, Player2) own no gamepasses, and with `Config.Dev.AllowInStudio = false` in a temporary script they are no developers: that is how a normal player sees the game, with Roblox's real purchase windows.
- **Look at the corners of the screen in a small window.** Screenshots don't show Roblox's own buttons, but they take the clicks (`GuiService.TopbarInset` says where they are, `UITheme.freeX` avoids them).
- **"Rejoining" in Studio:** write a player's save under the id of the next test player (`DataDebug` setRaw, ids are -1, -2, -3 ...), then `StudioTestService:AddPlayers(1)`.
- **All 20 auras in one picture:** `AuraFX.Preview` into 20 ViewportFrames in a grid. For one moment of G: press all at once, wait 0.35 s, clone the grid (a clone stands still) and take the picture. With `s.own = true`, the camera behind the body and a red block 14 studs ahead you see at once which effect hides the boss from the player.
- **Look at many effects at once:** build them on copies of your own character on a platform high above the map and take one picture per row. That is how the 20 auras were compared, and why the thin first version was noticed.

## Robux products (2026-12-23)
- **Making one without the website:** Studio's `open_cloud_invoke`, POST `/developer-products/v2/universes/10782017786/developer-products`, form fields name, description, isForSale, price, isManagedPricingEnabled and the file `imageFile` (512 x 512). Needs `developer-product:write` in the Assistant's MCP permissions, which only a person can switch on. It works from Godzill0102's account although the game belongs to inthecenterofsolace.
- **Test purchase:** in Studio the BUY button opens the real Roblox window, with the line "This is a test purchase. Your account will not be charged." Screenshots don't show that window. Its texts and buttons are in `CoreGui.FoundationOverlay`, readable with `execute_luau` on the client.
- **A gamepass** the same way: POST `/game-passes/v1/universes/10782017786/game-passes`, form fields name, description, price, isForSale and the file `imageFile`, needs `game-pass:write`. Gamepasses and products can **never be deleted**, only taken off sale. Ask the user for names and prices first.
- **In a Studio playtest you own every gamepass of the game** (whoever may edit it). To see the shop like a normal player: `ShopDebug:Invoke("pass", userId, "License", false)` from `ServerStorage.DevTools`.
- **Never save that somebody owns a gamepass**, and don't save what it gives. Ask Roblox live. Only things that stay (Cash) may be saved, and only if `GetPassOwnershipAsync` says Owned. A free trial says yes to the other question.
- **Chances of anything random that costs Robux** (or money that can be bought): every outcome in percent before paying. Round numbers, or at least four decimals and a note that they are rounded. `Shared.Shop.Luck.Text` writes them the right way.
- Every product goes through `PurchaseService.Register`. Never set `ProcessReceipt` anywhere else.

## Shop, menus, emotes (2026-12-23)
- **An avatar in a ViewportFrame falls apart:** nothing is welded there, so hair and hats stay behind when the body moves. Store the offset of every accessory once and move it along (`ShopFX.Body` / `ShopFX.Place`).
- **Emotes without Blender:** `Shared.Emotes` computes the pose from the time, and a small solver puts the feet and hands where they belong (on the ground, on the watch). Nothing to upload, always the same length, the same picture for everybody who comes later.
- **Signs that leave the screen's surroundings and come back** (streaming) are new copies without the pixel font. `VoxelSkin.Again` skins them again.
- **ScrollingFrame.CanvasPosition is in real pixels**, also inside a frame with a UIScale. Multiply with the scale before jumping to a section.
- **A shop for a phone:** the attribute `ShopTestView` on Workspace (Studio only, a Vector2 like 844, 390) lays the shop out for that screen without the emulator.
- **Colours of moving names:** nothing darker than about 8C1020, or letters vanish on dark cards.

## Energy round a body
- **Let every face look inwards.** Roblox doesn't draw the back of a face, so only the half behind the body is visible, from every side. It looks like the auras in the anime and never covers the character.

## Effects without Studio, and with the screen off (2026-12-23)
- **Studio draws nothing while the PC's screen is off or its window is minimized.** RenderStepped never fires, pictures and videos fail, the camera says 1 x 1. The server, Heartbeat and all damage tests keep working. So: tests with numbers at night, looks only with the screen on.
- **An effect that only lives on RenderStepped never ends in a minimized window.** Everything that moves or removes blocks needs a second heart: if no frame came for 0.25 s, go on with Heartbeat (see the end of `MoveVFX` and `CastKit`).
- **See an effect without Roblox:** `Assets/VFX/Preview/` runs the real effect module in a tiny copy of Roblox (`mock.luau`) with the real animation and draws the blocks as a picture sheet. Good for shape, place, size and timing. Not for light, glow and sound. It found three mistakes in ten minutes that a playtest had not shown (a gun folding up while it fires, rings flying the wrong way, a beam drawn twice).
- **Rings along a shot:** `P.ring(CFrame.lookAt(a, b) * CFrame.Angles(math.pi / 2, 0, 0))` has its up side pointing backwards. Offsets along the shot are negative.
- **Things in the hand (staff, gun arm): one model, one owner.** Three copies (back, hand, air) that are shown and hidden end up doubled or gone after a death. One model that knows where it hangs can't.
- **Testing every new move the same way:** normal, six presses at once, stunned, knocked, class changed, nonsense as aim, killed, all during the wind-up. Then look for: damage exactly once, nothing left in the effects folder, walk speed back, not anchored, not stuck.

## Big maps from own meshes (2026-12-24, [[Quarry Map]])
- **Baked shadows and a sharp picture on the same mesh:** a SurfaceAppearance hides the vertex colours, unless its colour picture is see-through (AlphaMode Overlay). Then one sees vertex colour x (1 - alpha) + picture x alpha. Soft shadows and tints go into the vertex colours, dark cracks into the picture, relief and roughness work on top.
- **Leaves:** AlphaMode Transparency cuts them out cleanly. Keep the normals of the cards as they are, bent ones glare white against the light. `EnvironmentSpecularScale` 0.
- **The floor must be a closed picture.** A see-through floor swallows the red warning marks.
- **Another light for one map:** change Lighting on the client only while the camera is there, and put the old numbers back afterwards. The other scripts only touch the exposure during films.
- **Imported .glb files** come in turned by 180 degrees and centred. Place them with `CFrame.new(middle) * CFrame.Angles(0, math.pi, 0)`.
- **Teleports in tests** need the attribute `ACGraceUntil` on the character first, or the anti-cheat puts you back.

## Weapons, films and tests (2026-12-24)
- **"He flips his blade"**: measure how far the weapon rolls round its own length after a stroke (`run20.py`, line "roll"). Over about 40 degrees in four frames one sees it. A rest pose needs a second one with the edge turned over, take the nearer one.
- **A script may not be longer than 200,000 letters** (`Source` refuses it). Split generated clip modules.
- **Look at effects from close by as well.** A burst that looks like sparks from the side is a wall of grey leaves two studs away.
- **Points that start in one spot and spread evenly look like a flower.** Thin tail, thick end in front, uneven length, two or three main directions.
- **Somebody who is pulled or thrown arrives later on every other screen** (0.1 to 0.2 s). Leave that much time before the next hit, or the hit lands on nothing.
- **A weight on a string flies over the hand** when the hand moves fast. For things that hang: a direction with a spring, and a limit.
- **Filming:** Studio's window has to be open (not minimized), it may stand behind another one. A white picture at the start tells the time in the film. 30 s is the longest.
- **Several players on one PC:** `StudioTestService:ExecuteMultiplayerTestAsync(n, args)` with `ServerStorage.Backups.TestTools_20261224.NightSuite` and `NightSuiteClient` (put them in ServerScriptService and StarterPlayerScripts, switch them on, take them out again afterwards). Bots with every class play whole rounds and report damage, errors, speed and what is left over.
- **An anchored part inside an accessory holds the whole body.** After putting accessories on by script, let go of every part.
- **Pictures of a hotbar that changes:** the hotbar builds itself anew when the attribute `Kit` of the player changes. Setting it to something else and back on the client is enough.
- **Several clients = several Studio windows on the user's screen, all with sound.** Rule 22: ask first, and mute.
- **Lines "No asset content representation found" are harmless.** They are about packed copies of the pictures (`TexturePack`). To see whether something really doesn't load: `ContentProvider:PreloadAsync(list, function(id, status) ... end)` and count what is not `Success`.
- **A picture and its text in a reel:** a new `Image` shows a moment later than the text beside it. Give every picture its own label and switch them on and off.
- **Don't switch the start menu off by script in a test.** It comes back half built. Click PLAY.
- **A test for one person in one window** (24 Dec evening): `ServerStorage.Backups.TestTools_20261224.NightHelp`. Server `H.Server("ShibuyaArena", Vector3.new(0, 0, 1512))`, client `H.Client("Level03")`, then `H.Equip("Staff")`, `H.Free()`, `H.Kit("Kagari")`, `H.Cam(from, to, fov)`, `H.Enter(x, z)` on the server for her entrance. `H.Call("start")`, `H.Call("stop")` = clipping meter, `H.Call("seen", 3)` = what is to be seen picture by picture, `H.Call("sfx", { names })` = how long a sound takes to start. Mute first.
- **`execute_luau` has its own copies of all modules.** `require` there gives a second one. `RigAnimator.For(character)` in it makes a second animator that fights with the real one. To look into the game's own modules put a LocalScript into `PlayerScripts` (that is what `NightProbe` is).
- **The tools of Studio put the camera back** (`user_keyboard_input` and `execute_luau` change `CameraType`). A camera that "does not follow" in a test is usually that.
- **A simulation (rope, cloth, spring) is tried outside the game first**: `Assets/Animation/k22/rope` runs the real Luau module 60 times in 20 seconds and says how often something goes wrong. In Studio one sees one case and takes it for all of them.
- **What the others see, with one window:** clone the character on the server (without its scripts) and send the message with the clone (`Remotes.Get("KuroFx"):FireAllClients("Flash", clone, {...})`).
- **Never hide something inside a character with `LocalTransparencyModifier` when it has just been put in there** ([[Bugs]] #24, #132).
- **A phone in Studio by script:** in Edit `game:GetService("StudioDeviceSimulatorService"):SetDeviceAsync("samsung_galaxy_a06")` before play (also `iphone_13`, `ipad_6th_generation`), `:StopSimulationAsync()` afterwards. A click there = `AbsolutePosition` of the button + half its size + 47 to the right (the safe area).
- **Swap a mesh without losing the part:** `oldPart:ApplyMesh(newPart)`, then `Size` and `CFrame`. Material, colour, scripts and names stay. `CollisionFidelity` jumps back to Default, set it again and look whether it stuck (sometimes the second try).
- **Is a mesh in the place still the one in my files?** `AssetService:CreateEditableMeshAsync(part.MeshContent)` and count `GetFaces()`. That is how the friend's real bushes were noticed before an old mesh would have come back over them.
- **Check a map by script:** walk over it in 1 stud steps with `Blockcast`, and compare every step with what one sees between the two spots ([[Map Check 2026-12-24]]).
- **New price or text for a gamepass without the website:** `open_cloud_invoke` PATCH `/game-passes/v1/universes/10782017786/game-passes/<number>` with `bodyEncoding` multipart and only the fields that change (price, description). Products: PATCH `/developer-products/v2/universes/10782017786/developer-products/<number>`. Ask the user for names and prices first.
- **`GetPartBoundsInBox` after every cast:** a cast that begins inside a block does not hit it, and then one walks through walls in the test.

## Publishing (2026-12-25)
- **The rating form goes by pictures, not by what one can do with them.** A slot machine nobody can play, a sake cask, the sign of a bar: all of it counts. Alcohol of any kind = 18+ only. Roblox's own page with examples: create.roblox.com/docs/production/promotion/content-ratings.md. The small "View details" under every question decides what mild and moderate mean.
- **Every update that changes an answer needs the form again** (blood, scary pictures, gambling, alcohol, random items). A wrong form can cost the game its rating.
- **In the form, SEND sits where CONTINUE was.** Going back from the preview can lose the last answers of Miscellaneous.
- **Moving a game to a group:** save, everybody out of Studio, then accept. The request can be accepted on the game's Overview page. The first try ran while the place was being saved and failed, the second one with Studio closed was done in two minutes. Changes made during the move are lost, and the game can't be moved again for 30 days.
- **After a move, private sounds need a permission** for the game: Creator Hub, the game, Configurations, Permissions, Assets, type the numbers, Add, Save. Pictures and meshes only when Asset Privacy was on.
- **Uploads for the game** can still be made under solace's account (`userId`), sounds then need the permission above. Under the group (`groupId` 153713584) they should not (not tried yet).
- **Studio minimized:** the pictures of the Edit view stay empty and `PreloadAsync` says Failure for everything, also for good files. `AssetService:CreateEditableImageAsync(Content.fromUri(id))` reads a picture anyway, and `CreateEditableMeshAsync` a mesh.
- **Changing one sign on a big picture:** draw the whole picture again, copy only the changed tiles into the old file, upload it as Image, change `ColorMap` and `EmissiveMaskContent` of every SurfaceAppearance that used it. Nothing else moves.
- **Pictures with a cask, a bottle or a pub sign don't belong in any new map.**
- **Whoever makes a gamepass owns it.** `UserOwnsGamePassAsync` says true for him, so the shop and the slots look free to the developers. To see the game like a player: `ServerStorage.DevTools.ShopDebug:Invoke("pass", userId, key, false)` for every key of `Catalog.PassOrder` in a playtest.
- **Publishing without the menu:** bring Studio to the front, click its title bar once (without that the key goes nowhere), Alt+P, wait 20 seconds. Then look at the version history on the Creator Hub: only a version with a tick is published. Saving alone never publishes.
- **"Release publicly on Roblox", Continue** asks nothing more: one click and the game is public. Back to private: Manage audience, Manage access.
- **Testing the live game:** open the game's page, Play. F9 shows errors and warnings of the player and of the server, and the memory. A round alone: FORCE START (bottom left), it ends with Esc, R. Servers that are already running keep the old version, so leave and join again after publishing.
- **Players under 16** (looked up on 25 Dec 2026): the game needs 100 age-checked players who really play it, within 60 days, and a fee of 1,000 Robux that comes back after 90 days (lost if Roblox removes the game). Creator Hub, Manage audience.
- **Script packs since the group owns the game:** `game:GetObjects` of a package uploaded under solace's account is refused ("Requester does not have permission"). `insert_asset` into ServerStorage works, then copy the Source over and delete the package.
- **A film with a camera of its own:** `S.play.cam = function(t) return from, to, lens, roll, up end` in `SpinFilm`. `roll = math.pi` turns the picture upside down, `up` is what is up when it looks straight down.
