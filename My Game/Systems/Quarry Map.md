---
tags: [system, map]
status: waiting for the user's look
updated: 2026-12-24
---
# Quarry Map (the second map)
Back to [[Systems Index]] · [[00 Start Here]] · pictures: [[REF - Quarry (4 pictures)]] · the user's text: [[PROMPT - Quarry Map (2026-12-23)]]

> [!info] State: in the game, place version 509, **not published**. The city (`ShibuyaArena`) was not touched.

![[Quarry map 1 from above.jpg]]
![[Quarry map 2 overhang.jpg]]
![[Quarry map 3 from level 2.jpg]]
![[Quarry map 4 boss walks out.jpg]]

## What the user asked for
- "follow this prompt for a SECOND map dont replace the old one leave that one be and make a second one but also look at the obsidian vault notes about map design and look at how he has designed the first map ... and follow the references"
- "make sure it is all high quality renders"

## See it in the game
- Lobby, top right, under FORCE START: the small button **MAP: RANDOM / CITY / QUARRY** (developers only). Press until it says QUARRY, then FORCE START.
- To walk through it in Studio: `ServerStorage.Maps.QuarryArena`, copy it into Workspace, delete the copy afterwards.

## Layout (x = east, z = south, middle of the arena = 0, 0, 1500 in the world)
- **The pit:** about 300 x 300 studs, uneven outline, not a circle. Pale worn track through the middle, cracked earth on both sides, grass and gravel at the edges.
- **Level 1** is 18 studs up, **level 2** 38 studs, then the forest and the hills. Players can fight on all three.
- **Landmarks**, one per side, so everybody knows where he is:
  - North: the huge block stack hanging over a **cave with three rough pillars**. Two weak lamps inside. The boss walks out of here. On top stands the crane with a block still hanging on it.
  - West: the **giant fallen stone beam**, a bridge from the pit up to level 1 and 2, with the yellow digger beside it.
  - South-west: the small hut with the oil drums on level 1. South-east: the collapsed slope.
  - East: tumbled slabs like dominoes, the old rails with the cart above them.
- **Ways up:** two ramps in the north, the beam in the west, block steps in the south-west (jump), slides in the south-east and north-east. All walked with the real character in boss size.
- **Story, without words:** work stopped in the middle of a day. The block still hangs on the crane, the digger's bucket is on the ground, the way out in the south is blocked by a landslide.

## How a round picks its map
- `MapService` draws the map. The Shibuya Incident is always the city. Every other round is a draw, never the same map more than twice in a row.
- Attributes on ReplicatedStorage: `Map` (this round), `NextMap` (the next one, so the pictures can load early).
- **A third map** = one more line in `MAPS` in `MapService` and a model with that name in `ServerStorage.Maps`. It needs:
  - `SukunaSpawn` (a part in the middle), `BossSpawn` (position and direction of the walk-out, about 12 studs of free floor behind it), a folder `TeamSpawns`, a folder `Boundary` (invisible walls),
  - the middle near (0, 0, 1500), floor near y = 0.

## Light
- The game has night light for the lobby and the city. `QuarryController` changes to a hazy early afternoon while the camera is at the quarry and puts the old light back afterwards. The numbers are attributes on `QuarryArena.Look`.
- The small card of the boss's entrance says 2:40 P. M. here and 8:31 P. M. in the city.

## Scripts
| Script | What it does |
|---|---|
| `Services.MapService` (new) | draws the map, dev button, puts players back who fall under the ground |
| `Controllers.QuarryController` (new) | light, haze, dust, sand trickling from the overhang, camera stays in front of the rock |
| `StarterPlayerScripts.DevMap` (new) | the MAP button |
| `ServerStorage.QuarryBuilder` (new) | puts the map together from the uploaded meshes, only for rebuilding |

> [!warning] For the friend: lines added to shared scripts
> - `MatchService`: one `require` of MapService at the top, and in `loadArena` the model comes from `MapService.Pick(match and match.Shibuya)`.
> - `Main`: `"MapService"` before `"MatchService"`. `Client`: `"QuarryController"` after `"CityController"`.
> - The scripts from before are in `ServerStorage.Backups.BeforeQuarry_20261224`.

## How it was made
- The rock is not hand-placed: my own script cuts the cliffs into blocks along the layers, breaks the edges, bakes soft shadows into the colours and paints stone, dust and ground. Everything is in `ServerStorage.Maps.QuarryArena` as 91 different meshes. **Blender was not used for this one.**
- Upload files: `Assets/VFX/Flame/quarry/up/` (about 190 MB, only on Ac3sz's PC, the folder is in `.gitignore`).
- All asset numbers: `Assets/VFX/Flame/quarry/asset_ids.txt`.

## Numbers
- Collision: 561 simple invisible blocks and wedges, the pretty meshes have none. 95 of 100 test points from above are within half a stud of what one sees, the rest is at the edges of walls.
- Search for places to get stuck: none for sorcerers, none that is real for the boss.
- On the user's PC: 60 frames a second, 211 to 268 draw calls, 270,000 to 340,000 triangles. The city: 162 draw calls, 181,000 triangles. **Not tested on a phone.**

## Open
- The user should look at it, then play a round with several people. It was only tested alone, as the boss.
- Phone test, and LOW graphics.
- Before publishing: the meshes and pictures belong to 1371724734, the place to 3350812505. Same step as [[Bugs]] #85 and #89, the numbers are in `asset_ids.txt`.
- The console lists lines "ContentId ... No asset content representation found". They point at packed copies of the new pictures that Roblox makes by itself (type TexturePack). The pictures show anyway. Look again in a few days.
