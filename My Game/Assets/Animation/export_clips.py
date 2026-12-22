# export_clips.py -- keys every clip on the Blender R6 rig (one long take, a marker per clip) and writes Shared.CombatClips.
import sys, os; from combat_clips import *
EXITS = {"YukiM1": (.33, .35, .36), "KamoM1": (.32, .32, .34), "SukunaM1": (.40, .40, .42), "ReggieM1": (.34, .34, .35)}   # hit not followed up: back to the stance from here
FULL = {"root": 1, "neck": 1, "rarm": 1, "larm": 1, "rleg": 1, "lleg": 1}
COMBO = {"YukiM1": (yuki_m1.CUTS, yuki_m1.HITS), "KamoM1": (KCUTS, KHITS), "SukunaM1": (SCUTS, SHITS), "ReggieM1": (GCUTS, GHITS)}
ANG = (0, 6, 9, 12, 15, 18); POS = (3, 21, 24, 27, 30)
def reduce(rows, must, deg=.7, stud=.012, longest=10):
    Q = [[R(*r[a:a+3]).to_quaternion() for a in ANG] for r in rows]
    def ok(a, b):
        for f in range(a + 1, b):
            u = (f - a) / (b - a)
            for i in range(6):
                d = math.degrees(Q[a][i].slerp(Q[b][i], u).rotation_difference(Q[f][i]).angle) % 360
                if min(d, 360 - d) > deg: return False
            for p in POS:
                for j in range(3):
                    if abs(rows[a][p+j] + (rows[b][p+j] - rows[a][p+j]) * u - rows[f][p+j]) > stud: return False
        return True
    keep = [0]; n = len(rows) - 1; must = sorted(set(must) | {n})
    while keep[-1] < n:
        a = keep[-1]; lim = min(min(m for m in must if m > a), a + longest); b = a + 1
        while b < lim and ok(a, b + 1): b += 1
        keep.append(b)
    return keep
def num(v, d):
    s = "%.*f" % (d, v); s = s.rstrip("0").rstrip(".") if "." in s else s; s = "0" if s in ("-0", "") else s; return s.replace("0.", ".", 1) if s.startswith(("0.", "-0.")) else s
def lua(clips):
    out = ["-- ReplicatedStorage/Shared/CombatClips (ModuleScript, GENERATED - do not hand-edit). Blender R6 rig, Rule 14:",
      "-- Assets/Animation/fight_core.py + combat_clips.py + yuki_m1.py -> export_clips.py (2026-12-21).",
      "-- M1 combos are one continuous action each, cut at the hits (Rule 13). Feet are planted (legs slide in the hip), arms slide.",
      "-- row = frame (60 fps) | root r3 p3 | neck | rarm | larm | rleg | lleg (upright) | rarm p | larm p | rleg p | lleg p (torso axes, scale 1)", "local RAW = {"]
    info = {}
    for c, rows in clips:
        must = [round(t * FPS) for t, _ in c.events] + ([round(t * FPS) for t in COMBO[c.name][0][1:]] if c.name in COMBO else [])
        k = reduce(rows, must, longest=24 if c.loop else 10); info[c.name] = (len(rows), len(k))
        ev = "" if c.name in COMBO else ", ".join('{ t = %g, name = "%s" }' % e for e in c.events)
        out.append("\t%s = { loop = %s, events = { %s }, frames = {" % (c.name, "true" if c.loop else "false", ev))
        for a in range(0, len(k), 4): out.append("\t\t" + ",".join("{%d,%s}" % (f, ",".join(num(v, 2 if (3 <= i < 6 or i >= 21) else 1) for i, v in enumerate(rows[f]))) for f in k[a:a+4]) + ",")
        out.append("\t} },")
    out.append("}\nlocal COMBOS = {")
    for n, cls in (("YukiM1", "YukiTsukumo"), ("KamoM1", "NoritoshiKamo"), ("SukunaM1", "Sukuna"), ("ReggieM1", "ReggieStar")):
        cu, hi = COMBO[n]; out.append("\t%s = { exits = { %s }, class = \"%s\", cuts = { %s }, hits = { %s } }," % (n, ", ".join("%g" % x for x in EXITS[n]), cls, ", ".join("%g" % x for x in cu), ", ".join("%g" % x for x in hi)))
    out.append('''}
local FPS, V = 60, Vector3.new
local MASK = { root = 1, neck = 1, rarm = 1, larm = 1, rleg = 1, lleg = 1 }
local function pose(f)
	return {
		root = { f[2], f[3], f[4], p = V(f[5], f[6], f[7]) }, neck = { f[8], f[9], f[10] },
		rarm = { f[11], f[12], f[13], p = V(f[23], f[24], f[25]) }, larm = { f[14], f[15], f[16], p = V(f[26], f[27], f[28]) },
		rleg = { f[17], f[18], f[19], p = V(f[29], f[30], f[31]) }, lleg = { f[20], f[21], f[22], p = V(f[32], f[33], f[34]) },
	}
end
-- bodyScale: the offsets grow with the character (Sukuna is 1.4x), so his feet stay planted too
local function clip(keys, o)
	o.keys, o.mask, o.baked, o.bodyScale, o.fadeOut = keys, MASK, true, true, o.fadeOut or 0.22
	return o
end
local Clips = { M1 = {}, Stance = {} }
for name, raw in RAW do
	local keys = {}
	for _, f in raw.frames do
		table.insert(keys, { t = f[1] / FPS, ease = "linear", pose = pose(f) })
	end
	local combo = COMBOS[name]
	if combo then
		local list = {}
		for i = 1, #combo.cuts - 1 do
			local a, b, part = combo.cuts[i], combo.cuts[i + 1], {}
			for _, k in keys do
				if k.t >= a - 0.009 and k.t <= b + 0.009 then -- (a cut can sit between two frames)
					table.insert(part, { t = math.max(k.t - a, 0), ease = "linear", pose = k.pose })
				end
			end
			list[i] = clip(part, { length = b - a, fadeIn = i == 1 and 0.1 or 0.08, hitstop = true,
				exit = combo.exits[i], fadeOut = combo.exits[i] and 0.28 or 0.22, -- (exit: no next hit pressed = back to the stance from here)
				events = { { t = combo.hits[i] - a, name = "hit" } } })
		end
		Clips.M1[combo.class] = list
	elseif raw.loop then
		Clips.Stance[name:gsub("Stance", "")] = clip(keys, { length = keys[#keys].t, loop = true })
	else
		Clips[name] = clip(keys, { length = keys[#keys].t, fadeIn = 0.08, events = raw.events })
	end
end
return Clips
'''); return "\n".join(out), info
def blend(clips, path):
    import bpy, r6_anim as A
    objs = A.build("Combat v5"); sc = bpy.context.scene; sc.render.fps = 60; base = 0; q0 = {}
    for n in A.ORDER: objs[n].rotation_mode = 'QUATERNION'
    data = {n: {"l": [[], [], []], "q": [[], [], [], []]} for n in A.ORDER}; fr = []
    for c, rows in clips:
        sc.timeline_markers.new(c.name, frame=base)
        for f, r in enumerate(rows):
            fr.append(base + f); Rr = R(*r[0:3])
            for n, a, p in (("root", 0, 3), ("neck", 6, None), ("rarm", 9, 21), ("larm", 12, 24), ("rleg", 15, 27), ("lleg", 18, 30)):
                M = R(*r[a:a+3]); M = Rr.transposed() @ M if "leg" in n else M; q = A.toB(M).to_quaternion()
                if n in q0 and q0[n].dot(q) < 0: q.negate()
                q0[n] = q; o = Vector(A.JOINTS[n][1]) + (Vector(r[p:p+3]) if p is not None else Vector()); l = A.B(*o)
                for i in range(3): data[n]["l"][i].append(l[i])
                for i in range(4): data[n]["q"][i].append(q[i])
        base += len(rows) + 10
    for n in A.ORDER:
        ob = objs[n]; ob.keyframe_insert("location", frame=0); ob.keyframe_insert("rotation_quaternion", frame=0)
        for fc in A.iter_fcurves(ob.animation_data.action):
            v = data[n]["l" if fc.data_path == "location" else "q"][fc.array_index]; fc.keyframe_points.clear(); fc.keyframe_points.add(len(fr))
            fc.keyframe_points.foreach_set("co", [x for ab in zip(fr, v) for x in ab]); [setattr(k, "interpolation", "LINEAR") for k in fc.keyframe_points]; fc.update()
    sc.frame_start, sc.frame_end = 0, base; bpy.ops.wm.save_as_mainfile(filepath=path)
    # read the rig back at a few frames: Blender must agree with the rows the game gets
    worst = 0; b = 0
    for c, rows in clips:
        for f in (0, len(rows) // 3, len(rows) - 1):
            sc.frame_set(b + f); pt = parts(rows[f])
            for n, k in (("neck", "head"), ("rarm", "rarm"), ("lleg", "lleg")):
                w = objs[n].matrix_world.translation; v = pt[k][1]; e = A.B(v.x, v.y + 3, v.z); worst = max(worst, (w - e).length)
        b += len(rows) + 10
    return worst
if __name__ == "__main__":
    clips = []
    for fn in ALL: c = fn(); clips.append((c, c.bake()))
    s, info = lua(clips); open("CombatClips.lua", "w").write(s); print(len(s), info)
    if "--blend" in sys.argv: print("Blender rig vs export, worst distance:", blend(clips, os.path.abspath("Combat_v5.blend")))
