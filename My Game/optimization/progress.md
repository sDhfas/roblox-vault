# Overnight optimization: progress (2026-12-23)

> Started 00:02 by the user before going to bed. Rules for the night: no questions, no permission prompts, backup before big changes, never publish,
> playtests on lowest graphics and 60 FPS, save often, close the apps at the end. Whoever picks this up: read this file first, then "Exact next action".

## Where things are
- Place: Cursed Throne: Jujutsu Showdown (92799164919819), Team Create. **Full backup = place version 377** (Creator Hub > Places > Version History). Before the new Flame Arrow: version 364.
- All 119 scripts of version 377 are exported into a git repository in the cloud workspace (`/home/claude/game`, commit "Baseline"); a copy goes into `optimization/baseline/`.
- Rojo: not set up. Git on the PC: not reachable from here. Studio tests: yes, one player at a time, through the Studio connection.
- Somebody else is in the Team Create session tonight (Godzill0102). Every edit is therefore a small find-and-replace on the CURRENT source, never a whole file.

## Current phase
0 (set-up), then 1 (audit)

## Done
- 00:05 Playtest graphics on the lowest level, capped at 60 FPS (it ran at 240). PC does not sleep any more (was: sleep 45 min, hibernate 1 hour).
- 00:20 Flame Arrow v10: the whole body moves now (bows, arches, folds, is pushed open by the ball, lifts the rope over his head, draws, is thrown forward). 7.2 s instead of 6.1. Arrow = golden light inside a body of fire. Tested: stun in the middle, 1.4x boss size (previous version), release, explosion. Saved in version 377.
- 00:27 Backup saved (377), script export, baseline commit.

## Exact next action
Finish the audit (`audits/audit.md`), then baselines, then fix in order of severity.
