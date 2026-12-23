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
| Ryu | | | | | | | |
| Kashimo | | | | | | | |
| Choso | | | | | | | |
| Mechamaru | | | | | | | |

## Exact next action
Write `Shared.PixelFX`, `Services.CasterAim`, `Controllers.CasterController`, then Ryu.
