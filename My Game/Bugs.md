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
| 46 | Yuki's and Sukuna's cooldowns clear when the player changes class (Reggie's and Kamo's don't) | Use a move, change class and back | YukiService, SukunaService | Low (ask the user first) | 2026-12-21 |
| 28 | v160 uses Studio_PlayerData_v1 for tests. Real DataStore saving can't be tested in Studio: Game Settings > Security > **Enable Studio Access to API Services** is OFF (DataService uses an in-memory stand-in in Studio until it is on) | Play in Studio | DataService | Medium (testing) | 2026-12-12 |
| 11 | MCP screen_capture / video_capture time out (plugin version changed warning) | Any screenshot in Play or Edit | Studio Assistant plugin | Low (tooling) | 2026-12-08 |

## Fixed
| # | Bug | Fix | Fixed on |
|---|-----|-----|----------|
| 59 | Sukuna's head twitched after Cleave's throw | It was a neck crack plus a quick jump into his stance. Both out: one slow turn, the clip hands over to the stance while he still moves (`exit` / `out` in SukunaClips) | 2026-12-22 |
| 58 | Slash drawings burned out into white light bars | Neon at full white glows too much. Drawn at a grey tint, white only for the first 0.03 s. Impact frames can't overlap any more | 2026-12-22 |
| 57 | Thrown body hung in the air for 0.2 s and jerked for other players | The server sends its own stream of the fall, screens play it back a moment later (Shared.Ragdoll) | 2026-12-22 |
| 56 | Sukuna shook with every cut of Cleave | He stands still now, only the victim takes the cuts | 2026-12-22 |
| 55 | Sukuna's and Yuki's M1s spun the chest 113 to 189 degrees per hit, contact pose only visible for 0 to 1 frame | New combos v7 in the game (version 364) | 2026-12-22 |
| 54 | Big pale spiral hanging in the sky over the lobby | `YukiMassDisk`, a leftover upload from the gravity field, sat loose in Workspace. No script used it. Moved to `ServerStorage.Backups` | 2026-12-22 |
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
