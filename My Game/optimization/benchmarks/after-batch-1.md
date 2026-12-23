# After batch 1 and 2 (place version 384)

Same way of measuring as `baseline/metrics.md`.

| What | Before | After |
|---|---|---|
| Wind in the lobby, script time | 2.0 - 2.7 % | 0.87 % |
| Sukuna's wheel | server moves it 60 times a second and sends it to everybody | every client turns its own copy, server 0 |
| Arena clone | before the black screen | behind the black screen |
| Reggie's first use | 81 ms worst frame | models are preloaded in the first seconds of the session (single-session effect, not measured again) |
| Objects in the world after a round (server, 4 players) | - | 17504 before, 17504 after |
| Network from the server, 4 players fighting | - | 1 kB/s + physics |
| Worst server frame in a fight, 4 players | - | 8 - 16 ms |
| Worst server frame at round start, 4 players | - | 131 - 143 ms, one frame, black screen is up |
| Worst server frame at round end, 4 players | - | 78 - 97 ms |

NOT MEASURED: real latency (the lag setting does not reach the simulated players), more than 5 players, phones.
