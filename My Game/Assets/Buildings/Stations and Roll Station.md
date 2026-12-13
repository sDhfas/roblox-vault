---
tags: [3d, blender, roblox, building, archive]
status: in-roblox
date: 2026-12-07
place_version: 57
---
# Stations (chests, wheel, boards, pads) + Roll Station
Back to [[Assets Index]] · [[00 Start Here]] · method: [[Building Revamp Pipeline]] · animation: [[Wheel Spin]]

![[Stations_v1.png]]
![[RollStation_v1.png]]

## What changed
| Thing | New look |
|---|---|
| 4 crate chests (Heavenly / Bloodline / Shadow / Cursed) | treasure chests with curved lids, iron straps + corner brackets in the rarity colour, gold lock plates, side handles, octagonal 2-tier stone pedestals with a rarity-coloured ring |
| Pads (crates, Daily Emotes, Donate, wheel) | black slate pads with a bronze rim |
| Donate stand | a **saisen-bako** offering box in the middle of the pad |
| 3 leaderboards | **kosatsu** notice boards: dark posts on stone feet, bronze frame, small slate gable roof |
| Wheel frame | bronze rim with **24 bulbs** (two alternating groups for a chase), 12 gold pegs that turn with the disc, gold hub, black-lacquer A-frame legs on stone feet, red pointer |
| Roll Station | shrine pavilion: red-lacquer round posts on black bases, beams + nuki ties, bracket corbels, **curved pyramid roof** with upturned corners, rafter tails, gold finial, 4 hanging paper lanterns |

## Kept as the original parts
Every sign billboard (CRATES, the 4 crate names, DAILY SPINS, DAILY EMOTES, DONATE, LEADERBOARDS, CLASSES), the 封印 ofuda charms, all PadGlow rings (and their lights), the 3 leaderboard faces (SurfaceGuis), the WheelDisc (prize labels), the ROLL STATION plaque. `RollArea` (trigger) not touched.
**Removed:** the old server `WheelSpin` script (a 120°/14 s tween), replaced by [[Wheel Spin]].

## Numbers
Stations: 76 parts → 29 kept + 32 invisible colliders + 24 meshes. Roll Station: 16 → 1 kept + 10 colliders + 10 meshes.
Assets: Stations_v2 `100814225201459` (v1 `…` had the pegs fused to the frame, unused), RollStation_v1 `133080557021408`.

## Tests
Placement error 0.000. Overlaps: only pad rims/steps resting on curb/path stones (same as before). The check also reported "walls" for the Stations, but that's impossible (Stations AABB x −63…63, z −457…−341): it's a collision-approximation artefact from meshes whose pieces are spread across the courtyard. Walked up into the pavilion → roll → cutscene → domain → back ✓, no script errors.

## Gotcha
Meshes that combine pieces spread far apart (e.g. all pad rims in one mesh) give false overlap hits even with PreciseConvexDecomposition. Sanity-check with bounding boxes, or split such meshes per object if a precise check matters.
