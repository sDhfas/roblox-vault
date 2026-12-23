# Four new characters: progress (started 2026-12-23, 01:20)

> The job (user, 00:47, "if you have nothing to work on work on this"): Ryu Ishigori, Hajime Kashimo, Choso, Mechamaru as playable classes, 16 abilities, R6 animations made in Blender,
> retro pixel effects, server decides all damage, in the class roll. Order: Ryu, Kashimo, Choso, Mechamaru. The full prompt is in `Characters/PROMPT.md`.
> Whoever picks this up: read this file, then "Exact next action". Never publish. Another Claude works on the aura system in the same place: small find-and-replace edits on the current source only.

## Safety
- Backup before the first change: **place version 384**. Scripts of that version: `optimization/checkpoints/scripts_v384.zip`.

## How it is built (nothing new next to the old system)
- Server: `Services.CasterKit` (wind-ups, interrupts, cooldowns, cleanup, hit rules) as Kamo uses it. One service per character, one data module per character, one effects module per character, one clip module per character.
- New shared pieces: `Shared.PixelFX` (block fragments, stepped rings, square beams, stair lightning, charge-ups), `Services.CasterAim` (aim limits, sweeps for thick beams), `Controllers.CasterController` (aiming while charging, one for all four).
- Animation: `Assets/Animation/v9` (Blender R6 rig, same library as the Flame Arrow).

## Rarity (the odds of a rarity do not change, only who can come out of it)
| Class | Rarity | shares it with |
|---|---|---|
| Choso | Uncommon (30 %) | Mai |
| Mechamaru | Rare (15 %) | Reggie |
| Ryu Ishigori | Rare (15 %) | Reggie |
| Kashimo | Legendary (5 %) | Yuki |

## Checklist (finished 2026-12-23, 06:25, place version 403)
| | data + server | effects | clips | sounds | icons | tested alone | tested with 5 players |
|---|---|---|---|---|---|---|---|
| Ryu | yes | yes, looked at | yes | yes (chosen by measuring, not by ear) | yes | 28 of 28 | yes |
| Kashimo | yes | yes, looked at | yes | same | yes | 28 of 28 | yes |
| Choso | yes | yes, looked at | yes | same | yes | 28 of 28 | yes |
| Mechamaru | yes | yes, only looked at in the preview (`Assets/VFX/Preview`), **not in Roblox**: the screen of the PC was off, Studio draws nothing then | yes | same | yes | 28 of 28 | yes |

"Tested alone" = one-player Play, for each of the 4 moves: normal cast, six casts at once, stunned while winding up, knocked while winding up, class changed while winding up, nonsense as aim,
death while winding up. Checked each time: damage on the dummy exactly once and exactly as planned, nothing left in the effects folder, walk speed back to 16, not anchored, not stuck as busy.

"With 5 players" = a real round against a real Sukuna: all 16 moves and all four M1 combos do exactly their damage, the others see them, no damage to friends, clean end of the round, class roll (4,000 rolls), no errors, the anti-cheat never struck. Results: `optimization/test-results/2026-12-23-new-classes.md`.

## Found on the way
- Lightning Burst: a stun during its wind-up still let the first strike through (11 damage). Fixed (version 393).
- Effects of **every** character piled up while a player's window is minimized (nothing is drawn, so nothing ever ended). Fixed in `MoveVFX` and `CastKit` (version 397).
- Mechamaru, found with the preview: his gun folded up while it was still firing, the square frames flew the wrong way, one beam was drawn twice, the blasts were too small. Ryu's second muzzle ring was behind him. Fixed (version 400).

## Versions
384 before the characters, 393 Ryu + Kashimo, 395 + Choso, 397 + Mechamaru, 400 last fixes, 401 the same without the test scripts, 402 own M1 combos for Ryu and Kashimo (they had Yuki's and Sukuna's first three hits before), **403 straight punches go straight, every hit starts where the last one stops**. Not published.

## Not verified
- Mechamaru's effects, the punches of all four and the last change to the wind-up rings (they get brighter towards the player) in Roblox itself. In the preview (`Assets/VFX/Preview`) all of it was looked at.
- All sounds by ear.
- Phones, real internet delay, 10 or more players, how strong they feel to real players.
- Medium and low graphics: counted (at most 374 blocks at once on low), not looked at.

## Exact next action
1. With the screen on: Play, dev button "Mechamaru", all four moves and the M1s from behind and from the side. Then the sounds.
2. If the user says yes to own fighting stances: `STANCE_OF` in `RigAnimator` gets `RyuIshigori = "Ryu", HajimeKashimo = "Kashimo", Choso = "Choso", Mechamaru = "Mecha"`, `AnimClips` copies the four from `BlenderStances` into `CombatClips.Stance` (`Assets/Animation/v9/game scripts/BlenderStances.lua`).
3. The user's opinion on all four, then changes. Numbers and colours: see [[Four New Classes]], "Where things are".
