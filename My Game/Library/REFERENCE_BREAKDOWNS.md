---
tags: [library, reference, animation, vfx]
updated: 2026-12-22
---
# REFERENCE BREAKDOWNS
Back to [[00 Start Here]] · lessons: [[ANIMATION_PRINCIPLES]] · [[VFX_PRINCIPLES]] · older videos: [[TRAIN - Animation Lessons (read before animating)]]

**How they were studied:** every video was opened frame by frame, cuts and loudness were measured by script. Nothing here comes from a tutorial voice: none of these videos explains how it was made. "How we do it" is therefore Claude's own plan, not what the makers did.
Files: `References/Media/Training/` (originals: Desktop, "ai training videos").

| Video | Length | Sound | Teaches |
|---|---|---|---|
| [[#1 R6 Movement System]] | 6:50 | yes | body timing on R6 |
| [[#2 Atomic Explosion]] | 0:24 | yes | growing in stages |
| [[#3 Comet Slash]] | 0:10 | silent | a perfect one-second slash |
| [[#4 Beam]] | 0:22 | yes | the eight beats of a beam |
| [[#5 Fire Guy]] | 0:36 | yes | impact frames, cutscene cuts |
| [[#6 Purple Orb]] | 0:23 | yes | calm before the hit, floor and wind |
| [[#7 Excalibur Morgan]] | 0:23 | yes | camera rhythm, guide line |
| [[#8 Astra 6.3]] | 0:25 | yes | **the pixel look** |
| [[#9 These cuts]] | 1:22 | yes | how Sukuna cuts: black slashes, lazy body |

---
## 1 R6 Movement System
`TRAIN movement system R6.mp4`, 30 fps, by xtradev. The only one about body motion.
![[ref_movement.jpg]]

| Time | What happens |
|---|---|
| 0:11 | sprint: one step every 0.24 s, arms up to shoulder height |
| 0:17.3 | start: body tips at 17.35, leg out at 17.45, full stride at 17.7 |
| 0:16.5 | stop: one leg out in front as a brake, settled at 16.9 |
| 0:52.8 | landing: touch 52.77, lowest 52.87, arms down 53.0, up again 53.1 |
| 1:08 | the head looks where the camera looks, body stays |
| 1:38 | crouch: body tipped far forward, legs slide up into it |
| 5:35 | legs on stairs: each leg slides in or out until the foot stands |

| Technique | Why it works | How we do it | Who gets it |
|---|---|---|---|
| Lean first, leg 0.1 s later | shows where the weight goes | `chest` keys 6 frames before the `foot` keys | dashes, M1 step-ins |
| Arms stop last, 0.1 s late | loose, not a statue | last `hand` keys 6 to 8 frames after the chest | end of every combo |
| Landing on ONE bent leg, 0.1 s down, 0.3 s up | weight without knees | one foot key lower to the hip, other leg long | Sukuna landing, Yuki after the kick |
| Brake step, then 0.4 s of settling | speed has to go somewhere | new "stop" clip between walk and stance | everybody |
| Head keeps its target | the eye holds on to the face | `C_head` in room space | all M1s |

**Also seen, for later:** footstep and landing sounds per floor material, dust on sand and snow, stamina bar beside the body.

---
## 2 Atomic Explosion
`TRAIN vfx atomic explosion.mp4`, 30 fps. Plays twice (0:00 near, 0:12 far).
![[ref_atomic.jpg]]

| Technique | Why it works | How we do it | Who gets it |
|---|---|---|---|
| Four stages, each clearly bigger: 1 %, 15 %, 36 %, 43 % of the picture is lit (1.5, 3.7, 4.6, 7.3 s) | the eye gets a new "biggest" every time | three or four mesh sets one after another | Fuga, boss phase 2, Final Invoice |
| False release: a ring bursts out at 2.93 and falls back in by 3.3 | builds pressure | `K.shot` ring forwards, then backwards | any charge move |
| Impact frames sit exactly on the change of stage (1, 2 and about 5 drawings) | nobody sees the swap | `K.ink` over the frame where the meshes change | all ultimates |
| Orange and magenta plus black (black star, black streaks) | two colours stay readable in a huge flash | palette with one black drawing | class palettes |
| Lightning and stars at 8.2, red haze at 9, smoke until 11 | the end tells how big it was | keep 2 s of leftovers | Fuga |

**Watch out:** at 6 to 8 s you can't see the player any more. Fine for a showcase, not for a fight.

---
## 3 Comet Slash
`TRAIN vfx comet slash.mp4`, 60 fps, no sound. Same slash five times.
![[ref_comet.jpg]]

| Time in the slash | Look |
|---|---|
| 0.00 to 0.13 s | the head sweeps round, cyan, dark blue tail |
| 0.17 to 0.30 s | full crescent, pink-white |
| 0.30 to 0.50 s | orange, cracks open, small stars |
| 0.53 to 1.00 s | black shards, thinner and thinner |

| Technique | Why it works | How we do it | Who gets it |
|---|---|---|---|
| Whole life 1 second | short enough for a combo | 1 s cap on slash effects | Dismantle, Cleave |
| Bright for a third, burnt for half | the leftover is what you remember | last half = black drawings | all slashes |
| Colour tells the time | no fade needed | one mesh per colour step | all slashes |
| Breaks into shards | solid things break, they do not fade | 3 or 4 drawings with more and more holes | Dismantle, M1 arcs |
| Fat in the middle, needle ends | speed in a still picture | crescent mesh, not a flat ribbon | M1 swing arcs |

---
## 4 Beam
`TRAIN vfx beam.mp4`, 30 fps, by PidgeyDev.
![[ref_beam.jpg]]

| Time | Beat |
|---|---|
| 2.70 | white glint on the hand, gone by 2.95 |
| 3.4 to 4.3 | the creature rises behind him, camera pulls back |
| 7.3 to 11.6 | charge: purple light on the floor, ring, arcs |
| 12.2 to 12.47 | charge shrinks and dims |
| 12.50 to 12.57 | three impact frames |
| 12.60 | beam at full size, grey brush strokes across the screen |
| 17.50 | white flash, then the beam falls apart into dots until 21.7 |

| Technique | Why it works | How we do it | Who gets it |
|---|---|---|---|
| Glint as the cue | everybody looks at the right spot | `K.star` on the hand | every ability |
| Floor light before the shape | the world reacts first | point light 0.2 s early | all charges |
| Dip before the shot | quiet makes loud | scale and light down for 0.3 s | Piercing Blood, Heavy Sniper |
| Full size on the first frame, one crossing wind stroke | no slow growing | hide the start under impact frames | all beams |
| Beam made of flowing chunks, not a smooth tube, on a picture that is 81 % dark | reads as energy with weight, the dark makes it glow | drawn chunk meshes that swap | Piercing Blood |
| Flash to end it, 3 s of dots | the end is a beat too | one white shape for 3 frames | all beams |

---
## 5 Fire Guy
`TRAIN vfx fire guy.mp4`, 60 fps, by PidgeyDev. A whole ultimate as a cutscene.
![[ref_fireguy.jpg]]

| Technique | Why it works | How we do it | Who gets it |
|---|---|---|---|
| Montage of impact frames: about 12 drawings in 0.5 s (1.1 s), about 20 in 1.2 s for the last hit (31.2 s) | the only place where time stops | full-screen drawings, 2 to 4 frames each | last hit of an ultimate, nothing else |
| Cut on a wipe (16.1 s: the leg covers the screen) | you never notice the camera jump | move the limb through the camera, cut on the full frame | arrival scenes, finishers |
| Breathe in, flat colour, breathe out (27.0 to 27.8 s) | the ring goes IN, then OUT | ring backwards, 0.15 s of one colour, ring forwards | Fuga, gravity |
| Speed lines only at the edges (20.7 s) | speed without hiding the fighters | two groups of streaks beside the camera | Sukuna finisher, dash |
| Every hit in the air gets a small white star and a thin ring, camera stands still (21.1, 21.5 s) | many hits stay readable | cheap star and ring from the pool | Cleave, multi-hits |

**Pixel moment:** 31.6 and 31.8 s, blocks and colour split. Good match for our look.

---
## 6 Purple Orb
`TRAIN vfx purple orb.mp4`, 24 fps.
![[ref_orb.jpg]]

| Technique | Why it works | How we do it | Who gets it |
|---|---|---|---|
| 2.5 s of calm with the finished orb (17 to 19.5 s) | everybody has time to be afraid | hold the pose, only small sparks | long casts, arrivals |
| White picture, then black picture, 3 frames each (19.53 to 19.78 s) | strongest contrast there is | `K.ink` white, then black | ultimates |
| Wind and lifted floor slabs show the power, the orb itself gets smaller | size comes from what is moved | `K.gust` spiral, slabs in floor colour | Yuki gravity, Fuga |
| Blue and red melt into purple, the floor light mixes first | a story in colours | two lights cross over | two-part finishers |
| Slow white-out hides a camera cut (16.3 to 16.9 s) | soft instead of hard cut | white screen over 0.5 s | calm scenes |

**Also:** the subtitle types itself and the key word has the colour of the move. Fits our Fuga subtitle.

---
## 7 Excalibur Morgan
`TRAIN vfx excalibur morgan.mp4`, 30 fps, by PidgeyDev.
![[ref_saber.jpg]]

| Technique | Why it works | How we do it | Who gets it |
|---|---|---|---|
| Camera rhythm: low, face, wide, close, wide | after a close-up the wide shot looks huge | 3 or 4 fixed shots, 0.3 to 1.5 s | arrival, boss finisher |
| The lines on the sword switch on (2.24 to 2.36 s), then their light falls on his face and hair (3.1 to 3.6 s) | the power sits IN the scene, not on top of it | Neon lines on, 0.7 s later a coloured light close to the head | Kamo's bow, Mai's sniper, Sukuna's hands |
| Thin guide line with stars before the beam (16.6 to 17.1 s) | shows where it will hit, fair for the enemy | thin Neon line, 0.5 s | Piercing Blood, Heavy Sniper |
| Sound drops 7 dB just before the shot | the shot sounds louder than it is | duck the charge sound for 0.3 s | all charge moves |
| Behind the beam, red and violet shapes swap every few frames | wild, but only two colours | two flat mesh sets in turns | boss beams |

**Watch out:** from 4 to 8 s everything is white and pink, nothing can be read. We need darker gaps.

---
## 8 Astra 6.3
`TRAIN vfx astra pixel cutscene.mov`, 30 fps, TikTok by bbstudios4, small picture (360 px wide). The same scene three times.
![[ref_astra.jpg]]

> [!tip] The best example of the user's **retro pixelated** look so far.

| Technique | Why it works | How we do it | Who gets it |
|---|---|---|---|
| Cubes, solid and wire, instead of round sparks | fits the blocky bodies | two pooled cube meshes | hit sparks, embers, black flash |
| Flat horizontal bars, new ones on every frame for about half a second, some pink in all the blue | looks like a broken screen | 10 to 20 thin Neon parts, new place and length each frame | glitch, dodges, arrivals |
| Square tunnel that spins fast, about 15 degrees per frame (1.5 to 2.0 s) | speed and depth with one simple shape | 8 to 10 square rings in a row, each turned a bit further | dashes, domain entry |
| Impact frames in small groups, every frame a new picture: red negative, violet, cyan (0.5 s), later black and white, then violet (10.5 and 11.2 s) | the coloured one leads back into the scene | `K.ink`, then a flat wash | abilities |
| One blue family: 75 to 80 % blue, only 3 to 4 % pink (measured) | busy but calm to look at | fixed palette per class | everybody |

---
## 9 These cuts
`REF sukuna these cuts.mp4` (in `References/Media/`, sent by the user 2026-12-22 for Dismantle). Anime clip, 640 x 360. Used for [[Sukuna Cuts]].
![[ref_kai.jpg]]

| Technique | Why it works | How we do it | Who gets it |
|---|---|---|---|
| A cut is a black core with a hard white edge. It appears wide and soft and is sharp after about 4 frames (1.20 to 1.35 s) | reads as a slit in the picture, not as a light | `Kai` and `Cut` drawings, white-hot for 0.03 s, then ink | every slash of Sukuna |
| Two lazy flicks of the fingers, body turned away (0.70 to 1.15 s) | he doesn't care, so he looks dangerous | small hand, no big wind-up | start of Dismantle |
| Flips: tucked, then thrown wide open, laughing (21.7 to 23 s, 49.5 to 51.1 s) | two clear silhouettes per flip | `airR` / `airL` keys: tuck, then arms and legs out | Dismantle, 4th M1 |
| The big one is a black torn mass with a straight front edge that breaks into slivers (41.5 to 42.05 s) | size without glow | `Great` set, 7 drawings | last cut of Dismantle |
| Glint, then the whole picture white and black for 2 to 6 frames (45.7 to 46.4 s). Things fall apart half a second after the line (68.6 to 69.15 s) | the eye sees the cut first, the damage after | `ink()` on contact only, lines hang in the air and flare up at the throw | Cleave, Dismantle |

---
## 10 Sukuna flame scene, extended (anime)
`REF fuga anime extended.mp4`, 24.7 s, 640 x 360, sent 2026-12-22 for [[Flame Arrow]]. Careful: some shots are Jogo's hands, not Sukuna's (dark bands on the wrists = Sukuna).
![[ref_fuga_anime.jpg]]

| Technique | Why it works | How we do it | Who gets it |
|---|---|---|---|
| The body stands still, only the burning hand sweeps from the belly to the hip (1.5 to 2.1 s) | calm = he is in control | chest turns, feet don't move | Flame Arrow, every slow cast |
| One palm hangs over the fire, the other comes up under it (8.4 s) | the fire looks held, not stuck on | hands follow the surface of the ball | Flame Arrow |
| Hands pulled apart: a braided rope stands between them, then it is HELD for 0.8 s (9.2 to 10 s) | one clear picture people remember | `Braid` between both fists, 12 frames of nothing | Flame Arrow |
| The other hand hooks the fire off the fingertips and draws it back (19.4 s) | the arrow comes out of the fire, it doesn't just appear | arrow grows while the arm goes back | Flame Arrow |
| It swells, then collapses into a small hard arrowhead (19.8 to 20.3 s) | big, then small and dense = power | size curve with one overshoot, burst | every charge move |

---
## 11 Sukuna's fire arrow (Roblox)
`REF fuga roblox fire arrow.mp4`, 29.8 s. Same request.
![[ref_fuga_roblox.jpg]]

| Technique | Why it works | How we do it | Who gets it |
|---|---|---|---|
| One arm up over the head in 0.5 s, down onto the other in 0.1 s | slow up, fast down = weight | keys 48 to 89 up, 89 to 96 down | Flame Arrow |
| Rings of fire on the floor from the first second | shows from far away that something is coming | `Swirl` drawing | Flame Arrow, domains |
| Big four-point stars, white, gold and black, in the sky while he forms it | feels bigger than him | `K.star` | not used yet |
| Thin white line through the picture just before the arrow is there (12.4 s) | tells the eye where to look | glint on the crush | Flame Arrow |
| The arrow is held for five seconds | the threat is the hold, not the shot | 0.75 s in our game, people have to play | Flame Arrow |

**Not copied:** his hands roll round and round each other. On our figure that looks like a little dance (Rule 21).

---
## 12 Fuga VFX showcase, Ako_Shiba
`REF fuga vfx showcase.mp4`, 16.7 s, 1280 x 720. The user sent a picture out of this one: "the arrow looks better like this in this photo i like this a lot".
![[ref_fuga_showcase.jpg]]

| Technique | Why it works | How we do it | Who gets it |
|---|---|---|---|
| The arrow is a white-hot V with a yellow edge, nothing else | readable from any distance | `Bolt` drawing, solid | Flame Arrow, look "clear" |
| Broad yellow strokes circle him on the floor and get wider with the draw | everything turns round him | `Swirl`, grows until the release | Flame Arrow, look "clear" |
| Long thin lines whip over the floor far outside the circle | speed and size for free | streaks in `Swirl` | big casts |
| The haze is orange and see-through, the lines are bright and hard | depth without mud | thin fire, solid heart | look "clear" |
| After the shot both arms stay in one long line for 0.5 s (8.45 to 9.2 s) | the follow-through sells the force | release pose held 18 frames | Flame Arrow |

---
## Contradictions between the videos
- **Calm or constant fire?** Purple Orb and Beam wait before the hit, Excalibur and Astra never rest. We follow the calm ones: in a real fight people have to read the attack.
- **Soft glow or flat shapes?** Atomic, Orb and Excalibur use a lot of soft glow. Our style is flat (Rule 18). Take their timing, not their glow.
- **Round or square?** Only Astra is square. That is our choice for small pieces.
