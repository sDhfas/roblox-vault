# Overnight optimization: progress (2026-12-23)

> Started 00:02 by the user before going to bed. Rules for the night: no questions, no permission prompts, backup before big changes, never publish,
> playtests on lowest graphics and 60 FPS, save often, close the apps at the end. Whoever picks this up: read this file first, then "Exact next action".

## Where things are
- Place: Cursed Throne: Jujutsu Showdown (92799164919819), Team Create. **Full backup = place version 377** (Creator Hub > Places > Version History). Before the new Flame Arrow: version 364.
- All 119 scripts of version 377 are exported into a git repository in the cloud workspace (`/home/claude/game`, commit "Baseline"); a copy goes into `optimization/baseline/`.
- Rojo: not set up. Git on the PC: not reachable from here. Studio tests: yes, one player at a time, through the Studio connection.
- Somebody else is in the Team Create session tonight (Godzill0102). Every edit is therefore a small find-and-replace on the CURRENT source, never a whole file.

## Current phase
1 (audit: server scripts read completely, client scripts partly) and 3-8 in small batches

## Done
- 00:05 Playtest graphics on the lowest level, capped at 60 FPS (it ran at 240). PC does not sleep any more (was: sleep 45 min, hibernate 1 hour).
- 00:20 Flame Arrow v10: the whole body moves now, 7.2 s instead of 6.1. Arrow = golden light inside a body of fire. Version 377.
- 00:27 Backup saved (377), script export, baseline commit.
- 00:45 Batch 1 (saved, see `audits/audit.md` for the why):
  - MatchService: an error inside a round costs that round, not the server (tested with a round broken on purpose). Map loads behind the black screen.
  - RemoteGuard (new): limits per message and refuses NaN / infinity. MoveCast, M1, GunShot, RollAction, DevAction go through it. Tested with garbage and a flood of 4000 messages.
  - Sukuna's wheel is drawn by the clients (HaloController, new) instead of being moved by the server 60 times a second.
  - WindController: near trees full rate, far ones take turns, nothing behind the camera. Script time in the lobby 2.3 % -> 0.9 % of a core.
  - PerformanceController: Graphics = HIGH / MEDIUM / LOW, steps down by itself on slow devices, preloads Reggie / Kamo / weapon models.
  - Small leaks: BossPhaseService, MatchProgressService, RewardService, EncounterController.
  - Regression: M1s and moves of Yuki, Kamo, Reggie, Mai hit the dummy for exactly the damage in the data files.

## Exact next action
Audit the rest of the client scripts, measure a full round (server + client), then the next batch.
