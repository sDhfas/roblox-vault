#!/bin/bash
# build.sh TEST ROPE: one file for the luau program (mocks + clips + the real Shared.KuroRope + the test)
cd /home/claude/k22/rope
{ cat mock.luau; echo "local CLIPS = (function()"; cat clips.luau; echo; echo "end)()"; echo "local Rope = (function()"; cat "${2:-/home/claude/game/src/ReplicatedStorage/Shared/KuroRope.lua}"; echo; echo "end)()"; cat "$1"; } > /tmp/w/_rope_test.luau
/tmp/luau/luau /tmp/w/_rope_test.luau
