# python3 export9.py ryu9 BlenderRyu "Ryu Ishigori" /home/claude/game/src/ReplicatedStorage/Shared: reads the saved .blend clips back and writes the clip module
import sys, importlib, math, re, r6lib as A, export_clips as X, inspect7 as I
from fight_core import R, FPS
m, mod, who, out = importlib.import_module(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
OPT = getattr(m, "OPT", {})          # {clip: "lockLegs = true, fadeIn = .05"}
L = ["-- ReplicatedStorage/Shared/%s (ModuleScript, GENERATED - do not hand-edit) - 2026-12-23" % mod,
     "-- %s's body clips. Blender R6 rig: vault Assets/Animation/v9/%s.py, clips/*.blend -> export9.py. Shared.RigAnimator plays them." % (who, sys.argv[1]),
     "-- row = frame (60 fps) | root r3 p3 | neck | rarm | larm | rleg | lleg (upright) | rarm p | larm p | rleg p | lleg p (torso axes, scale 1)", "local RAW = {"]
tot = 0
for fn in m.CLIPS:
    n = fn()[0].name; name, rows, info = A.load("clips/%s.blend" % n); hits = info["hits"]; ev = info["limbs"]
    k = X.reduce(rows, hits, deg=1.0, stud=.018, longest=9); worst = 0
    for a, b in zip(k, k[1:]):          # how far the reduced clip is from the real one
        for f in range(a, b): u = (f - a) / (b - a); worst = max(worst, max(abs(rows[a][i] + (rows[b][i] - rows[a][i]) * u - rows[f][i]) for i in range(21, 33)))
    e = ", ".join('{ t = %.4g, name = "%s" }' % (h / FPS, x) for h, x in zip(hits, ev)); o = OPT.get(n, "")
    L.append("\t%s = { %sevents = { %s }, frames = {" % (n, o + ", " if o else "", e))
    for a in range(0, len(k), 4): L.append("\t\t" + ",".join("{%d,%s}" % (f, ",".join(X.num(v, 2 if (3 <= i < 6 or i >= 21) else 1) for i, v in enumerate(rows[f]))) for f in k[a:a+4]) + ",")
    L.append("\t} },"); print("%-18s %3d frames -> %2d keys, worst offset %.3f" % (n, len(rows), len(k), worst)); tot += len(k)
L.append('''}
local V = Vector3.new
local MASK = { root = 1, neck = 1, rarm = 1, larm = 1, rleg = 1, lleg = 1 }
local Clips = {}
for name, c in RAW do
	local keys = {}
	for _, f in c.frames do
		table.insert(keys, { t = f[1] / 60, ease = "linear", pose = {
			root = { f[2], f[3], f[4], p = V(f[5], f[6], f[7]) }, neck = { f[8], f[9], f[10] },
			rarm = { f[11], f[12], f[13], p = V(f[23], f[24], f[25]) }, larm = { f[14], f[15], f[16], p = V(f[26], f[27], f[28]) },
			rleg = { f[17], f[18], f[19], p = V(f[29], f[30], f[31]) }, lleg = { f[20], f[21], f[22], p = V(f[32], f[33], f[34]) },
		} })
	end
	Clips[name] = { keys = keys, length = keys[#keys].t, fadeIn = c.fadeIn or 0.09, fadeOut = c.fadeOut or 0.25, exit = c.exit, lockLegs = c.lockLegs, events = c.events, mask = MASK, baked = true, bodyScale = true }
end
return Clips
''')
s = "\n".join(L); open("%s/%s.lua" % (out, mod), "w").write(s); print(mod, len(s), "bytes,", tot, "keys")
