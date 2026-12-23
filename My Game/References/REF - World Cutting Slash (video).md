---
tags: [reference, sukuna, vfx, audio]
---
# REF - World Cutting Slash (video)
> Replaced by a closer reference in v345: [[REF - Fuga and WCS overhaul (2 videos)]]

Back to [[References Index]] · [[00 Start Here]] · used for the v253 WCS revamp ([[Changelog]])

**Source:** `videoplayback_2.mp4` (user upload, 2026-12-13), a compilation of three Roblox World Cutting Slash versions: **B** (big crescent version, about 0:50-1:05), **JJS** (chant captions, about 2:10-2:20) and **JI** (chant on a black screen, twin streaks, about 4:00-4:15).

![[References/Media/REF_wcs_video.png]]

## What each stage does in the video
1. **Activation:** a quick crouch. A red glow builds in the right hand, and a thin red line runs along the ground where the cut will go. There is no long charge-up.
2. **Chant:** three short phrases, *Scale of the Dragon*, *Recoil* and *Twin Meteors*, shown one at a time in clean uppercase captions. Each phrase goes with its own hand sign and sound. The screen darkens a bit more with each one. On *Twin Meteors*, sparkles gather and two streaks converge on the hand.
3. **Release:** a 1-2 frame **negative / monochrome impact frame** (white world with a black silhouette, then black world with a white one). Then a huge flat white crescent with a black core. Space looks sliced: thin horizontal lines run across the whole view.
4. **Aftermath:** the ground splits along the line into tilted slabs, with red-hot seams that cool to black. A short red wash fades out, ash and embers drift, and everything is gone in about 2 seconds.

## Sound in the video
Layered: a low rise on activation, a ringing "shing" per chant phrase (each one higher), a tension drone into the cut, then a hard crack and a deep boom together. A tearing whoosh runs down the line, and a rumble or debris tail plays at the end.

## What we built from it
![[References/Media/WCS_revamp_result.png]]
- Chant captions (`Shared.SukunaChant`), the impact frames, crescent, rift lines, fissure slabs and ash (`Shared.SukunaFX`).
- A new Blender animation with the three hand signs (`Shared.SukunaWorldCut`).
- A 9-slice synthesized sound atlas (`Assets/Audio/WorldCutSFX.ogg`).
- Full details are in the [[Changelog]] (v253).
