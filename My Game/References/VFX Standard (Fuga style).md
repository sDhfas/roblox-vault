---
tags: [standard, vfx, train]
status: rule
updated: 2026-12-22
---
# VFX Standard: the Fuga style
Back to [[00 Start Here]] · the move itself: [[Flame Arrow]] · [[Performance]]

> [!important] User's rule (2026-12-22, Rule 18)
> "i always want that to be the **minimum bar** of vfx quality we have on this project. Try and always use that **weird art style** of the vfx i like it a lot unless said otherwise."
> Read this note before making or changing ANY effect.

**The style in one line:** hand-drawn anime effects, made of solid 3D shapes with flat colours, played like a flipbook. Not particles, not soft glows, not textures.

Studied from the live game: the scripts `FugaFX`, `FireMesh`, `CastKit`, all of the fire drawings close up, and the explosion frame by frame.

## 1. What makes the look
![[vfx_flame_all_sides.jpg]]
*One drawing ("Hand" 3) turned round in five steps. It is a real 3D object, so it works from every side.*

1. **Chunky pointed tongues.** A flame is a handful of fat S-curves that end in a sharp tip and overlap. Low-poly: you can see the corners. Nothing is fuzzy or thin.
2. **Flat fills, no gradients.** Every tongue is ONE colour. Depth comes from putting a gold, an orange and a red-orange tongue next to each other.
3. **A cream sliver** along one side of a tongue, tapered at both ends. It is the only near-white in a flame, and it is what glows.
4. **A darker rim** (deep red) round the shape, like an ink outline. It keeps the flame readable against anything.
5. **Loose flecks** above the tips: small bent chips with their own outline, not dots.
6. **White-hot means a new shape**, not more brightness: the burst starts as a cream blob with orange steps round it, then breaks into spikes, then into scraps.

**Colours as seen on screen** (sampled from screenshots, so bloom is included):

| Step | RGB |
|---|---|
| Highlight | about 253, 242, 150 up to white |
| Gold | 248, 157, 14 |
| Orange | 246, 114, 6 |
| Red-orange | 234, 66, 1 |
| Rim | 209, 35, 0 and darker |

Five clear steps from one colour family. That is the recipe for any other colour too.

## 2. The drawings
![[vfx_drawings_1.jpg]]
*Hand, Ground, Burst. Read right to left. Bottom row: blob, spikes, scraps.*
![[vfx_drawings_2.jpg]]
*BurstB, Star, Wind, Rays.*
![[vfx_drawings_3.jpg]]
*Whip, Braid, Arrow.*
![[vfx_drawings_4.jpg]]
*Beam (the pillar), Foot, Skirt.*

`ReplicatedStorage.MoveFX.Fire.<set>.<number>`: 108 drawings in 21 sets. Each is one MeshPart: **Neon, no texture, part colour white, no shadow**. The colours are painted into the mesh itself.

| Set | Drawings | Triangles each (average) | Use |
|---|---|---|---|
| Hand / Ground | 8 / 8 | 4,700 / 5,400 | loop: fire on a fist, fire on the floor |
| Burst / BurstB | 8 / 8 | 11,900 | once: ignition, impact. Backwards = sucked in |
| Whip / Braid / Stream | 12 / 6 / 6 | 5,500 / 5,000 / 8,000 | ribbon, rope, trail |
| Arrow | 6 | 8,800 | the arrow head |
| Beam / Foot / Skirt | 8 / 6 / 6 | 2,700 / 15,700 / 15,300 | pillar, burst at its base, ring of ground fire |
| Rays / Star / Wind / Shard | 4 / 2 / 3 / 2 | 4,800 / 64 / 1,600 / 24 | accents |
| Lines, Slash, Blade, Rift, Spire, Dots | 1 to 5 | 100 to 2,300 | ink, mostly World Cutting Slash |

## 3. How it moves
- **On twos, not smooth.** Drawings swap 12 to 26 times a second (fire on the hand 14, bursts 24 to 26, the pillar 15). Position and size move every frame. That mix is the hand-drawn feeling.
- **No empty frame:** the old drawing leaves one frame AFTER the new one arrives (`Handle:Show`).
- **Fire has drag.** The flame on the fist leans away from where the hand is going.
- **Sizes are hand-keyed** as time/value lists (`K.key`): small, a pop past full size, settle. Example: fist fire 0.38, 0.98, 0.80, 0.66.
- **Nothing just fades.** Shapes shrink, thin out, break into scraps or close to a line. Only wind rings and smoke go see-through.
- **Never the same twice:** random start drawing, turn and size on every patch of fire.

## 4. How a hit is built
| Time from impact | What |
|---|---|
| -0.32 s | **the hush:** the burst plays backwards into one point, colours drain, the wind is pulled in |
| 0.00 | tall white star, burst, long rays, wind ring, slabs of ground heave up, camera kick |
| 0.085 | **ink frames:** black, white, black, white, black, 0.03 to 0.06 s each |
| 0.19 | the big shape stands up at once behind the last ink frame, second harder kick |
| to 1.8 | it lives: 24 hand-picked steps of drawing and width, pale shafts of light, streaks racing up it |
| end | it pinches, closes to a red line, two small glints |
| after | ground fires burn on up to 3.6 s, dark smoke, slabs sink back |

![[vfx_ink_frame.jpg]]
![[vfx_pillar.jpg]]
![[vfx_pillar_closing.jpg]]
![[vfx_aftermath.jpg]]

**The idea to copy:** quiet, then one frame of pure contrast, then the biggest shape on screen, then something left behind.

## 5. Round the effect
- **Light:** a real point light that flickers and follows the drawing (dimmer on dark drawings).
- **Glow:** a stronger bloom only while it burns (`K.glow`), switched off during ink frames.
- **Colour wash:** the whole scene gets a slight tint (warm for fire, drained for the hush) (`K.wash`).
- **Camera** (caster only): slides over the shoulder, widens for the big shape, always comes home. The aim stays on the same pixel.
- **World:** the ground it passes catches fire, slabs take the colour of the floor they stand on.
- **Embers:** tumbling little cubes that cool from hot to dark, not sparkles.
- **Sound:** every layer belongs to something you see, on the same beat. The fire gets quieter under the voice.

## 6. It stays playable
- Looks only. The server owns damage, aim and timing; effects follow its clock, late joiners start mid-way.
- `quality` drops detail beyond about 115 to 160 studs. Past 420 studs only the pillar is drawn. Reduced Motion turns off ink frames and the camera.
- Standing right at or in the pillar it turns into a veil, so it never blots out the screen.
- Parts are pooled, made ready during the wind-up, thrown away after 25 s idle. A stun takes everything away cleanly.
- **Measured on this PC:** up to 108 visible effect parts, about 121,000 more triangles in the scene, frame time the same (4.3 ms before, 4.2 ms during, worst 8.2 ms).
- **Not measured on a phone.** This is far above the 3k triangle guide in [[Performance]]. It is fine for a short ultimate; for M1s and quick moves use the light sets (Star, Wind, Shard, Slash) and few drawings at once.

## 7. Using it for other characters
![[vfx_tint_test.jpg]]
*Tint test: white, violet, blue, red.*

- **Can be tinted in code** (the drawing is white): Star and Wind (tested), Shard and Slash (World Cutting Slash already tints them).
- **Can NOT be tinted: the fire sets.** They are painted orange, so violet turns muddy and blue turns black. A new colour needs **its own drawings with its own five steps painted in**.

**Starting palettes (Claude's suggestion, not approved by the user yet):**

| Who | Highlight | Light | Main | Deep | Rim |
|---|---|---|---|---|---|
| Yuki (violet) | 250, 235, 255 | 214, 150, 255 | 160, 70, 255 | 105, 25, 205 | 55, 5, 120 |
| Kamo (blood) | 255, 225, 215 | 255, 90, 80 | 220, 20, 35 | 150, 5, 20 | 70, 0, 10 |
| Reggie (burning paper) | 255, 248, 220 | 239, 230, 207 | 235, 150, 60 | 150, 80, 35 | 45, 28, 18 |
| Mai (gunfire) | 255, 250, 225 | 255, 214, 120 | 255, 150, 40 | 190, 70, 15 | 60, 25, 15 |

The shape language changes with the power: fire = curling tongues, blood = heavy drops and sharp crescents, gravity = slabs and falling needles, paper = torn sheets with burning edges.

### Making a new set
The scripts that made the originals (`Assets/VFX/Flame`) are not in this vault, so this is worked out from the finished meshes:
1. **Blender:** build 6 to 8 drawings of the same thing, each a different moment, not one mesh bent a little.
2. Each piece: a low-poly tapered shape with ONE vertex colour, plus a slightly larger dark copy behind it as rim, plus a thin highlight sliver just in front.
3. One mesh per drawing. White Neon MeshPart, no texture, no shadow, no collision.
4. Put it in `MoveFX.Fire.<NewSet>` named 1, 2, 3... with the attributes **`S`** (size as drawn) and **`C`** (centre as drawn). `FireMesh` needs both.
5. Play it with `Fire.New("NewSet")` + `h:Show(...)`, or `K.shot` for a one-off. Always `h:Destroy()`.

## 8. Checklist: not done until all are yes
- [ ] The main shape is **drawn meshes**, not particles or stretched neon balls
- [ ] Flat colours in about five steps, cream highlight, dark rim
- [ ] Drawings swap at 12 to 26 a second and never show an empty frame
- [ ] It has a wind-up, a hush or hold, a contact frame, a big shape and an aftermath (small moves: at least anticipation, contact, leftover)
- [ ] Nothing important only fades out
- [ ] Light, ground and sound react on the same beat
- [ ] Readable from behind, from the side, from far away, and against a night sky
- [ ] The damage area is still readable
- [ ] Reduced Motion, distance detail and cancel (stun) all work
- [ ] Compared side by side with Fuga in a screenshot

**Avoid:** round soft particles as the main effect, smooth gradients, plain neon cylinders or balls, one mesh that only grows and fades, one flat colour for the whole effect.

## 9. Where the game stands today
Judged from the code, not by eye:

| Effects | Built with | Against this standard |
|---|---|---|
| Fuga, World Cutting Slash | drawn sets + CastKit | **meets it, this is the bar** |
| Sukuna's Dismantle, Cleave | `SukunaFX`, no drawn sets | below |
| Yuki, Kamo, Reggie | the older `MoveVFX` kit + own models | below |
| Mai | own code, highlights and lights | below |
| M1 impacts, shared hits | `MoveVFX` | below. Every class uses them, so fixing these first helps the most |

Nothing was changed in the game for this note. New effects follow the standard from now on; the old ones only when the user asks.
