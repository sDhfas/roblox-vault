---
tags: [system, audio]
status: waiting for a listen
updated: 2026-12-21
---
# SFX Library
Back to [[Systems Index]] · since v308.

**User's rule (2026-12-21): use Creator Store audio for sound effects, never generated ones. Match every sound to the animation.**

- `ReplicatedStorage.Shared.SFX` holds every combat sound. Each name has one or more takes: `{assetId, start, stop, loudness}`. A random take plays, never the same one twice in a row.
- `start` / `stop` cut the silence, so the hit lands on the frame it is played. `loudness` is the measured level; everything is evened out to 430.
- **Swap a sound:** put the new id in its row, measure its loudness, set start / stop to where the sound begins and ends.
- Cutscene sounds: attributes on `ReplicatedStorage.CutsceneFX.Sounds` (`name`, `name_start`, `name_gain`).
- Flame Arrow cues store their own ids. So do Dismantle and Cleave: `Shared.KaiData` (four takes of one slash, the long Dismantle recording under everything, great slash, flips, throw, fall).
- Sounds were chosen by name and measurement, **not by ear**. The user has to listen.
- Ryu, Kashimo, Choso, Mechamaru (2026-12-23): their rows stand under "Ryu, Kashimo, Choso, Mechamaru" in `Shared.SFX`, all from the Creator Store, measured, not heard.
- Aura and crate sounds (since v390): 21 rows at the top of `Shared.SFX` (`dog_growl` to `crate_open`), all from the Creator Store, start / stop / loudness measured in a playtest.
- The theme music is still the generated one.

## The user's own picks (don't replace)
| Sound | Id |
|---|---|
| Sukuna grab | 81149584080706 |
| Cleave (after the grab sound ends) | 138872970959779 |
| Mai sniper | 123444285617739 |
| Gun drop | 9114700557 |
| Revolver, 5 takes | 9114729252, 9114727430, 9114727268, 9114728959, 9114727718 |
