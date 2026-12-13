---
tags: [system]
status: done
---
# Domain Emergence (roll-pad cutscene v2)
Back to [[Systems Index]] · reference [[REF - Domain Exit (Toji)]] · log [[Changelog]]

## What it does
When a player steps on the roll pad, the server fires `RollStart`. `RollController` then calls `CutsceneController.Play(center)`, which yields until the player stands on the domain sea for the roll screen. `Finish()` brings them back to the lobby.

| Shot | Time (domain) | What you see |
|---|---|---|
| Lobby 1 | 1.7 s | The vortex opens in the roll pavilion floor and the player is pulled to the middle |
| Lobby 2 | 1.4 s | He drops in backwards, flailing (Fall clip); then cut to black |
| A | 0–1.4 | Top-down into the spinning vortex (streaks, cyan rim, foam, sparks, ripples) |
| B | 1.4–2.85 | The hole closes into black water; a hand reaches out, goo sleeve on the forearm, black drips (head hidden) |
| C | 2.85–4.3 | Camera rolled 180°, low: he bursts out head first with goo on the head; splash crown, spray, goo drops, white flash; goo slides off at 3.75 |
| D | 4.3–5.7 | Top-down: he flies up toward the camera, arms spread, with big ripples below |
| E | 5.7–7.8 | Falls, lands in a crouch with a small splash, stands; the camera eases to the roll-screen framing; a small black puddle stays under him |

## Pieces
- `StarterPlayerScripts/Controllers/CutsceneController`: shots, camera, events, goo, drips. API: `Play(center)`, `Finish()`, `IsActive()`.
- `Controllers/CutscenePlayer`: decodes `Shared.CutsceneClips` and writes joint `Transform` every `Stepped` (Catmull-Rom between frames).
  - No uploaded animation needed, so it works live.
  - Clips were authored for a standing HumanoidRootPart height of 3; other avatars get an offset.
- `Controllers/PortalFX`: builds the portal from `ReplicatedStorage.CutsceneFX.Portal`.
  - `target` (size), `flatTarget`, `spin`, `SetVisible`, `Ripple`, `Splash`, `Update`.
- `ReplicatedStorage.CutsceneFX`: `Portal` meshes (BaseCFrame/BaseSize attributes), `Goo` meshes (Offset attribute), `Textures` (image IDs as attributes).
- Blender source: vault `Assets/DomainFX/DomainEmergence.blend` (scene **R15Anim**: mannequin, keyframes; Emerge frames 1–235, Fall 401–437, Stance 501–597). Baked JSON: `cutscene_anim.json`.

## Editing the animation
1. Open `DomainEmergence.blend` and change the keys on the `J_<joint>` empties / `HumanoidRootPart` (Roblox axes: X right, Y up, −Z forward).
2. Re-bake at 20 fps to JSON (bake script in the session 19 log). Re-encode to 12-bit base64, keeping every other frame for Emerge/Fall and every 8th for Stance.
3. Replace the strings in `Shared.CutsceneClips` and check the checksums.

## Notes and known limits
- The Blender funnel mesh is inside-out in Roblox, so a black Neon core disc is the hole.
- Blocky avatars have slab hands, so the hand shot looks better with mesh-hand avatars.
- Only the local player sees the cutscene. Other players just see the character teleported.
- Performance: about 16k tris of portal meshes + 4k goo, only while the cutscene runs. Particles are short bursts. Everything is destroyed in `Finish()`.

![[Emergence_launch.jpg]]

## User feedback (2026-12-07)
- **Correction (session 23): DOES want orbiting parts around the portal**, but polished. The old dashed swirl marks and foam strips looked bad and stay removed. The replacements are the Blender OrbitFX crescent streaks (smooth, tapered, droplet trails), kept out at radius about 14–16 per the user. Keep any future orbiting pieces at this polish level.
- **Doesn't like the little black/white cubes/shards flying off** (the `burst()` debris in CutsceneController). It's "fine" for now, but don't use this kind of debris in future effects. Prefer water/goo splashes instead. Candidate to remove or replace.
- Next idea: sound effects for the cutscene (see the Changelog when done).

## Sound effects (session 20)
All synthesized; source script `Assets/DomainFX/sfx/synth.py` (the .ogg files are next to it). IDs are attributes on `CutsceneFX.Sounds`.

| Cue | Sound | When |
|---|---|---|
| Lobby, vortex opens | vortex_open 0.8 | lobby shot 1 |
| Lobby, drop in | fall_whoosh 0.9 | lobby shot 2 |
| Domain ambience | water_loop 0.55, looped | domain start; **all sounds fade out over 1 s once the roll menu is up** |
| Domain vortex | vortex_open 0.6 at 0.85 pitch | domain start |
| Hand breaks the water | hand_emerge 1.0 | s = 1.85 |
| Burst | burst_splash 1.0 | s = 3.15 |
| Goo falls off | goo_drips 0.7 | s = 3.75 |
| Launch | launch_whoosh 0.9 | s = 4.3 |
| Falling back | fall_whoosh 0.45 at 1.25 pitch | s = 5.7 |
| Landing | land_splash 0.9 | s = 6.5 |

To change a sound, edit `synth.py`, regenerate it, upload it as Audio and swap the attribute.

## White water (session 21)
- `CutsceneFX.Water` (Blender, asset 90011752487386):
  - `WaveRing` drives `PortalFX:Ripple(r0, r1, life, alpha)`: radius grows r0→r1; the crest height is about (0.9 + 0.06·r) studs and rises then falls.
  - `SplashJet` and `Droplets` are used by `PortalFX:Splash(power)`.
- Each mesh has an `Offset` attribute (its centre relative to the origin), which is scaled together with the mesh.

## Orbiting streaks (session 23)
- `CutsceneFX.Portal.OrbitInner` / `OrbitOuter` (asset 139102947986372).
- Spin speeds are in `PortalFX` SPIN (0.95 / 0.6).
- To move them in or out, scale X/Z of `OrigSize` and the X/Z position of `OrigCFrame`, then write the results to `BaseSize` / `BaseCFrame`. The current factor is 1.3.
