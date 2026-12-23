# stances9.py -- how the four new classes stand in a fight (2026-12-23). Loops: first pose = last pose. NOT IN THE GAME YET: Shared.RigAnimator (STANCE_OF) has to know them.
#   python3 stances9.py [folder] : builds the .blend clips, checks, picture sheet /tmp/w/stances.jpg, and writes BlenderStances.lua into the folder
# Quiet on purpose (Rule 21): one slow breath and one shift of the weight per loop, chest first, hands late, head last.
import sys, math, air8 as B, r6lib as A, look8, legs8, balance8, dance8, export_clips as X
from fight_core import FPS
def take(name, end, turn=24): A.build(name); t = B.Take(name, end, True); t.TURN = turn; return t
def ring(end, base, *keys): return [(0, base)] + list(keys) + [(end, base)]
def ryu():
    """wide, chest out, fists hanging low beside his hips: he waits for you to come"""
    E = 228; t = take("StanceRyu", E)
    t.chest(ring(E, (-5, -11, 0), (60, (-2, -10, 1)), (118, (-6, -15, 0)), (174, (-3, -13, -1))))
    t.feet("L", [(0, (-.62, .38, 0, 12), "hold"), (E, (-.62, .38, 0, 12), "hold")]); t.feet("R", [(0, (.64, -.36, 0, -28), "hold"), (E, (.64, -.36, 0, -28), "hold")])
    t.hips(ring(E, (.0, .03, .06), (62, (.02, .04, .02)), (120, (.05, -.02, .07)), (176, (.02, .0, .03))), ends=(0, 0))
    t.hand("R", ring(E, (.10, .46, -.88, -.02), (74, (.13, .48, -.86, .0)), (132, (.05, .48, -.88, -.02)), (188, (.08, .45, -.89, -.01))))
    t.hand("L", ring(E, (.18, -.48, -.86, -.02), (78, (.21, -.50, -.84, .0)), (138, (.15, -.47, -.87, -.02)), (192, (.17, -.46, -.87, -.01))))
    t.head(ring(E, (-5, 3, 1), (70, (-6, 4, 2)), (134, (-4, -5, 1)), (184, (-5, -3, 0)))); return t, E
def kashimo():
    """side on, low, leaning in, the front hand already on its way: he can hardly wait"""
    E = 138; t = take("StanceKashimo", E)
    t.chest(ring(E, (11, -28, -3), (36, (8, -26, -2)), (74, (12, -31, -3)), (108, (9, -29, -2))))
    t.feet("L", [(0, (-.52, .78, 0, 4), "hold"), (E, (-.52, .78, 0, 4), "hold")]); t.feet("R", [(0, (.58, -.64, 0, -38), "hold"), (E, (.58, -.64, 0, -38), "hold")])
    t.hips(ring(E, (.02, .06, .10), (38, (.01, .07, .05)), (76, (.03, .12, .11)), (110, (.02, .09, .06))), ends=(0, 0))
    t.hand("L", ring(E, (.82, -.10, -.56, -.12), (44, (.84, -.12, -.52, -.10)), (84, (.80, -.06, -.60, -.13)), (116, (.82, -.09, -.56, -.11))))
    t.hand("R", ring(E, (.36, .42, -.83, -.14), (48, (.40, .43, -.80, -.12)), (88, (.33, .44, -.84, -.15)), (120, (.36, .42, -.83, -.13))))
    t.head(ring(E, (-1, 3, 0), (46, (0, 4, 1)), (92, (-2, 2, 0)))); return t, E
def choso():
    """upright and calm, palms facing each other in front of his belly, something always between them"""
    E = 252; t = take("StanceChoso", E)
    t.chest(ring(E, (5, -6, 0), (66, (2, -5, 0)), (128, (6, -8, 0)), (192, (3, -7, 0))))
    t.feet("L", [(0, (-.52, .26, 0, 8), "hold"), (E, (-.52, .26, 0, 8), "hold")]); t.feet("R", [(0, (.55, -.26, 0, -20), "hold"), (E, (.55, -.26, 0, -20), "hold")])
    t.hips(ring(E, (.0, .0, .05), (68, (.0, .01, .02)), (130, (.02, -.02, .06)), (194, (.01, .0, .03))), ends=(0, 0))
    t.hand("R", ring(E, ("at", .30, 1.18, 2.86), (80, ("at", .34, 1.20, 2.94)), (144, ("at", .26, 1.16, 2.84)), (206, ("at", .30, 1.18, 2.91))))
    t.hand("L", ring(E, ("at", -.30, 1.16, 2.92), (84, ("at", -.35, 1.18, 3.0)), (148, ("at", -.26, 1.14, 2.90)), (210, ("at", -.31, 1.16, 2.97))))
    t.head(ring(E, (4, 1, 0), (76, (2, 2, 0)), (140, (5, -2, 0)), (200, (3, 0, 0)))); return t, E
def mecha():
    """square and heavy, the gun arm half up. The head scans in steps, the arm follows it: a machine that looks at you"""
    E = 264; t = take("StanceMecha", E)
    t.chest(ring(E, (6, -13, 0), (72, (4, -12, 0)), (132, (6, -13, 0), "hold"), (144, (6, -18, 0), "hold"), (204, (4, -18, 0)), (246, (6, -18, 0), "hold")))
    t.feet("L", [(0, (-.66, .46, 0, 10), "hold"), (E, (-.66, .46, 0, 10), "hold")]); t.feet("R", [(0, (.68, -.44, 0, -26), "hold"), (E, (.68, -.44, 0, -26), "hold")])
    t.hips(ring(E, (.0, .02, .08), (72, (.0, .02, .05)), (132, (.0, .02, .08)), (204, (.03, .0, .05)), (246, (.03, .0, .08))), ends=(0, 0))
    t.hand("R", ring(E, (.66, .20, -.72, .0), (128, (.66, .20, -.72, .0), "hold"), (140, (.72, .30, -.62, .0), "hold"), (242, (.72, .30, -.62, .0), "hold")))
    t.hand("L", ring(E, (.14, -.42, -.90, .02), (76, (.16, -.43, -.89, .02)), (136, (.14, -.42, -.90, .02)), (208, (.10, -.43, -.90, .02))))
    t.head(ring(E, (1, 9, 0), (120, (1, 9, 0), "hold"), (130, (1, -9, 0), "hold"), (232, (1, -9, 0), "hold"))); return t, E
CLIPS = [ryu, kashimo, choso, mecha]
if __name__ == "__main__":
    import cv2, numpy as np
    S, L = [], ["-- ReplicatedStorage/Shared/BlenderStances (ModuleScript, GENERATED - do not hand-edit) - 2026-12-23", "-- How Ryu, Kashimo, Choso and Mechamaru stand in a fight. Vault: Assets/Animation/v9/stances9.py", "-- row = frame (60 fps) | root r3 p3 | neck | rarm | larm | rleg | lleg (upright) | rarm p | larm p | rleg p | lleg p (torso axes, scale 1)", "local RAW = {"]
    for fn in CLIPS:
        t, E = fn(); rows = A.rows(E); n = t.name; A.save("clips/%s.blend" % n, t, [0, E], [], (E,), []); legs8.report(n, rows); balance8.report(n, rows); dance8.report(n, rows)
        gap = max(abs(a - b) for a, b in zip(rows[0], rows[-1])); print(n, "first pose against last pose: %.2f" % gap)
        look8.sheet(rows, [("0", 0), ("1/4", E // 4), ("1/2", E // 2), ("3/4", 3 * E // 4)], "/tmp/w/%s.jpg" % n, cams=("side", "3/4L", "front"), size=230, per=4, foe=False, look=(0, .3, -.4)); S.append(cv2.imread("/tmp/w/%s.jpg" % n))
        k = X.reduce(rows, [], deg=.8, stud=.014, longest=24); L.append("\t%s = {" % n[6:])
        for a in range(0, len(k), 4): L.append("\t\t" + ",".join("{%d,%s}" % (f, ",".join(X.num(v, 2 if (3 <= i < 6 or i >= 21) else 1) for i, v in enumerate(rows[f]))) for f in k[a:a+4]) + ",")
        L.append("\t},"); print(n, len(rows), "frames ->", len(k), "keys")
    cv2.imwrite("/tmp/w/stances.jpg", np.hstack(S))
    L.append('''}
local V = Vector3.new
local MASK = { root = 1, neck = 1, rarm = 1, larm = 1, rleg = 1, lleg = 1 }
local Stance = {}
for name, frames in RAW do
	local keys = {}
	for _, f in frames do
		table.insert(keys, { t = f[1] / 60, ease = "linear", pose = {
			root = { f[2], f[3], f[4], p = V(f[5], f[6], f[7]) }, neck = { f[8], f[9], f[10] },
			rarm = { f[11], f[12], f[13], p = V(f[23], f[24], f[25]) }, larm = { f[14], f[15], f[16], p = V(f[26], f[27], f[28]) },
			rleg = { f[17], f[18], f[19], p = V(f[29], f[30], f[31]) }, lleg = { f[20], f[21], f[22], p = V(f[32], f[33], f[34]) },
		} })
	end
	Stance[name] = { keys = keys, length = keys[#keys].t, loop = true, fadeOut = 0.22, mask = MASK, baked = true, bodyScale = true }
end
return Stance
''')
    out = (sys.argv[1] if len(sys.argv) > 1 else "game scripts") + "/BlenderStances.lua"; open(out, "w").write("\n".join(L)); print(out)
