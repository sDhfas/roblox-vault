# Final report: optimization and release readiness (2026-12-23, night)

**Verdict: NEEDS ADDITIONAL TESTING.** The game runs clean with four players in Studio. What is missing for "ready for public testing" are tests I cannot run from here: a phone, real internet delay, a full server, and saving.

1. **Problems found at the start:** one error in a round stopped all rounds in that server for good. Clients could send broken numbers that reached physics. No limits on messages. The server moved Sukuna's wheel every frame. The lobby wind used three quarters of all script time. Fallen players were counted as alive. Small leaks per round. First use of Reggie stuttered.
2. **Fixed:** all of these.
3. **Files changed:** MatchService, MoveService, CombatService, MaiService, RollService, ClassService, BossPhaseService, MatchProgressService, RewardService, SpawnService, RoleService, EncounterService, Client, EncounterController, WindController, PerformanceController, KaiFX, FugaForge, KaiData, SukunaClips. New: RemoteGuard, HaloController. The test scripts are out of the place again (`harness/`).
4. **Performance:** `baseline/metrics.md` and `benchmarks/after-batch-1.md`.
5. **Memory:** object count after a four player round is exactly what it was before it. Hours of play: not measured.
6. **Network:** 1 kB/s from the server in a four player fight, plus movement. The wheel no longer costs anything.
7. **Combat:** damage unchanged (checked against the data files). Damage from several attackers adds up exactly. Cooldowns and stuns hold.
8. **Animation:** Flame Arrow v10 (the whole body moves). Older clips still have legs that dip into the body (known-issues).
9. **Effects:** three graphics levels, picked by itself on slow devices. Warnings of attacks always stay visible.
10. **Security:** every message is checked for type, size, number and rate. Damage, hits, roles, rewards and saves are decided by the server only.
11. **Tests:** `test-results/`. 48 of 48 with four players, plus the one player checks.
12. **Failed or blocked:** saving (Studio has no access to data stores), delay simulation (the setting does not reach the simulated players).
13. **Remaining bugs:** `known-issues.md`.
14. **Risks nobody has checked:** phones, 10 to 60 players, real delay, long sessions.
15. **Next steps:** publish to a private test server, play three rounds with friends (one on a phone), watch the developer console, then decide.

## Added at 06:00, after the four new classes went in
- Place version **401** = optimization + four new classes + the other Claude's aura system. Not published. Version 384 is the one without the new classes.
- One more real problem found and fixed: effects of all characters piled up while a player's window was minimized (over 1,700 blocks after 28 casts, now 0).
- Verdict stays **NEEDS ADDITIONAL TESTING**, for the same reasons: phone, real delay, full server, saving. New on that list: nobody has seen Mechamaru's effects in Roblox yet, and nobody has listened to the new sounds.
