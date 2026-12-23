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

## Checklist
| | data + server | effects | clips | sounds | icons | tested alone | tested with 4 players |
|---|---|---|---|---|---|---|---|
| Ryu | yes | yes, looked at | yes | yes (chosen by measuring, not by ear) | yes | 28 of 28 | open |
| Kashimo | yes | yes, looked at | yes | same | yes | 28 of 28 | open |
| Choso | yes | yes, looked at | yes | same | yes | 28 of 28 | open |
| Mechamaru | yes | written, **not looked at in the game yet** (the screen of the PC was off, Studio draws nothing then) | yes | same | yes | 28 of 28 | open |

"Tested alone" = one-player Play, for each of the 4 moves: normal cast, six casts at once, stunned while winding up, knocked while winding up, class changed while winding up, nonsense as aim,
death while winding up. Checked each time: damage on the dummy exactly once and exactly as planned, nothing left in the effects folder, walk speed back to 16, not anchored, not stuck as busy.

## Found on the way
- Lightning Burst: a stun during its wind-up still let the first strike through (11 damage). Fixed (version 393).
- Effects of **every** character piled up while a player's window is minimized (nothing is drawn, so nothing ever ended). Fixed in `MoveVFX` and `CastKit` (version 397).

## Versions
384 before the characters, 393 Ryu + Kashimo, 395 + Choso, 397 + Mechamaru.

## Exact next action
1. Four-player test with the new classes (`NightTest`), class roll, the old classes again.
2. Look at Mechamaru's effects in the game (all four moves, side camera and from behind).
3. Remove the test scripts from the place: `ServerScriptService.NightTest`, `StarterPlayerScripts.NightTestClient`, `ReplicatedStorage.NightHarness`.
4. Notes in the vault, save.
