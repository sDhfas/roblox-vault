---
tags: [system, sukuna, combat]
updated: 2026-12-22
---
# Sukuna Cuts: Dismantle, Cleave, last M1
Back to [[Systems Index]] · see also [[Flame Arrow]] · [[Blender Animation Pipeline]] · [[VFX Standard (Fuga style)]] · [[SFX Library]]

In the game since place version 364. Built after the anime clip "These cuts" (see [[REFERENCE_BREAKDOWNS]]).

## What he does
| Move | What happens | Damage | Cooldown |
|---|---|---|---|
| 1 Dismantle | Two lazy flicks, backflip with two cuts, spin with two, backflip with a twist and two more, then he heaves one huge slash over his shoulder and hurls it. Ends arms wide, laughing. 3.7 s until he can walk | 8 x 3 + 14 = 38 | 8 s |
| 2 Cleave | Rush, the arm comes up like an uppercut and takes the throat, he looks at them, eight cuts, tosses them aside like a toy. They ragdoll for 1.35 s and get up | 8 x 3 + 10 | 9 s |
| 4th M1 | Backflipping slash: the left hand rips a cut up from the floor, the same swing takes him over backwards. Reaches 30 studs | 18 + stun | 1.97 s until the next combo |

**No sword, ever** (user): only his body moves as if the last slash was heavy.

## Where it lives
- `Shared.KaiData`: every number. `Shared.KaiFX`: everything you see and hear. `Shared.SukunaClips`: his animations (generated).
- `Services.KaiService` + `ServerScriptService.KaiMain` (server), `StarterPlayerScripts.KaiClient` (screens). Remotes `KaiFx`, `KaiAim`.
- `Shared.Ragdoll` + `Shared.GetUpClip`: bodies that are only physics for a while. The server simulates, screens play the fall back.
- The 4th M1 runs through CombatService / CombatController like every other hit (`Kai.M1`, `KaiFX.Last`, `KaiFX.Short`).
- Drawings: `ReplicatedStorage.MoveFX.Fire` sets Kai, Great, Cut, Sliver.

> [!important] Flame Arrow is somebody else's
> KaiService takes moves 1 and 2 over from SukunaService when the game starts, without changing its code. The old Dismantle and Cleave code in SukunaService / SukunaFX is dead. Clean it up only after Flame Arrow is merged, and ask the user first.

## Change something
- Numbers (damage, times, reach, sounds): only `KaiData`.
- Animation: `Assets/Animation/v8`. Edit the `.blend` (or `sukuna8.py`, `dismantle8.py`, `cleave8.py`, then `build8.py`), run `export8.py`, copy `SukunaClips.lua` into the module. If a hit moves, change its time in `KaiData` too.
- Slash drawings: `Assets/VFX/Slashes/slash_meshes.py`. Tint them grey (143, 143, 148): at full white they burn out.

## Learned
- Settle first and hand over to the stance after = a second little movement of the head, reads as a twitch. Start handing over while he still moves.
- Shake on every cut reads as jiggle. The one who cuts stands still, the one who is cut reacts.
- A long hit feels slow even if the pose is good: 14 frames from click to contact.
