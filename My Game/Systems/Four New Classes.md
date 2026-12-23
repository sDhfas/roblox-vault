---
tags: [system, classes, sorcerers]
status: in the game (place version 403), waiting for the user's look
updated: 2026-12-23
---
# Four new classes: Ryu Ishigori, Hajime Kashimo, Choso, Mechamaru
Back to [[Systems Index]] · the user's text: [[PROMPT]] · progress of the night: [[PROGRESS]] · animation: [[Blender Animation Pipeline]]

All four work the same way as Kamo: the server decides everything (hits, damage, cooldowns, when a wind-up breaks), the screens only draw. The player's own avatar stays, only props are added (Kashimo's staff, Mechamaru's gauntlet and missile pod).

![[four_new_classes.jpg]]
*All 16 moves and the four M1 combos as a film: `References/Media/Four new classes - first look.mp4`. The moves of Ryu, Kashimo and Choso are recorded in the game with sound. Mechamaru and all the punches are the preview, not Roblox.*

## Who does what
| | Move | Key | Cooldown | Damage | What it does |
|---|---|---|---|---|---|
| **Ryu Ishigori** (Rare, far away) | Granite Blast | 1 | 9 | 20 | straight beam out of his quiff |
| | Charged Beam | 2 | 15 | 12 to 34 | hold up to 2 s: thicker and stronger, goes off by itself when full |
| | Energy Barrage | 3 | 16 | 5 x 5 | five shots, slightly spread |
| | Maximum Granite Blast | 4 | 26 | 40, +14 at its far end | red strip on the floor, then a huge beam |
| **Hajime Kashimo** (Legendary, fast) | Lightning Bolt | 1 | 9 | 18 (8 round it) | very short start, short shock |
| | Electric Shockwave | 2 | 13 | 20 | wide wedge in front of him, 24 studs |
| | Charged Staff Throw | 3 | 12 | 14 + 10 | the staff spins out, bursts, comes back into his hand |
| | Lightning Burst | 4 | 22 | 5 strikes of 11, at most 4 on one | red circles under the enemies, then lightning |
| **Choso** (Uncommon, middle) | Piercing Blood | 1 | 9 | 22 | thin and extremely fast |
| | Supernova | 2 | 15 | 3 per hit, at most 27 | five spheres round him, each bursts into four shots |
| | Blood Meteorite | 3 | 12 | 26 (10 round it) | hard lump, good knock-back |
| | Blood Wave | 4 | 22 | 28 | 22 studs wide, 55 far, slows for 2 s |
| **Mechamaru** (Rare, heavy) | Ultra Cannon | 1 | 10 | 20 (10 round it) | one round from the gun arm |
| | Missile Barrage | 2 | 16 | 7 per hit, at most 28 | five missiles, a red circle for each; follows an enemy near the mouse a little |
| | Repulsion Blast | 3 | 14 | 14 | throws everybody within 16 studs away |
| | Maximum Cannon | 4 | 27 | 44, +14 at its far end | 1.5 s of getting ready, then the big beam |

| M1 combo | Damage | Hits |
|---|---|---|
| Ryu | 6 6 7 13 | left into the ribs, right over the top, left uppercut, headbutt |
| Kashimo | 7 7 8 14 | long right straight, low left, left push kick, right snap kick |
| Choso | 6 6 7 13 | right straight, left hook, right over the top, both palms |
| Mechamaru | 7 7 8 14 | left piston, right piston, both fists down, gun arm at point-blank |

All of them are own clips. Straight punches are cocked behind the body and fly along the arm (4 to 26 degrees off, a slap is 60 and more, Rule 17), and each hit starts in the pose the one before stops in.

## How strong they are
Damage per second if every move hits every time it is ready, without punches. Nobody plays like that, it only compares the classes:

| Choso | Ryu | Kashimo | Mai | Reggie | Mechamaru | Yuki | Kamo |
|---|---|---|---|---|---|---|---|
| 7.7 | 7.6 | 7.5 | 7.5 | 6.8 | 6.4 | 5.4 + field | 4.8 + faster |

The new ones sit at the top because of the short cooldowns the user asked for (9 to 27 s). If they feel too strong: longer cooldowns first.

## Class roll
The odds of each rarity are unchanged (50 / 30 / 15 / 5). The new ones share the odds of their rarity: Mai and Choso 15 % each, Reggie, Mechamaru and Ryu 5 % each, Yuki and Kashimo 2.5 % each. Checked with 4,000 rolls.

## Where things are
| | Numbers | Server | Looks | Body clips |
|---|---|---|---|---|
| Ryu | `Shared.RyuData` | `Services.RyuService` | `Shared.RyuFX` | `Shared.BlenderRyu` |
| Kashimo | `Shared.KashimoData` | `Services.KashimoService` | `Shared.KashimoFX` | `Shared.BlenderKashimo` |
| Choso | `Shared.ChosoData` | `Services.ChosoService` | `Shared.ChosoFX` | `Shared.BlenderChoso` |
| Mechamaru | `Shared.MechaData` | `Services.MechaService` | `Shared.MechaFX` | `Shared.BlenderMecha` |

- Shared by all four: `Services.CasterKit` (Kamo's, wind-ups and cooldowns), `Services.CasterAim` (turning while winding up, beams and waves that travel), `Controllers.CasterController` (aim on the player's screen), `Shared.PixelFX` (all blocks, rings, beams, lightning, trails).
- **To change a number:** only the Data module. Times that say "= clip 'fire'" belong to the animation, change both or neither.
- **To change a colour:** `P.Palette` at the top of `Shared.PixelFX`. Neon gets much brighter in the game than the number says: pick darker, stronger colours than you want to see.
- A new class of this kind needs: its four modules, one line in `Main`, `CasterController.Classes`, `ClassData`, `Config.Combat`, `AnimClips`, `CombatController` (which limb hits, glow colour).

## Looking at effects without Studio
`Assets/VFX/Preview/` runs the real effect script outside Roblox and draws the blocks as a picture sheet, with the real animation. There is a `sim_...luau` for each of the four classes. Made because Studio draws nothing while the PC's screen is off. `python3 build.py sim_mecha.luau BlenderMecha out.txt CastKit,PixelFX,MechaData,BlenderMecha,MechaFX Mecha`, then `python3 draw.py out.txt sheet.jpg max 4 660 400 62 15 6.5 7 -1 3.6 -10`. With `film.c` it becomes a film. It shows shapes, places and timing, not Roblox's light.

## Checked
- One player, each of the 16 moves: normal, six casts at once, stunned, knocked, class changed, nonsense as aim, death in the wind-up. Damage exactly once, nothing left behind, walks normally again. 112 of 112.
- Five players against a real Sukuna: every move and all four punches do exactly their damage, no damage to friends, everybody else sees them, no error on any screen.
- The old classes once more with four players: all fight checks passed.
- In the preview: all 16 moves and all M1s again after the last change. Shapes, directions and timing are right, nothing stays behind.
- After the last change (version 403): every move and every punch once more against the dummy, exact damage, console clean.

## Not checked
- **Mechamaru's effects and the punches of all four were never seen in Roblox itself**, only in the preview above (the screen of the PC was off). Same for the last small change to all wind-up rings (they get brighter towards the player now).
- How the sounds sound: they were chosen by name and measured loudness. The user should listen.
- Phones, a live server with real lag, real players' opinion on balance.

## Waiting for a yes: own fighting stances
In a fight Yuki, Kamo and Reggie stand in their own way, the four new ones still stand like everybody in the lobby. Four quiet stances are ready (`Assets/Animation/v9/stances9.py`, picture below) but **not in the game**: they need one line in `Shared.RigAnimator` (`STANCE_OF`), and that file belongs to the other Claude (Flame Arrow).

![[fighting_stances_ready.jpg]]
