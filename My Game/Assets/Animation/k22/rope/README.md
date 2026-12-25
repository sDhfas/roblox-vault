# The staff outside the game
The real code of `Shared.KuroRope`, tried many times with 30 to 144 pictures a second, without Studio. Needs the program `luau` (github.com/luau-lang/luau, releases) at `/tmp/luau/luau`, paths at the top of `build.sh`.

1. `export.py` writes the clips `KxPullStaff` and `KxStowStaff` as numbers (`clips.luau`, 200 KB, not kept here).
2. `build.sh test.luau` = taking it out, `build.sh stow.luau` = putting it away, `build.sh rear.luau` = the end of the first rod behind his fist. Printed: what goes through what, how deep, how fast a rod moves (more than about 90 studs/s = one sees a jump).
   (`test.luau` wants a first line: `local WHICH, SEED, N, ARM = nil, nil, 60, true;`)
3. `mock.luau` = the little bit of Vector3 and CFrame the module needs.
