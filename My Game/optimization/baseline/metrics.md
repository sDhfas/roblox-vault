# Baseline, place version 377 (before any change)

Measured in Studio, one player, the user's PC, playtest on the lowest graphics level, capped at 60 FPS. "Script time" = share of one processor core.

| Scenario | Script time (client) | Worst frame | Draw calls | Triangles | Notes |
|---|---|---|---|---|---|
| Lobby, standing still | 2.4 % (WindController alone 1.75 - 2.4 %) | - | 292 | 224k | render CPU 3 - 4 ms, GPU 0.5 ms per frame |
| Round start | - | server 78 ms (cloning the arena 31 ms) | - | - | the black screen was not up yet |
| Back to the lobby | - | server 50 - 74 ms | - | - | the arena is removed |
| Yuki, Kamo, Mai, Sukuna: all four moves | - | client 20 - 27 ms | - | - | nothing left behind afterwards |
| Reggie: all four moves, first time in a session | - | client 81 ms, 11 frames over 25 ms | - | - | second time: none (models were still loading) |
| Server, whole round | about 0 | - | - | - | |

NOT MEASURED: phones and consoles, a full 60 player server, high graphics levels (the PC was to stay cool), memory over hours.
