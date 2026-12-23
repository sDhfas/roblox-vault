# Overnight optimization: progress (2026-12-23)

> Started 00:02 by the user before going to bed. Rules for the night: no questions, no permission prompts, backup before big changes, never publish,
> playtests on lowest graphics and 60 FPS, save often, close the apps at the end. Whoever picks this up: read this file first, then "Exact next action".
> 00:47 the user added a second job: FOUR NEW CHARACTERS (Ryu Ishigori, Kashimo, Choso, Mechamaru). Its own progress file: `My Game/Characters/PROGRESS.md`.

## Where things are
- Place: Cursed Throne: Jujutsu Showdown (92799164919819), Team Create. **Full backup = place version 377**. After the optimization, before the new characters: **version 384**.
- Every script: git repository in the cloud workspace (`/home/claude/game`); copies as zip in `baseline/` (377) and `checkpoints/` (384, 401, 403).
- Another Claude (Godzill0102's) is building an aura system in the same place tonight: `Shared.Aura`, `Shared.AuraFX`, `AuraService`, `AuraCrateService`, `PurchaseService`, small lines in Main, MoveService, StatusService, DamageService, CasterKit, YukiService, ReggieService, MoveController. Never overwrite those. Every edit is a small find-and-replace on the CURRENT source.

## Done
- 00:05 Playtest graphics on the lowest level, capped at 60 FPS (it ran at 240). PC does not sleep any more (was: sleep 45 min, hibernate 1 hour).
- 00:20 Flame Arrow v10: the whole body moves now, 7.2 s instead of 6.1. Version 377.
- 00:45 Batch 1 (`audits/audit.md`): round loop survives errors, message limits, wheel on the clients, wind takes turns, graphics tiers, leaks. Version 379.
- 01:00 Batch 2: a fallen sorcerer is no longer counted as alive (the "N sorcerers left" line and the HUD were one too high). Real rounds with four simulated players: 48 checks passed, 0 failed (`test-results/`). Version 384.
- 01:10 to 05:45 The four new characters (`My Game/Characters/PROGRESS.md`). On the way: effects of all characters no longer pile up while a window is minimized (version 397).
- 05:20 The old classes once more with four players, after everything: 46 of 48. Both misses only because the PC's screen was off and Studio drew nothing (`test-results/2026-12-23-new-classes.md`).
- 05:55 Test scripts out of the place, saved as **version 401**. All scripts of that version: `checkpoints/scripts_v401.zip`. The test scripts and how to use them again: `harness/`.
- 06:05 Flame Arrow by numbers: stunned at five moments, role taken away, killed, 1.4x size, close and far. All good.
- 06:25 Own M1 combos for Ryu and Kashimo, straight punches for Choso too. Everything against the dummy once more, saved as **version 403**. All scripts: `checkpoints/scripts_v403.zip`.

## Exact next action
Nothing open here. Leftovers: `known-issues.md`. The user: look at it, publish.
