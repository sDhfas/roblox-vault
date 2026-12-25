# v10: the class spin
Bodies of the class spin (Blender R6 rig, tools from v7 to v9: `r6lib.py`, `air8.py`, `fight_core.py`, `inspect7.py`, `export_clips.py`).

- `emerge10.py`: SpinClimb (he climbs out of the black mirror) and SpinFall (he lets himself fall into it). In the game: `Shared.BlenderSpin`.
- `flight11.py`: **SpinFlight, the way in** (out of the pool, hangs in the air, floats down, stands). In the game: `Shared.BlenderFlight`.
- `flight10.py`: the first version with the backflip and the landing on one fist. The user does not want either (2026-12-25).
- `fltest11.py`: builds and checks the flight, contact sheets and film from the cameras of the game (`Controllers.SpinFilm`, function `fly`).
- `calm.py`, `jolt.py`, `emtest.py`, `emview.py`: smoothing, jolts, gaps and sliding feet, pictures.
- Export: `python3 export9.py flight11 BlenderFlight "The way in" <folder>`.
