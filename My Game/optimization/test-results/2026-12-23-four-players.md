# Four simulated players, real rounds (place version 384): 48 passed, 0 failed

Run with Studio's own multiplayer test (one server, four clients, a fifth joins in the middle), about 2 minutes 15 seconds. Script: `NightTest` (server) +
`NightTestClient`. They do nothing unless Studio starts them as a test. Copy: `checkpoints/scripts_v384.zip`.

| Area | Result |
|---|---|
| Everybody joins, saves load, body in the lobby, class change arrives | PASS |
| Nobody can hurt anybody in the lobby | PASS |
| Round starts, exactly one Sukuna (the one who was drawn), everybody in the arena | PASS |
| Sukuna walks in, 1.4x, free to move, health fits the number of sorcerers, one wheel on every screen, nobody stuck on black | PASS |
| Sorcerers cannot hurt each other | PASS |
| Three attackers at the same time: the damage adds up exactly (52 of 52), the server's tally is the same | PASS |
| A move on cooldown does nothing | PASS |
| A stun breaks a wind-up | PASS |
| Sukuna's Cleave hurts his target (8 x 3.4 + 11.2) | PASS |
| Joining in the middle: waits in the lobby, no role | PASS |
| A sorcerer falls: out, counted, watches somebody who is alive | PASS (the count was one too high before: fixed) |
| A sorcerer leaves: Sukuna's health follows, the round goes on | PASS |
| Sukuna falls: results for everybody, lobby, full health, normal size, no roles, arena gone, nothing left over on any client | PASS |
| Second round: another Sukuna. He leaves: a sorcerer takes over with the same share of health and the right size | PASS |
| A round that breaks on purpose: lobby again, the next round starts | PASS |
| A round that runs out of time ends by itself | PASS |
| Errors or warnings on the server or on any client | none |
| The movement check never punished an honest player | PASS |

## One player (earlier tonight)
| Area | Result |
|---|---|
| M1 combo of Yuki, Kamo, Reggie, Mai against the dummy: exactly the damage in the data files | PASS |
| Yuki's, Kamo's, Reggie's four moves: exactly the damage in the data files | PASS |
| Flame Arrow v10 from start to explosion, console clean; stunned in the wind-up: everything gone | PASS |
| NaN, infinity, wrong types, 4000 messages at once to every remote | PASS (no errors) |

## Not tested
Real latency and packet loss. More than five players. Phones, tablets, controllers. Saving (Studio has no DataStore access: Bug 28). Mai's rifle, sniper and rocket damage.
