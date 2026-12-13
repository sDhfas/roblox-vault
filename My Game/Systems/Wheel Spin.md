---
tags: [system, visual, client]
status: done
updated: 2026-12-07
---
# System: Wheel Spin (Daily Spins wheel)
Back to [[Systems Index]] · [[00 Start Here]] · model: [[Stations and Roll Station]]

![[Wheel_test.mp4]]

`StarterPlayerScripts/Controllers/WheelController` (client only, started by `Client`). Purely visual: **it does not pick prizes.** A real daily-spin reward must be decided by the server (and the client then animated to land on the server's result).

## Loop
1. **Idle:** slow turn, 12°/s, for 8–13 s.
2. **Spin:** 3–5 turns over 5.8 s with ease-out-quint (fast start, long satisfying slow-down), random landing.
3. **Rest:** 2.5 s still, then back to idle.

- Disc (`Lobby.Stations.Kept.WheelDisc`, with the prize labels) + `Visual.Pegs` rotate together about the axle (`BulkMoveTo`).
- `Visual.Pointer` kicks back when a peg passes the top and springs back (bigger kick when the wheel is fast).
- `Visual.BulbA` / `BulbB` alternate on/off: every 0.4 s idle, every 0.07 s while spinning.
- Only animates when the camera is within 260 studs.

## Tuning (top of the module)
`IDLE_SPEED`, `IDLE_TIME`, `SPIN_TURNS`, `SPIN_TIME`, `REST_TIME`, `PEGS`, `POINTER_KICK`, `NEAR`, bulb colours `ON`/`OFF`.

## Next step (idea)
Hook it to the real Daily Spins reward: server picks the prize → fires a RemoteEvent with the segment → client spins to land exactly on that segment.
