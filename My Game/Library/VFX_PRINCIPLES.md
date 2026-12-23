---
tags: [library, vfx, rules]
updated: 2026-12-22
---
# VFX PRINCIPLES
Back to [[00 Start Here]] · checks: [[VFX_QUALITY_CHECKLIST]] · where it comes from: [[REFERENCE_BREAKDOWNS]] · our bar and art style: [[VFX Standard (Fuga style)]]

> [!important] The central note for all effects. New lessons go HERE. How Fuga is built is in the VFX Standard and is not repeated here.

## 1. The look
**Fuga style** (Rule 18): big shapes are drawn 3D meshes in flat colours, played like a flipbook.
**Retro pixelated** (user's prompt, 2026-12-22): hard squares, few colours, low frame rate. Best example: Astra 6.3 in [[REFERENCE_BREAKDOWNS]].

They fit together, because both live on hard edges, flat colours and few frames:

| Size | Made of |
|---|---|
| Big shape (fire, slash, blast) | drawn mesh, Fuga style |
| Medium (rings, tunnels, walls) | square rings, slabs |
| Small (sparks, debris, embers) | cubes, solid and wire, never round soft dots |
| Glitch, cursed energy, black flash | flat horizontal bars, new ones on every frame, half a second at most |

> [!question] Claude's proposal, the user has not confirmed it yet: Fuga for the big shapes, pixels for the small ones.

## 2. The eight beats of a big move
| # | Beat | How long | Rule |
|---|---|---|---|
| 1 | **Cue:** one white glint on the hand or weapon | 0.2 s | tells everybody that something is coming |
| 2 | **Gather:** the FLOOR lights up before the big shape shows, streaks fly in | 0.6 s and more | light first, shape second |
| 3 | **Dip:** the charge shrinks and dims, the sound drops too (6 and 7 dB, measured in two videos) | 0.25 to 0.4 s | the quiet makes the hit loud |
| 4 | **Impact frames** | see part 3 | they also hide the swap from charge to blast |
| 5 | **Full size at once:** the big shape is complete on its first visible frame | 0 | never let it grow slowly out of nothing |
| 6 | **It lives:** drawings swap, chunks flow, the camera moves | as long as the damage | |
| 7 | **End flash** | 0.1 s | hides the swap from solid to loose pieces |
| 8 | **Leftovers:** shards, dots, haze, burning floor | 2 to 3.5 s | the quiet end, about half of a slash's life |

Small moves (M1): cue, contact, leftover. Nothing else.

## 3. Impact frames (measured in six videos)
| Hit | Drawings | Each one held | Together |
|---|---|---|---|
| Normal hit | 1 to 3 | 1 to 2 frames at 30 fps | about 0.1 s |
| Heavy hit or ability | 4 to 10 | 1 to 2 frames at 30 fps | 0.2 to 0.4 s |
| Last hit of an ultimate | about 20 | 2 to 4 frames at 60 fps | 1.2 s, once |

- Every drawing is **different**: black, white, one colour, the negative, a close-up. Two frames of the same picture is a freeze, not an impact.
- A strong pair: black and white silhouette, then the same picture in one colour (Astra).
- `K.ink` makes the black, white and negative ones. Reduced Motion must switch all of them off.

## 4. Colour
- **One colour family and one accent.** Astra: 75 to 80 % blue, 3 to 4 % pink. Beam: pink on a picture that is 81 % dark. Atomic: orange and magenta.
- **Black belongs to the palette.** It gives the edge and the burnt end.
- **Colour tells the time:** cold when it starts, white at the peak, warm when it dies, black when it is over.
- Two opposite colours that meet make a third (blue + red = purple). A free story for a finisher.

## 5. Sound and camera
- The low hit sound starts on the first impact frame. The drop before it matters as much.
- **Cut on a wipe:** a leg, sword or white screen covers the picture, the camera changes behind it.
- Close, wide, close. A wide shot after two close-ups makes the blast look bigger.
- Only the caster gets camera moves. Everybody else keeps control.

## 6. In Roblox
| Want | Use |
|---|---|
| Drawn flipbook | `FireMesh`, `K.shot` |
| Impact frame, colour wash, stronger glow | `K.ink`, `K.wash`, `K.glow` |
| Cubes that cool down | `K.embers` (cap 110) |
| Wire cube | one small mesh of 12 edges, Neon, pooled |
| Square tunnel | 8 to 10 square ring meshes behind each other, each turned a bit further, the whole thing spins about 15 degrees per frame at 30 fps |
| Pixel bars | 10 to 20 flat Neon parts, new place and length every frame |
| Pixel pictures on screen | ImageLabel with `ResampleMode = Pixelated` |
| Wind and pressure | grey-white brush strokes, gone after 0.25 to 0.35 s |
| Broken floor | slabs in the colour of the floor, client only |

**Budget:** the Fuga blast is the ceiling (108 parts at once, about 121,000 extra triangles, fine on this PC, never tested on a phone). M1 effects: 10 parts at most.

## 7. Mistakes to avoid
- Round soft particles as the main effect, more particles instead of a better shape
- Everything starts on the same frame
- The effect covers up a weak animation: judge the animation without it first
- Impact frames on every M1. Then nothing is special any more
- A big shape that only fades out: break it, burn it, close it
- Many bright colours at once

## 8. Who could use what (ideas, nothing is built)
| Who | Take from |
|---|---|
| Sukuna: Dismantle, Cleave | Comet Slash: one second, white to red to black shards |
| Sukuna: finisher M1 | Fire Guy: 3 drawings, speed lines only at the edge of the screen |
| Kamo: Piercing Blood | Beam and Excalibur: thin guide line, dip, full width at once |
| Yuki: gravity | Purple Orb: floor lights up first, slabs lift, long calm |
| Reggie: Final Invoice | Atomic: grows in stages, false release |
| Mai: Heavy Sniper | Excalibur: glint, guide line, flash |
| Black Flash, glitch, arrival screens | Astra: cubes, bars, square tunnel |
