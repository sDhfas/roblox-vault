# Test scripts of the night (2026-12-23)

They were in the place while the four classes were built and are out again since the last save. To test again, put them back:

| File | Goes to | What it does |
|---|---|---|
| `NightHarness.lua` | `ReplicatedStorage.NightHarness` (ModuleScript) | one player: fixed camera, class switch, and `ABUSE`: every move normal, six at once, stunned, knocked, class changed, nonsense as aim, killed |
| `NightTest.server.lua` | `ServerScriptService.NightTest` (Script) | real rounds with 4 or 5 simulated players, about 45 checks, gives a report back |
| `NightTestClient.client.lua` | `StarterPlayerScripts.NightTestClient` (LocalScript) | the players' half of it |

**One player:** press Play, then in the command bar
- server: `require(game.ReplicatedStorage.NightHarness).server()`, then `_G.HOME(22)` puts him in front of the dummy
- client: `require(game.ReplicatedStorage.NightHarness).client()`, then `_G.SETUP("RyuIshigori", "HIGH")` and `_G.RUN({ { "GraniteBlast", 2 } })`
- server: `print(_G.ABUSE({ Class = "RyuIshigori", Act = "RyuAct", Moves = { { "GraniteBlast", 0.55, 20, 2 } } }))` = id, wind-up, damage, seconds until it is over

**Several players:** `game:GetService("StudioTestService"):ExecuteMultiplayerTestAsync(4, { Suite = "night", Players = 4 })`, new classes: `(5, { Suite = "night", Players = 5, Kit = "new" })`. Takes 2 to 3 minutes and returns the report.

