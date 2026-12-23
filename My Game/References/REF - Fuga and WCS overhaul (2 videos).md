---
tags: [reference, sukuna, vfx, animation]
type: video
source: user uploads
date: 2026-12-22
---
# REF - Fuga and WCS overhaul (2 videos)
Back to [[References Index]] · [[00 Start Here]] · result: [[Changelog]] v345

## The references
- `Media/REF_fuga_anime_videoplayback_9.mp4`: the anime scene. **Only Sukuna's shots count, not Jogo's** (user's rule).
- `Media/REF_fuga_wcs_roblox_videoplayback_13.mp4`: a Roblox recreation. Fuga in the first half, World Cutting Slash three times from about 27.6 s.

## Fuga, what happens
1. Fire creeps over his **left** fist, then it bursts alight.
2. The burning arm sweeps low across his waist. A ribbon of fire loops round him.
3. Hands stacked, he pulls the fire apart into a **braided rope**, right hand high past his temple.
4. The right hand hooks the fire off the fingertips of the stretched left arm: archery draw, a blazing arrowhead.
5. Release, a short quiet, then in the recreation: flash with needles of light, black / white frames, and **one wide pillar with straight, parallel sides**: vertical streaks in yellow, orange, red and near-black, thin black lines, a clean white core. A low yellow burst sits at its foot (about a third of the visible height). Every frame is a new drawing, bright and dark ones alternate, pale light is thrown out diagonally. It pinches to half width once or twice, then closes to a thin red line with a star glint and dark smoke.

Look: hard colour bands (cream core, yellow, orange, red), dark outline, tongues that taper and curl. Never soft particles.

## World Cutting Slash, what happens
1. **Scale of the Dragon:** drops into a deep lunge, one hand low, the other arm up. White four-point star with a **black heart** at the low hand, body flushes red, white wind rings, thin red arcs beside him.
2. **Recoil:** larger star, white and red, with a diagonal streak.
3. **Twin Meteors:** one ink frame, then a burst of black-hearted stars in orange, violet and white, crystal splinters, red printed dots behind him.
4. Quiet: the hand glows in shifting pastel colours, hair-thin red cuts flicker around it.
5. **Release:** five hard frames (inverted colours, white with black strokes, black with white spires).
6. A **black line across the whole view**, torn white spires standing on it, one big diagonal stroke, coloured light torn sideways. It jitters and runs away for about half a second.
7. **Hit:** the target turns white, then thin dark-red curved strokes open across it.

## How it was built in Roblox
- Every shape is a mesh drawing (`ReplicatedStorage.MoveFX.Fire`), redrawn 13-22 times a second like the reference.
- The pillar is painted on one side only and turned to each viewer, so it is composed like a frame of the reference from everywhere.
- A temporary bloom gives the soft light that surrounds fire in the anime.
- Impact frames: one ColorCorrection for the whole picture, plus shapes that read as silhouettes.
- The wide line and its spires are a picture for the caster only; the solid travelling line is exactly the hit line.
- Added beyond the reference: posts and blocks slip apart along the cut, the ground splits, slabs glow and cool.

## Result
![[Fuga_v4_result.jpg]]
![[WCS_v4_result.jpg]]

## Takeaways
- Copy the **shapes and their order**, then the colours. Particles hide wrong shapes.
- Check **who is on screen** before copying a pose.
- Put the result **next to the reference, frame by frame**, before calling it done. That is how the hidden pillar was found.

## Related
[[REF - Fuga v3 references]] · [[REF - Fuga Shibuya explosion]] · [[REF - World Cutting Slash (video)]]
