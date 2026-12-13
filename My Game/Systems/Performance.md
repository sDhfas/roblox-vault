---
tags: [system, performance, mobile]
status: done
updated: 2026-12-07
---
# System: Performance (mobile-first)
Back to [[Systems Index]] · [[00 Start Here]]

## Results (2026-12-07 pass)
| What | Before | After |
|---|---|---|
| Tree triangles (241 trees) | ~760k | **~240k** (−68%) |
| Tree textures | 2 × 1024² | **2 × 512² dark**, shared by every tree |
| Domain parts loaded in lobby (client) | 10,504 | **0** (streams in on teleport) |
| Lobby parts with CanTouch | ~2,300 | **0** (no script uses Touched) |
| Parts casting shadows | ~3,800 | ~1,700 |
| DepthOfField + SunRays on phones | on | **off** (auto) |

## What was done
1. **Tree LODs:** the 16 courtyard trees keep full detail (~3.15k tris). The 225 trees outside the walls (players can't reach them, because the Barrier stops them) use low versions: **700-tri canopy + 120-tri trunk ≈ 820 tris**. Templates: `ServerStorage.TreeTemplatesLow`.
2. **Unreachable trees:** CanCollide/CanTouch/CanQuery off, CastShadow off, CollisionFidelity Box, RenderFidelity Performance, model `LevelOfDetail = StreamingMesh` + `ModelStreamingMode = Atomic` (phones get a cheap imposter mesh when the tree is streamed out).
3. **Dark textures** (also fixes "too bright"): leaves ×0.62 brightness, 85% saturation; bark ×0.75. Images 115154593556417 (leaves), 73790368547352 (bark). Applied via `TextureID` on every tree.
4. **Domain streaming:** `Domain` and `Domain.Island` were **Persistent**, so every phone loaded 10.5k parts all the time. Now Default (Swirl = Atomic). The Domain model carries attribute `CenterPosition`, and [[Scripts Index|CutsceneController]] uses it + `RequestStreamAroundAsync` + `WaitForChild("Swirl", 2)`. Tested: teleport, swirl, roll screen and return all work.
5. **Lobby/Domain cleanup:** CanTouch off on all parts (Hakari excluded); CastShadow off on `Lobby.Detail` (1,995 leaves/petals/bamboo bits) and every part smaller than 2.5 studs; Domain shadows off.
6. **PerformanceController** (new client module, runs first in `Client`): on touch-only devices or graphics level 1–4, disables DepthOfField + SunRays; re-enables if quality goes up.
7. **Bug fix:** original `GreenTree` was unanchored (physics simulating it). Now anchored, canopy non-collidable like the rest.
8. All tree packages unlinked (stops the "Modifying packages" pop-up that froze Studio).

## Rules for future building
- Anything players can't reach: no collision/touch/query/shadow, Box fidelity, Performance render fidelity.
- Big far-away areas: **never Persistent**. Stream them and use `RequestStreamAroundAsync` before teleporting.
- New trees: ~3k tris max near players, ~800 tris for background. Reuse the 2 shared dark textures.
- Don't add `Touched` unless needed (CanTouch is off by default in the lobby now).

## How to collision-check after optimizing
Box collision fidelity makes overlap checks report false hits (rough boxes overlap even when the meshes don't). To check properly: temporarily set every tree part `CanQuery = true` + `CollisionFidelity = Default`, run GetPartsInPart, then restore the saved values. Ground raycasts must use an **Include** filter (Ground + Terrain), or they hit PetalField/MistField.

## Ideas not done yet
- Test on a real phone (Studio Device Emulator → low-end phone) and use MicroProfiler.
- Domain.Island is 9,551 parts. Merging into a few meshes in Blender would cut memory a lot when it streams in.
- MainHall has 533 parts; same idea.
