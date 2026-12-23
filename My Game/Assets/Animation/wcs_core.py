# wcs_core.py - Ryomen Sukuna's World Cutting Slash cast (v3, 2026-12-21), R6, RigAnimator space, 60 fps, real time.
# Re-authored from the Roblox reference (video 13, 27.7 s on): a deep side lunge, one hand low and one arm raised, a hard
# change of pose on every chant line, then a whole-body draw cut. Both feet are solved every frame, so they never slide.
# Server: WorldWindup t = 0, chant heard at 0.11 / 1.21 / 2.32 s (frames 7 / 73 / 139), the cut lands at 4.50 s (frame 270).
#   0-12    drops into the lunge: left hand low in front, right arm cocked high behind him ("Scale of the Dragon")
#   73-84   RECOIL: weight snaps back, the raised hand is pulled down across him to his left hip, like a sword to its sheath
#   139-150 TWIN METEORS: folds over the hip, both hands on it, eyes on the target; then he only winds tighter
#   264-270 the draw: hips, torso, arm, one after another; the hand crosses the line on frame 270
#   270-296 follow-through, arm thrown out and up, head last;  296-318 stands up
import math
import walk_core as W
import flame_core as F

FPS = 60
LENGTH = 318
CUT = 270
BEATS = [7, 73, 139]
HOLD = (152, 262)
ARM_LEAD = 1.0
HEAD_LAG = 2.4
EASE = dict(F.EASE)
EASE["whip"] = lambda u: u ** 2.4

G = dict(root=(4, 0, 0), rp=(0, 0.077, 0), neck=(-6, 0, 2), rarm=(-4, 0, 7), larm=(-4, 0, -7), rf=(0.67, 0.0), lf=(-0.67, 0.0), ry=-6, ly=6)
DRAW = dict(rf=(0.66, -1.32), lf=(-0.98, 1.38), ry=-4, ly=30)      # wound up: right foot in front, like any draw from the left hip
THRU = dict(rf=(1.02, 1.10), lf=(-0.62, -1.22), ry=-38, ly=2)       # the cut carries him through onto the left foot


def to(x, y, z, gx, gz):
    return ("to", (x, y, z), (gx, gz))


def P(**kw):
    p = dict(G)
    p.update(kw)
    rp, _, _, _, _ = legs(p["root"], p["rp"], p["rf"], p["lf"], p["ry"], p["ly"])
    for side, key in (("R", "rarm"), ("L", "larm")):
        if p[key][0] == "to":
            p[key] = F.reach(side, p["root"], rp, p[key][1], p[key][2])
    return p


def _aim(side, R, Pp, lift, yaw, tgt, th, ph):
    """leg pitch / roll that put the sole centre over tgt (x, z): damped Newton, starts from the straight-line answer"""
    sole = (W.SOLE_X[side], -2.0, 0.0)
    for _ in range(40):
        p = W.leg_point(side, R, Pp, lift, (th, yaw, ph), sole)
        fx, fz = p[0] - tgt[0], p[2] - tgt[1]
        if abs(fx) + abs(fz) < 1e-7:
            break
        h = 1e-3
        a = W.leg_point(side, R, Pp, lift, (th + h, yaw, ph), sole)
        b = W.leg_point(side, R, Pp, lift, (th, yaw, ph + h), sole)
        a11, a12, a21, a22 = (a[0] - p[0]) / h, (b[0] - p[0]) / h, (a[2] - p[2]) / h, (b[2] - p[2]) / h
        det = a11 * a22 - a12 * a21
        if abs(det) < 1e-9:
            break
        dt, dp = (fx * a22 - fz * a12) / det, (a11 * fz - a21 * fx) / det
        k = min(1.0, 9.0 / max(abs(dt), abs(dp), 1e-9))
        th, ph = max(-62.0, min(62.0, th - dt * k)), max(-50.0, min(50.0, ph - dp * k))
    return th, ph


def legs(root, rp, rf, lf, ry, ly):
    """legs for planted feet: pitch / roll put the sole centre on its mark, the lift (R6 'knee') takes up the height.
    if a leg cannot reach, the whole body comes down instead (legs never stretch)"""
    x, y, z = rp
    for _ in range(4):
        R, Pp = W.torso_frame(root, (x, y, z))
        out = {}
        short = 0.0
        for side, tgt, yaw in (("R", rf, ry), ("L", lf, ly)):
            piv = W.hip_pivot(side, R, Pp, 0.3)
            th = math.degrees(math.asin(max(-0.9, min(0.9, -(tgt[1] - piv[2]) / 2))))
            ph = math.degrees(math.asin(max(-0.7, min(0.7, (tgt[0] - piv[0] - W.SOLE_X[side]) / 2))))
            lift = 0.3
            for _ in range(20):
                th, ph = _aim(side, R, Pp, lift, yaw, tgt, th, ph)
                low = min(W.leg_point(side, R, Pp, lift, (th, yaw, ph), c)[1] for c in W.sole_corners(side))
                lift -= low * 0.9
                if abs(low) < 1e-5:
                    break
            out[side] = (th, yaw, ph, lift)
            short = min(short, lift)
        if short >= -1e-4:
            break
        y += short
    return (x, y, z), out["R"][:3], out["R"][3], out["L"][:3], out["L"][3]


KEYS = [
    (0, P(), "inout"),
    (3, P(root=(7, -4, 0), neck=(-9, 3, 2), rarm=(6, 0, 12), larm=(-8, 0, -10)), "out"),
    # --- "Scale of the Dragon": down into the lunge, left hand low in front, right arm cocked high
    (12, P(root=(-12, 30, 5), rp=(-0.05, -0.50, -0.05), neck=(5, -27, -6), larm=to(-1.30, 1.65, -1.15, 40, 0), rarm=to(1.15, 4.85, -0.40, 165, 6), **DRAW), "snap"),
    (18, P(root=(-11, 29, 5), rp=(-0.05, -0.47, -0.05), neck=(3, -26, -6), larm=to(-1.30, 1.72, -1.15, 40, 0), rarm=to(1.15, 4.82, -0.36, 165, 6), **DRAW), "inout"),
    (68, P(root=(-14, 34, 6), rp=(-0.06, -0.56, -0.08), neck=(4, -31, -7), larm=to(-1.32, 1.58, -1.15, 38, 0), rarm=to(1.20, 4.92, -0.10, 172, 10), **DRAW), "creep"),
    # --- "Recoil": weight snaps back, the raised hand is torn down across him to the left hip
    (73, P(root=(-18, 30, 6), rp=(-0.05, -0.60, -0.18), neck=(8, -28, -6), larm=to(-1.25, 1.55, -1.22, 42, 2), rarm=to(1.10, 4.70, -0.60, 158, 4), **DRAW), "out"),
    (81, P(root=(12, 50, -5), rp=(0.02, -0.50, 0.30), neck=(-10, -46, 4), larm=to(-1.75, 2.05, -0.10, 18, -10), rarm=to(-0.90, 2.75, -1.00, 70, -80), **DRAW), "snap"),
    (87, P(root=(10, 48, -4), rp=(0.02, -0.48, 0.26), neck=(-8, -45, 4), larm=to(-1.72, 2.10, -0.12, 18, -10), rarm=to(-0.88, 2.78, -1.02, 70, -80), **DRAW), "inout"),
    (134, P(root=(11, 53, -5), rp=(0.02, -0.55, 0.30), neck=(-9, -50, 5), larm=to(-1.76, 2.00, -0.10, 18, -10), rarm=to(-0.98, 2.68, -0.95, 70, -82), **DRAW), "creep"),
    # --- "Twin Meteors": folds over the hip, both hands on it, eyes on the target
    (139, P(root=(14, 48, -6), rp=(0.03, -0.50, 0.36), neck=(-12, -45, 5), larm=to(-1.72, 2.15, -0.10, 20, -12), rarm=to(-0.80, 2.90, -1.05, 74, -78), **DRAW), "out"),
    (148, P(root=(-19, 58, 3), rp=(-0.05, -0.68, 0.00), neck=(4, -53, -8), larm=to(-1.55, 1.55, -0.55, 30, 6), rarm=to(-1.25, 1.95, -0.80, 58, -88), **DRAW), "snap"),
    (155, P(root=(-17, 56, 3), rp=(-0.05, -0.64, 0.02), neck=(3, -52, -8), larm=to(-1.55, 1.60, -0.55, 30, 6), rarm=to(-1.25, 2.00, -0.80, 58, -88), **DRAW), "inout"),
    (262, P(root=(-22, 66, 4), rp=(-0.06, -0.76, 0.06), neck=(6, -61, -10), larm=to(-1.60, 1.42, -0.45, 28, 4), rarm=to(-1.35, 1.80, -0.65, 54, -92), **DRAW), "creep"),
    # --- the draw: hips, torso, arm; he steps through onto the left foot
    (266, P(root=(-16, 38, 2), rp=(-0.02, -0.70, -0.12), neck=(4, -33, -5), larm=to(-1.80, 2.00, -0.10, 16, -20), rarm=to(-0.60, 2.15, -1.45, 66, -66), **DRAW), "in2"),
    (270, P(root=(-7, -26, -4), rp=(0.04, -0.46, -0.36), neck=(-2, 24, 2), larm=to(-1.75, 2.25, 0.95, -36, -40), rarm=to(1.70, 2.70, -1.35, 66, 34), **THRU), "whip"),
    (274, P(root=(0, -52, -7), rp=(0.06, -0.36, -0.40), neck=(-6, 49, 3), larm=to(-1.60, 2.40, 1.30, -52, -40), rarm=to(2.30, 3.95, 0.45, 96, 118), **THRU), "out"),
    (280, P(root=(3, -48, -6), rp=(0.05, -0.33, -0.34), neck=(-9, 45, 5), larm=to(-1.65, 2.35, 1.20, -48, -38), rarm=to(2.32, 4.15, 0.55, 96, 124), **THRU), "inout"),
    (296, P(root=(5, -42, -5), rp=(0.04, -0.28, -0.26), neck=(-10, 39, 5), larm=to(-1.72, 2.25, 0.95, -40, -34), rarm=to(2.30, 3.85, 0.50, 86, 112), **THRU), "drift"),
    (318, P(), "inout"),
]


for _i, (_f, _p, _e) in enumerate(KEYS):
    for _c in ("root", "neck", "rarm", "larm"):
        _p[_c] = tuple(round(v, 2) for v in _p[_c])
    _p["rp"] = tuple(round(v, 3) for v in _p["rp"])


def _lerp(a, b, u):
    if isinstance(a, tuple):
        return tuple(x + (y - x) * u for x, y in zip(a, b))
    return a + (b - a) * u


def _sample(chan, f):
    f = max(KEYS[0][0], min(KEYS[-1][0], f))
    for i in range(len(KEYS) - 1):
        f0, p0, _ = KEYS[i]
        f1, p1, ease = KEYS[i + 1]
        if f <= f1:
            u = (f - f0) / max(f1 - f0, 1e-6)
            return _lerp(p0[chan], p1[chan], EASE[ease](u))
    return KEYS[-1][1][chan]


def strain(f):
    """the held coil trembles harder and harder, dead still the instant he moves"""
    if f <= HOLD[0] or f >= HOLD[1]:
        return 0.0
    return ((f - HOLD[0]) / (HOLD[1] - HOLD[0])) ** 2


def frame(f, live=False):
    """the pose on frame f. live adds breathing and the trembling hold, for previews: in the game the Lua module adds them itself"""
    root, rarm, larm = _sample("root", f), _sample("rarm", f + ARM_LEAD), _sample("larm", f + ARM_LEAD)
    if live:
        q = strain(f)
        br = math.sin(f / FPS * 2 * math.pi * 0.55) * (1.0 if 18 < f < 262 else 0.0)
        root = (root[0] + 0.7 * br, root[1], root[2] + 0.35 * q * math.sin(f * 0.68))
        rarm = (rarm[0] + 1.0 * q * math.sin(f * 0.78), 0.0, rarm[2] + 0.5 * q * math.sin(f * 1.3))
        larm = (larm[0] + 0.9 * q * math.sin(f * 0.88 + 1), 0.0, larm[2])
    rp, rleg, rl, lleg, ll = legs(root, _sample("rp", f), _sample("rf", f), _sample("lf", f), _sample("ry", f), _sample("ly", f))
    z = (0.0, 0.0, 0.0)
    return {"root": (root, rp), "neck": (_sample("neck", f - HEAD_LAG), z), "rarm": (rarm, z), "larm": (larm, z),
            "rleg": (rleg, (0.0, rl, 0.0)), "lleg": (lleg, (0.0, ll, 0.0))}


def build(live=False):
    return [frame(f, live) for f in range(0, LENGTH + 1)]


if __name__ == "__main__":
    fr = build()
    for f in (0, 7, 12, 40, 68, 73, 77, 81, 110, 134, 139, 143, 148, 200, 262, 266, 268, 270, 272, 274, 280, 296, 308, 318):
        l, r = F.hands(fr[f])
        print(f, "L (%.2f %.2f %.2f)" % l, "R (%.2f %.2f %.2f)" % r, "y %.2f lifts R %.2f L %.2f" % (fr[f]["root"][1][1], fr[f]["rleg"][1][1], fr[f]["lleg"][1][1]))
