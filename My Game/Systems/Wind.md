---
tags: [system, visual, client]
status: done
updated: 2026-12-07
---
# System: Wind
Back to [[Systems Index]] · [[00 Start Here]]

All tree canopies and shrubs lean **the same way**, the direction in `Config.Wind.Direction` (currently roughly west → east), and **gusts travel across the map** along that direction, so you can see a gust roll from one side to the other.

![[Wind_test.mp4]]

## How it works
- `StarterPlayerScripts/Controllers/WindController` (client only, started by `Client`). Nothing is replicated and the server does no work.
- Each canopy/shrub part rotates about a pivot (trees: lower part of the canopy, so the trunk stays put; shrubs: their base) around the axis `up × windDir`, so the top always tips **toward** the wind direction.
- Angle = steady lean + gust × max(0, sin(2π(t·speed/length − position·dir/length)))² + small flutter. The `max(0, …)` means gusts only push one way; the wind never blows backwards.
- `Workspace:BulkMoveTo` once per update; only parts within `Radius` of the camera move.
- Handles streaming: watches the tree/shrub folders for parts arriving or leaving.

## Tuning (`ReplicatedStorage.Shared.Config` → `Config.Wind`)
| Setting | Default | |
|---|---|---|
| Direction | (1, 0, 0.35) | where the wind blows **to** |
| TreeLean / TreeGust | 1.6° / 1.8° | |
| ShrubLean / ShrubGust | 2.5° / 3.0° | |
| GustSpeed / GustLength | 38 / 140 studs | how fast / far apart gusts are |
| Flutter | 0.35° | |
| Radius | 320 (phones 160) | |
| Rate | 30 Hz (phones 20) | |

## Tested
In a playtest the canopies moved exactly along the wind direction (dot = 1.00) with gust peaks around 0.4 studs; all 209 shrubs were picked up. Video above.

## Hanging lanterns (session 16)
- New kind `"lantern"`: watches `Workspace.Lobby.HangingLanterns.Lanterns`. Each PaperLantern model has a `HangPoint` attribute, and every part rotates around that point.
- Config (optional, defaults in the code): `LanternLean` 3°, `LanternGust` 7°, `LanternSwing` 2.5° (slow pendulum, about 1.9 rad/s).

## Stronger wind (session 17, v64)
- The wind is a **client** script, so nothing moves in Edit mode. Press Play to see it, and players only see it after you publish.
- Values now: TreeLean 2, TreeGust 5, **TreeSway 1.8** (new), ShrubLean 3, ShrubGust 6, **ShrubSway 2.5**, Lantern 3/7/2.5, Flutter 0.6, GustSpeed 30, GustLength 110.
- The sway is `sin(t·1.9 + seed)·Sway`, added on top of lean + gust + flutter.
- Tested: canopies move about 0.9 studs on average and up to 1.6 studs (was about 0.4).
