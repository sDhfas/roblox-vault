# Legs that stay out of the body (ready, NOT in the game)

Bug 88. The user said about the Flame Arrow: "the legs are looking goofy they are like clipping within the body". The same thing happened in six clips he had approved before that. Here they are again without it. Film, half speed, left as it is now, right fixed: `References/Media/Legs before and after.mp4`.

**Waits for his yes**, because the clips change a little: in deep crouches he stands up to 0.76 studs higher (a Roblox leg cannot bend, so a low body always means a leg inside the body).

| Clip | Leg inside the body, worst | Frames where it shows (over 0.25 studs) |
|---|---|---|
| Sukuna M1 | 0.72, now 0.31 | 93 of 159, now 7 |
| Dismantle | 0.94, now 0.42 | 128 of 257, now 18 |
| Lunge before Cleave | 0.57, now 0.50 | 23 of 26, now 3 |
| Cleave | 0.72, now 0.21 | 148 of 161, now 0 |
| Yuki M1 | 0.71, now 0.50 | 116 of 138, now 19 |
| Getting up | 0.74, now 0.20 | 26 of 45, now 0 |

What is left are landings (they are allowed to give for a moment), Yuki's tucked kicking leg, and the first and last pose of Yuki's M1 (they belong to her fighting stance).

**The same as before:** every turn of body and head (0.00 degrees different), the arms (up to 7 degrees in the attacks, 16 while getting up because the hands stay on the floor), all hit frames, all lengths and events, both flips in the air. The fist lands up to 0.6 studs higher at the grab of Cleave, the body in his hand goes along (its path is in the same file).

## Putting it into the game (5 minutes)
1. Save the place, note the version (that is the way back).
2. Replace the source of three scripts in `ReplicatedStorage.Shared` with the files in `game scripts/`: `SukunaClips`, `CombatClips`, `GetUpClip`. Before that check that the ones in the game are still the old ones (`Assets/Animation/v8/export8.py` run on `v8/clips/` gives exactly the text that is in version 403). If somebody changed them since, export again instead of pasting over it.
3. Play: Sukuna's four M1s, Dismantle, Cleave with the toss and getting up, Yuki's four M1s. Look from the side.

## Making it again
`python3 legs8fix.py` in `Assets/Animation/v8/` (needs `pip install bpy numpy`), then copy `legs fixed/clips/*.blend` over the ones in `clips/` and run `python3 export8.py`.
