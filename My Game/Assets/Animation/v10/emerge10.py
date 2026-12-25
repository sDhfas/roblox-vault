# THE CLASS SPIN (2026-12-23, fourth version: the speed of the first ones, nothing jumps): somebody powerful climbs out of a black mirror in the floor.
# Floor (0) = the ring he ends on. The mirror: middle 5.35 behind his final spot, radius 4.05, surface +.11, gold rim (4.05 .. 4.45) .30 high: its front edge is .9 behind his final feet.
# One forearm goes over the edge, the second one, hair, shoulders, then he presses himself up on straight arms like something on four legs, puts one foot over the
# rim, LOOKS, gets the weight onto that foot, pushes off his own thigh, drags the other leg out, and only then uncurls: hips, chest, head. The body only goes up, something always carries it.
import math, bpy, air8 as B, r6lib as A
from mathutils import Vector, Matrix
MIR, RIN, ROUT, RIM, SURF = Vector((0, -5.35)), 4.05, 4.45, .30, .11
STAND = dict(chest=(1, 0, 0), R=(.03, .12, -1, -.01), L=(.03, -.12, -1, -.01), fR=(.50, 0, 0, 0), fL=(-.50, 0, 0, 0), head=(0, 0, 0))          # RigAnimator idle
def ground(x, y): r = math.hypot(x - MIR.x, y - MIR.y); return -9 if r < RIN else RIM if r < ROUT else 0
class Climb(B.Take):
    """+ controls S_R / S_L: where the shoulder of an arm is, seen from the chest. While the real one is under the black surface nobody sees it, and the arm may lie over the rim like a forearm"""
    HIPS = False
    def __init__(self, name, end):
        super().__init__(name, end)
        for S in "RL": o = bpy.data.objects["S_" + S]; ad = o.animation_data_create(); ad.action = self.act; ad.action_slot = self.act.slots.new('OBJECT', "S_" + S)
    def fc(self, c, path, i): return self.act.fcurve_ensure_for_datablock(bpy.data.objects["S_" + c[2]], path, index=i) if c.startswith("sh") else super().fc(c, path, i)
    def shoulder(self, S, f):
        K = self.fc("sh" + S, "location", 0).keyframe_points; v = Vector(self.ev("sh" + S, "location", f)) if len(K) else Vector((1.5 if S == "R" else -1.5, 0, .5)); return self.Pos(f) + self.Rot(f) @ v
    def elbow(self, S, keys):
        """[(frame, (x, y, z) in the room or None = the real shoulder[, how])]"""
        own = Vector((1.5 if S == "R" else -1.5, 0, .5)); self.track("sh" + S, "location", [(k[0], tuple(own if k[1] is None else self.Rot(k[0]).transposed() @ (Vector(k[1]) - self.Pos(k[0]))), *k[2:]) for k in keys])
def take(name, end): o = A.ARM_OUT; A.ARM_OUT = 2.6; A.build(name); A.ARM_OUT = o; return Climb(name, end)          # (under the mirror nobody sees how far the arm is out)
def frame(t, S, f, P):
    """shoulder, direction of the arm and its block for a fist on P, before any twist"""
    s, Rm = t.shoulder(S, f), t.Rot(f); d = (P - s).normalized(); return s, d, Rm @ Vector((0, 0, -1)).rotation_difference(Rm.transposed() @ d).to_matrix()
def flat(t, S, f, P, near):
    """twist that lays one side of the arm level (the one closest to `near`, degrees)"""
    s, d, M = frame(t, S, f, P); a, b = M @ Vector((1, 0, 0)), M @ Vector((0, 1, 0)); w = math.degrees(math.atan2(-a.z, b.z)); w += 90 * round((near - w) / 90); k = B.sm((math.hypot(a.z, b.z) - .62) / .25); return w * k + near * .72 * (1 - k)          # (a steep arm has no flat side: it turns back)
def rest(t, S, f, x, y, near):
    """-> (height of the fist, twist) so that the hand lies flat on the floor without going into it"""
    lo, hi = -.3, 2.2; tw = near
    def low(z, tw):
        P = Vector((x, y, z)); s, d, M = frame(t, S, f, P); M = M @ Matrix.Rotation(math.radians(tw), 3, 'Z'); w = 9
        for i in range(21):
            for a in (-.5, 0, .5):
                for b in (-.5, .5):
                    q = P - d * (i * .1 - .08) + M @ Vector((a, b, 0))
                    if q.y > -.35 or i < 3: w = min(w, q.z)          # (the hand; what lies on the rim may press into it)
        return w
    for k in range(3):
        lo, hi = -.3, 2.2
        for _ in range(18):
            m = (lo + hi) / 2
            if low(m, tw) < 0: lo = m
            else: hi = m
        tw = flat(t, S, f, Vector((x, y, hi)), near)
    return hi, tw
TW = {}
UR, UL = 174, 170          # when the hands let go
def planted(t, S, f0, f1, x, y, first="hit", last="load", step=4):
    F = [f0] + list(range(f0 + step, f1 - 1, step)) + [f1]; out = []; near = 0; TW[S] = []
    for f in F: z, near = rest(t, S, f, x, y, near); TW[S].append((f, near)); out.append((f, ("at", x, y, z), first if f == f0 else last if f == f1 else "auto"))
    return out
def tall(t, S, f, x, y, L=2.0):
    """height of the chest when this planted leg is L long"""
    h = t.Rot(f) @ Vector((.5 if S == "R" else -.5, 0, -1)); p = t.ev("foot" + S, "location", f); w = t.fc("foot" + S, "rotation_euler", 2).evaluate(f); dx, dy = x + h.x - p[0], y + h.y - p[1]; d2 = dx * dx + dy * dy; v = math.sqrt(max(.3, L * L - d2))
    return p[2] + v + .5 * (abs(dx * math.cos(w) + dy * math.sin(w)) + abs(dy * math.cos(w) - dx * math.sin(w))) / max(1, math.sqrt(d2 + v * v)) - h.z          # (a tilted leg stands on the edge of its sole)
def fit(t, f0, fade=14, KEEP=.05, sink=.10):
    """from f0 on both legs carry him: the hips slide to where both are (almost) full length"""
    N = t.end; P = [t.Pos(f) for f in range(N + 1)]; out = []
    for f in range(f0, N + 1):
        x, y = P[f].x, P[f].y; x0, y0 = x, y; g = lambda a, b: tall(t, "R", f, a, b) - tall(t, "L", f, a, b); want = min(tall(t, S, f, x, y) for S in "RL") - P[f].z
        for _ in range(8):
            v = g(x, y); e = .01; gx, gy = (g(x + e, y) - v) / e, (g(x, y + e) - v) / e; a, b2, d = gx * gx + KEEP, gx * gy, gy * gy + KEEP; r, q = -(v * gx + KEEP * (x - x0)), -(v * gy + KEEP * (y - y0)); det = a * d - b2 * b2
            x += max(-.12, min(.12, (r * d - b2 * q) / det)); y += max(-.12, min(.12, (a * q - b2 * r) / det))
        out.append(Vector((x, y, min(tall(t, S, f, x, y) for S in "RL") - max(0, min(sink, want)))))
    W = [math.exp(-(i / 2.) ** 2 / 2) for i in range(-6, 7)]; n = len(out); so = []
    for i in range(n):
        a = Vector((0, 0, 0)); w = 0
        for j, q in zip(range(-6, 7), W): a += out[min(n - 1, max(0, i + j))] * q; w += q
        so.append(P[f0 + i].lerp(a / w, B.sm(i / fade)))
    for i in range(3):
        K = [(round(k.co[0]), k.co[1]) for k in t.fc("hips", "location", i).keyframe_points if k.co[0] < f0]; t.put("hips", "location", i, [(f, v, "auto") for f, v in K] + [(f0 + j, so[j][i], "auto") for j in range(n) if j in (0, n - 1) or j % 4 == 0])
def climb():
    """one movement at the pace of a man who is strong enough: the hand comes up, goes over and takes hold; the second one; he rises without a stop on his arms, one foot over the edge, the hands let go,
    the arms hang and swing after him (post -> calm.swing), the other leg comes out, and he uncurls from the hips to the head"""
    E = 336; H1, S1, S2, LOOK, F1, F2, UP = 9, 42, 60, 152, 160, 212, 278; t = take("SpinClimb", E); S = STAND; z = lambda v: ("abs", v)
    t.chest([(0, (10, -2, -2)), (24, (11, -5, -3)), (S1, (18, 5, 2)), (S2, (23, -4, -2)), (88, (28, 1, -1)), (124, (39, 2, 1)), (150, (59, 5, -3)), (F1, (62, 5, -3)), (178, (55, 3, -1)), (198, (45, -2, 0)), (F2, (39, -5, -1)), (226, (34, -5, -1)), (252, (15, -3, 0)), (UP, (-4, 0, 0)), (306, (-2, 0, 0)), (E, S["chest"])], lead=(0, -2, 2))
    gR = [(F1, (.66, -.30, 0, -10)), (F1 + 8, (.66, -.30, 0, -10), "hold"), (252, (.66, -.30, 0, -10), "hold"), (263, (.60, -.14, .08, -6)), (274, S["fR"], "hold"), (E, S["fR"])]; gL = [(F2, (-.66, -.08, 0, 9)), (F2 + 8, (-.66, -.08, 0, 9), "hold"), (280, (-.66, -.08, 0, 9), "hold"), (290, (-.60, -.03, .06, 4)), (300, S["fL"], "hold"), (E, S["fL"])]
    t.foot("R", gR); t.foot("L", gL)
    # the body: one climb from the deep to the edge, no stops
    C = [(0, (.12, -2.66, z(-3.55))), (H1, (.10, -2.64, z(-3.10))), (S1, (.04, -2.40, z(-2.72))), (S2, (.0, -2.22, z(-2.24))), (88, (.04, -2.12, z(-1.30))), (106, (.0, -2.0, z(-.54))), (126, (-.04, -1.76, z(.24))), (150, (-.10, -1.32, z(1.02))), (F1, (-.06, -1.18, z(1.14)))]
    for f, x, y, c in ((176, .12, -1.04, .62), (192, .30, -.86, .22), (202, .30, -.70, .10), (F2, .24, -.52, .08)): C.append((f, (x, y, z(tall(t, "R", f, x, y) - c))))
    t.hips(C + [(226, (.14, -.42, .10)), (252, (.06, -.20, .04)), (UP, (.0, -.05, .0)), (306, (.0, -.01, .02)), (E, (.0, .0, .02))], lead=(3, 0, 0)); fit(t, F2, 18)
    d = lambda f, a, b, c, n=2.0, yaw=0: (f, ("dir", a, b, c, n, yaw))
    # the first leg takes 40 frames from behind him, round and over the edge; the second one trails and is pulled through
    t.foot("R", [d(0, 0, 0, -1), d(60, -.1, .05, -1), d(96, -.2, .1, -1), d(112, -.26, .26, -.95), d(122, -.22, .62, -.74), d(132, .10, .92, -.30), d(141, .54, .82, .10), d(149, .84, .46, .18), d(155, .94, .26, .03, 2.0, -7)] + gR)
    t.foot("L", [d(0, 0, 0, -1), d(60, -.1, -.05, -1), d(118, -.25, -.1, -1), d(150, -.52, -.1, -.86), d(F1, -.60, -.10, -.80), d(174, -.76, -.10, -.64), d(184, -.88, -.14, -.50, 2.0, 4), d(193, -.72, -.22, -.56, 1.92, 7), d(200, -.20, -.26, -.88, 1.72, 9), d(206, .24, -.20, -.90, 1.74, 9)] + gL)
    xr, yr, xl, yl = 1.74, -.34, -1.66, -.46          # where the hands stand
    # ("elbows": up out of the black, over, down on the edge; from 102 on the arms hang in the real shoulders)
    t.elbow("R", [(0, (1.18, -2.52, -1.7)), (H1, (1.22, -2.44, .06)), (28, (1.30, -2.36, .20)), (36, (1.46, -2.24, .22)), (S1, (1.60, -2.12, .12)), (72, (1.60, -2.12, .04)), (90, (1.58, -2.0, .14)), (104, None), (E, None)])
    t.elbow("L", [(0, (-1.2, -2.6, -2.2)), (36, (-1.24, -2.56, -1.7)), (47, (-1.34, -2.44, -.20)), (54, (-1.44, -2.30, .14)), (S2, (-1.52, -2.18, .10)), (76, (-1.52, -2.16, .04)), (92, (-1.54, -2.02, .14)), (106, None), (E, None)])
    t.hand("R", [(0, ("at", 1.16, -2.50, -.3)), (H1, ("at", 1.30, -2.18, 1.46)), (20, ("at", 1.34, -2.02, 1.58)), (28, ("at", 1.42, -1.70, 1.50)), (35, ("at", 1.58, -1.02, 1.06))] + planted(t, "R", S1, UR + 4, xr, yr, "auto", "auto") + [(E, S["R"])])
    t.hand("L", [(0, ("at", -1.2, -2.6, -.8)), (36, ("at", -1.26, -2.52, -.2)), (46, ("at", -1.36, -2.26, 1.28)), (51, ("at", -1.46, -1.74, 1.40)), (55, ("at", -1.56, -1.12, 1.00)), (58, ("at", -1.63, -.66, .62))] + planted(t, "L", S2, UL + 4, xl, yl, "auto", "auto") + [(E, S["L"])])
    r0, l0 = TW["R"][0][1], TW["L"][0][1]; t.twist("R", [(0, r0)] + TW["R"] + [(E, 0)]); t.twist("L", [(0, l0)] + TW["L"] + [(E, 0)])
    t.head([(0, (30, 0, 0)), (S2, (40, 0, 0)), (90, (48, 2, -2)), (108, (49, -1, 1)), (124, (42, -1, 1)), (LOOK, (10, 3, -3)), (168, (7, 4, -1)), (188, (9, 1, 1)), (F2, (15, -3, 1)), (230, (19, -3, 0)), (258, (12, -1, 0)), (288, (-4, 0, 0)), (314, (1, 0, 0)), (E, S["head"])])
    t.mark(burst=H1, slap=S1, slap2=S2, look=LOOK, foot=F1, foot2=F2, stand=UP)
    return t, [0, E], [H1, S1, S2, LOOK, F1, F2, UP], (E,), ["burst", "slap", "slap2", "look", "foot", "foot2", "stand"], [("HAND", H1), ("feel", 28), ("LAID", S1), ("2nd", S2), ("pull", 88), ("hair", 106), ("press", 126), ("press2", 138), ("LOOK", LOOK), ("FOOT", F1), ("let go", 180), ("drag", 200), ("2nd", F2), ("uncurl", 230), ("rise", 252), ("STAND", UP), ("idle", E)]
def fall():
    """into it: he lets himself tip over backwards, stiff as a board, heels on the spot; the arms come after him. It takes his back first, then the legs, the right hand last"""
    E = 66; G = 9; HIT = 40; t = take("SpinFall", E); S = STAND; z = lambda v: ("abs", v); A1 = [(0, 1), (G, -2), (16, -8), (23, -21), (29, -40), (35, -65), (HIT, -88)]
    t.chest([(f, (a, 1.5 * i * (f > G), -.8 * i), "load" if f == G else "hit" if f == HIT else "auto") for i, (f, a) in enumerate(A1)] + [(50, (-104, 14, -8)), (E, (-112, 20, -12))])
    C = []
    for f, a in A1: r = math.radians(-a); C.append((f, (.0, -.5 + .5 * math.cos(r) - 3 * math.sin(r), z(3 * math.cos(r) + .5 * math.sin(r) + (.0 if f < 35 else -.02))), "load" if f == G else "hit" if f == HIT else "auto"))
    t.hips(C + [(48, (.05, -4.0, z(-.55))), (56, (.10, -4.35, z(-1.9))), (E, (.12, -4.5, z(-4.2)))])
    def leg(S): s = 1 if S == "R" else -1; board = lambda f: (lambda d: (f, ("dir", d.y, d.x + .03 * s, d.z, 2.0, 0)))(t.Rot(f) @ Vector((0, 0, -1))); return [(0, (.5 * s, 0, 0, 0), "hold"), (G, (.5 * s, 0, 0, 0), "load")] + [board(f) for f in (13, 16, 20, 23, 26, 29, 32, 35)]
    t.foot("R", [(0, (.5, 0, 0, 0))]); t.foot("L", [(0, (-.5, 0, 0, 0))])
    t.foot("R", leg("R") + [(HIT, ("dir", .97, .05, .16, 2.0, 0)), (48, ("dir", .82, .10, .56, 2.0, 0)), (56, ("dir", .52, .16, .84, 2.0, 0)), (E, ("dir", .30, .16, .94, 2.0, 0))]); t.foot("L", leg("L") + [(HIT, ("dir", .97, -.05, .05, 2.0, 0)), (48, ("dir", .90, -.12, .38, 2.0, 0)), (56, ("dir", .66, -.16, .72, 2.0, 0)), (E, ("dir", .40, -.16, .90, 2.0, 0))])
    t.hand("R", [(0, S["R"]), (G, (.04, .16, -1, .02), "load"), (20, (.30, .30, -.90, .0)), (30, (.78, .40, -.42, .0)), (HIT, (.72, .40, .52, .06)), (50, (.22, .24, .94, .30)), (58, (.02, .10, 1., .52)), (E, (.0, .06, 1., .52))])
    t.hand("L", [(0, S["L"]), (G, (.04, -.18, -1, .02), "load"), (21, (.24, -.40, -.88, .0)), (31, (.62, -.66, -.40, .0)), (HIT, (.46, -.80, .34, .04)), (50, (.10, -.66, .70, .06)), (E, (.0, -.4, .9, .06))])
    t.head([(0, S["head"]), (G, (7, 0, 0), "load"), (20, (4, 0, 0)), (30, (-24, 0, 0)), (HIT, (-70, 0, 0)), (52, (-94, 6, 0)), (E, (-104, 8, 0))])
    t.mark(go=G, hit=HIT); return t, [0, E], [G, HIT], (E,), ["go", "in"], [("stand", 0), ("GO", 9), ("tip", 20), ("fall", 29), ("35", 35), ("IN", 40), ("legs", 48), ("hand", 56), ("gone", 66)]
CLIPS = [climb, fall]; OPT = {"SpinClimb": "free = true, lockLegs = true, fadeIn = 0.001, fadeOut = 0.4", "SpinFall": "free = true, lockLegs = true, fadeIn = 0.12, fadeOut = 0.1"}
def post(name, rows):
    """after baking (calm.py): arms never spin round themselves, hands that have let go hang and swing like something heavy, a small blur over time that stops where something stands on the floor. Used by export9.py, emview.py, jolt.py"""
    if name != "SpinClimb": return rows
    import calm; w = calm.split(rows); calm.unroll(w, "rarm", 42, UR, None); calm.unroll(w, "larm", 60, UL, None)
    w = calm.soften(w, 3.0, stand=dict(rarm=((42, UR),), larm=((60, UL),), rleg=((160, 252), (274, 336)), lleg=((212, 280), (300, 336))))
    calm.swing(w, "rarm", UR, (.16, -.10)); calm.swing(w, "larm", UL, (-.16, -.10)); return calm.join(w)
