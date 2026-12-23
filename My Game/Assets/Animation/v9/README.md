# v9: the clips of Ryu Ishigori, Hajime Kashimo, Choso and Mechamaru (2026-12-23)

Complete in itself, same rig and rules as `../v8`. How it plays in the game: the note `Systems/Four New Classes`.

- `ryu9.py`, `kashimo9.py`, `choso9.py`, `mecha9.py`: one function per clip (key poses, breakdowns, timing of every hand, foot, hip, chest, head).
- `clips/*.blend`: the originals. They can be changed by hand, the export reads them back.
- `python3 run9.py <file> [clip]`: build, save, all checks, picture sheet.
- `slap9.py` (punch or slap, Rule 17), `chain9.py` (does every hit start where the last one stops), `stances9.py` (fighting stances, **not in the game yet**, waiting for the user's yes).
- `python3 export9.py <file> <ModuleName> "<Person>" <folder>`: writes the Lua module. The four that are in the game (place version 403): `game scripts/`, plus `BlenderStances.lua` that is not.
- Checks: `inspect7.py` (floor, feet, snaps), `legs8.py` (legs inside the body), `balance8.py` (weight between the feet), `dance8.py` (Rule 21), `stiff8.py` (everything starting at once).
- Needs `pip install bpy opencv-python-headless numpy`.
