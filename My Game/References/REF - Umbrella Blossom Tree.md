---
tags: [reference, tree, environment]
type: image
source: sent by me in chat (IMG_8482.jpeg)
date: 2026-12-07
---
# REF - Umbrella Blossom Tree
Back to [[References Index]] · [[00 Start Here]]

## The reference
![[REF_umbrella_tree.jpg]]
**Use for: shape only. Ignore the pink color; keep our green scheme.**

## What's in it
A large **artificial cherry-blossom tree** being finished in a factory or workshop (a worker, steel pipes and a palm-tree prop in the background). It has a thick, twisting dark-brown trunk on a metal base plate. The trunk splits into about 5 gnarled limbs that spread outward and slightly up, holding a **very wide, flat, umbrella-shaped canopy** of dense pink blossom clusters with small green leaves.

## Study
- **Silhouette:** about twice as wide as it is tall. The canopy is a flat dome, and the underside is open so you can walk under it.
- **Trunk:** S-curve twist, flared base, deep vertical bark grooves, dark against a bright canopy.
- **Limbs:** visible under the canopy. They give it structure and make the "umbrella ribs" readable.
- **Canopy:** made of many clusters, not one blob, and the edges break up into smaller clumps.

## How it would work in Roblox
- **Mechanics:** a centerpiece tree players can walk under. Good for a meeting spot in the lobby, an NPC/quest giver, or a spawn point.
- **UI:** none required. Could host a ProximityPrompt (e.g. "Sit" or an NPC talk prompt) at the base.
- **Layout:** one per area as a landmark, not scattered. Give it room: the canopy is ~20 units across.
- **Style:** low-poly, same baked bark and leaf textures as [[Green Tree Model]]. Optional falling-leaf ParticleEmitter (green leaves) under the canopy.
- **Scripting ideas:**
  - Canopy MeshPart `CanCollide = false`, trunk collides (use a simple Box or Hull collision fidelity for performance).
  - Wind sway: tween the canopy MeshPart's CFrame slightly on the client (a small looping rotation), so the server doesn't have to send it.
  - Use `CastShadow` on the canopy for the shady area under it.

## Research
- Trees like this are **commercial artificial trees** (fiberglass/resin trunk over a steel frame, with silk flowers wired onto the branches). They're used as decor centerpieces for weddings, malls and hotels. That's why the shape is so idealised and symmetrical.
- The shape is based on **Japanese cherry (sakura)** trees, which in gardens are often pruned into wide, low, spreading forms. The real-life "umbrella" look comes from the branches growing out more than up.

## Takeaways for [GAME NAME]
- A **landmark tree** for the JJK lobby or campus (sakura trees fit the Jujutsu High / Japanese setting).
- Wide flat canopy + twisted trunk = instantly different from the round [[Tree Variants]].
- Use it once or twice as a focal point, and the round variants as filler.
- A pink version later could be a seasonal/event swap (same mesh, new leaf texture).

## Related
- Built from this: **TreeUmbrella**, in [[Tree Variants]]
- Systems: none yet (could link to a future lobby/environment system note)
