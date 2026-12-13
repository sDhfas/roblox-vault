# wcs_export.py - turns RigAnimator joint frames (from Blender, or wcs_core.build() directly) into the Luau module
# ReplicatedStorage.Shared.SukunaWorldCut. Used by SukunaWalk_R6.py (Blender) and for dry runs.
import datetime
import walk_core as W
import wcs_core


def _fmt_rows(rows):
    def num(x):
        if abs(x) < 5e-6:
            return "0"
        return ("%.5f" % x).rstrip("0").rstrip(".")
    return ",\n".join("\t{" + ",".join(num(x) for x in r) + "}" for r in rows)


def module(joint_frames, blend_name, source):
    rows = W.luau_rows(joint_frames)
    return """-- ReplicatedStorage/Shared/SukunaWorldCut (ModuleScript, GENERATED - do not hand-edit)
-- Blender: %(blend)s, action SukunaWorldCut_R6 (wcs_core.py), exported %(when)s from %(source)s.
-- Ryomen Sukuna's World Cutting Slash cast, R6, %(fps)d fps, ONE continuous action (vault rules 11-17).
-- t = 0 is the server's WorldWindup; the cut lands at frame %(cut)d = %(cutt).2f s (= SukunaData.World.Windup).
-- Chant beats (frames): %(beats)s -> "Scale of the Dragon", "Recoil", "Twin Meteors".
-- Columns: root r(3) p(3), neck r, rarm r, larm r, rleg r, lleg r, rleg p, lleg p (RigAnimator space, unscaled).
local FPS = %(fps)d
local CUT = %(cut)d
local BEATS = { %(beats)s }
local FRAMES = {
%(body)s,
}

local V3 = Vector3.new
local cache = {}
-- returns a baked RigAnimator clip for a character of the given scale
return function(scale)
	scale = scale or 1
	if cache[scale] then
		return cache[scale]
	end
	local keys = {}
	for i, f in FRAMES do
		keys[i] = { t = (i - 1) / FPS, ease = "linear", pose = {
			root = { f[1], f[2], f[3], p = V3(f[4], f[5], f[6]) * scale },
			neck = { f[7], f[8], f[9] }, rarm = { f[10], f[11], f[12] }, larm = { f[13], f[14], f[15] },
			rleg = { f[16], f[17], f[18], p = V3(f[22], f[23], f[24]) * scale },
			lleg = { f[19], f[20], f[21], p = V3(f[25], f[26], f[27]) * scale },
		} }
	end
	local events = { { t = CUT / FPS, name = "cut" } }
	for k, b in BEATS do
		table.insert(events, { t = b / FPS, name = "chant" .. k })
	end
	local clip = {
		baked = true, keys = keys, events = events, length = (#FRAMES - 1) / FPS, fadeIn = 0.08, fadeOut = 0.22,
		mask = { root = 1, neck = 1, rarm = 1, larm = 1, rleg = 1, lleg = 1 },
		cut = CUT / FPS, beats = { BEATS[1] / FPS, BEATS[2] / FPS, BEATS[3] / FPS },
	}
	cache[scale] = clip
	return clip
end
""" % {"blend": blend_name, "when": datetime.date.today().isoformat(), "source": source, "fps": wcs_core.FPS,
       "cut": wcs_core.CUT, "cutt": wcs_core.CUT / wcs_core.FPS, "beats": ", ".join(str(b) for b in wcs_core.BEATS),
       "body": _fmt_rows(rows)}


if __name__ == "__main__":   # dry run (no Blender): same maths, straight from wcs_core
    import sys
    text = module(wcs_core.build(), "SukunaWalk_R6.blend", "wcs_core.build() (dry run)")
    open(sys.argv[1] if len(sys.argv) > 1 else "out/SukunaWorldCut.lua", "w", encoding="utf-8").write(text)
    print(len(text), "chars")
