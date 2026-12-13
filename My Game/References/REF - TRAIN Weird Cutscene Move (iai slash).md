---
tags: [reference, training, video, cutscene, vfx, impact-frames]
date: 2026-12-09
source: user training video "weird_cutscene_move_inspiration" (20.2 s, 640x360, 30 fps), creator unknown
---
# REF - TRAIN Weird Cutscene Move (iai slash)
Back to [[TRAIN - Animation Lessons (read before animating)]] · [[References Index]] · [[Domain Emergence]] · [[00 Start Here]]

The user's label: *"weird cutscene move inspiration"*. File: `Media/Training/TRAIN weird cutscene move inspiration.mp4`.

## What it is
An R6 character in a top hat fights grey dummies in a cinematic, meme-flavoured cutscene. The fight goes from brawling, to guns, to a sword, and ends in a **black-and-white "impact frame" iai slash** that cuts the enemy in half.

![[TRAIN_cutscene_0-10s.png]]
![[TRAIN_cutscene_10-20s.png]]

## Beat by beat
| Time | Beat | Notes |
|---|---|---|
| 0.0-1.6 s | Idle with swagger | Sways, holds a bat/sheath, looks at the dummy. Sets the character's personality before any action. |
| 1.8-4.5 s | **Grab + ground-and-pound** | Grabs the dummy, falls with it, punches and kicks it on the floor. Fast close-up shots, camera tilted. |
| 4.8-5.5 s | **Backflip escape** | Rolls off into a full backflip and lands in a crouch. |
| 5.8 s | **Meme cut-in** | A scary clown photo flashes on screen for about 0.2 s. A comedy beat. |
| 6.3-7.8 s | **Gunfight** | Fires an orange tracer at a gun dummy; a sword dummy answers with its own tracer. |
| 8.5 s | **Meme cut-in 2** | Green-screen explosion clip pasted over the shot. |
| 8.7-10.5 s | Dive roll + sword draw | Dives, rolls, draws a katana and slashes; white slash lines cross the frame. |
| 11.4 s | **Giant white slash** | One full-screen white streak (1 frame). |
| 11.6-13.3 s | **Iai stance** | Low crouch, hand on the hilt, blade half out. A long, still build-up. |
| 13.4-17.1 s | **Monochrome impact frames** | The scene turns pure **black background + white silhouettes**. Thin white slash lines cross in several directions, one every few frames. Then it **inverts** (white background, black silhouettes), a fat diagonal slash appears, a white ring expands on the ground, a white wall fills the screen, and a black horizontal band slices through. |
| 17.3-18.4 s | Back to colour | He stands with his back to us, sword sheathed. The enemy **falls apart in pieces** about 1 s later. |
| 18.4-20 s | Calm ending | He stays still while the pieces lie on the floor. |

## How it would work in Roblox
- **Impact frames:** for 2-4 s, set `Lighting` to a black or white sky and fog. Set every visible part's colour to pure white (or black), Material SmoothPlastic, with `Highlight` FillColor white/black at FillTransparency 0. Then flip them every few frames. Put a full-screen `Frame` behind the characters (ScreenGui ZIndex) for the solid background, and draw slash lines with thin rotated `Frame`s.
- **Delayed cut:** after the slash, wait about 1 s, then swap the enemy rig for two halves (cloned parts, welded halves) and let physics drop them. This only applies to dummies or cutscene copies, not real players.
- **Camera:** cutscene camera through `CutscenePlayer`, with quick cuts, a low angle for the iai stance, and a wide shot for the cut.
- Meme cut-ins are the creator's humour. For us, use an anime-style "flash panel" instead.

## Takeaways for our game
- **Stillness before the big hit.** The 1.7 s iai stance makes the slash land.
- **Monochrome impact frames** are a cheap, strong effect: only colour swaps, no heavy particles. Good for Sukuna's slashes or a domain finisher.
- **Delayed reaction** (the enemy falls apart a beat after the slash) reads as "too fast to see".
- Cutscenes mix close-ups, wides, and a comedy beat to keep the pace up.
