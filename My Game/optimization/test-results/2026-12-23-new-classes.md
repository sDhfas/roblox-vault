# Tests of the four new classes (2026-12-23, 01:30 to 05:30)

Written down from the reports of the test scripts in `../harness`. All in Studio, simulated players on one PC, no real internet.

## One player, each of the 16 moves
Normal, six casts at once, stunned, knocked, class changed, nonsense as aim, death in the wind-up. Good = damage exactly once and as planned, nothing left in the effects folder, walk speed 16, not anchored, not busy.

| Class | Result |
|---|---|
| Ryu Ishigori | 28 of 28 |
| Hajime Kashimo | 28 of 28 (first run: Lightning Burst did 11 damage although he was stunned, fixed) |
| Choso | 28 of 28, again after the last changes |
| Mechamaru | 28 of 28, again after the last changes |

Also: holding and letting go of Charged Beam (19.4 damage for a short hold), second press during the cooldown is ignored, cooldown numbers on the hotbar, exactly one staff after dying while Kashimo's staff was in the air.

## Five players, the new classes against a real Sukuna: 42 of 43
- All 16 moves and all four M1 combos do exactly the damage of the data files, everybody sees them, no damage to friends, the round ends clean, no errors on any screen, the anti-cheat never struck.
- 4,000 class rolls: Common 51 %, Uncommon 29 %, Rare 15 %, Legendary 5 %. All four new ones come out.
- The miss: "Sukuna's wheel turns". The screen of the PC was off, the windows drew nothing.

## Four players, the old classes once more after all changes: 46 of 48
- Number of objects before and after the round is the same (17,504). No errors.
- Both misses have the same reason (nothing was drawn): the wheel, and Yuki's Garuda was counted as left over.

## Most blocks on the screen at once, low graphics
Choso 173, Mechamaru 257, Ryu 258, Kashimo 374. Afterwards 0.
