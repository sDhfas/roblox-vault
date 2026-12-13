# m1_core.py - Sukuna's 4-hit M1 combo as ONE continuous action (vault rules 11-17), R6, RigAnimator space.
# 1 right straight  2 left hook  3 low lunging right body blow  4 chambered right push-kick (stun finisher).
# Each hit: start down -> load (body coils, other hand comes forward) -> creep -> 2-frame release with the body
# following, the other hand yanked back -> overshoot -> drift/hold. Hit N's follow-through IS hit N+1's load.
# Legs turn with the torso; the head arrives last; arms lead the torso by a hair. Feet are auto-planted.
import math
import walk_core as W

FPS = 30
CUTS = [0, 15, 29, 45, 76]
HITS = [9, 22, 37, 57]
ARM_LEAD = 0.6     # frames the arms run ahead of the torso
HEAD_LAG = 1.5     # frames the head runs behind

EASE = {
    "inout": lambda u: 0.5 - 0.5 * math.cos(math.pi * u),
    "in": lambda u: u * u * u,                   # accelerate: peak speed at contact
    "out": lambda u: 1 - (1 - u) ** 2,
    "drift": lambda u: math.sin(u * math.pi / 2),
    "snap": lambda u: 1 - (1 - u) ** 4,
}

G = dict(root=(3, 0, 0), rp=(0, 0, 0), neck=(3, 0, 2), rarm=(-4, 0, 6), larm=(-4, 0, -6),
         rleg=(0, -3, 3), lleg=(0, 3, -3), rl=0.0, ll=0.0)


def P(**kw):
    p = dict(G)
    p.update(kw)
    return p


def legs_turn(yaw, rx=0, lx=0, rz=3, lz=-3):
    return dict(rleg=(rx, yaw - 3, rz), lleg=(lx, yaw + 3, lz))


KEYS = [  # (frame, pose, easing INTO this key)
    (0, P(), "inout"),
    # ---- 1: right straight
    (3, P(root=(4, -6, 0), rarm=(-12, 0, 10), **legs_turn(-6)), "inout"),
    (6, P(root=(6, -26, -2), rp=(0, -0.04, 0.12), neck=(2, 22, 2), rarm=(-38, 0, 16), larm=(28, 0, -10),
          rl=0.06, **legs_turn(-26, -6, 8)), "inout"),
    (7, P(root=(6, -30, -2), rp=(0, -0.05, 0.14), neck=(2, 25, 2), rarm=(-42, 0, 17), larm=(30, 0, -10),
          rl=0.07, **legs_turn(-30, -6, 8)), "drift"),
    (9, P(root=(-8, 30, 1), rp=(0, -0.08, -0.32), neck=(-4, -24, -1), rarm=(88, 0, -4), larm=(-32, 0, -12),
          rl=0.10, ll=0.08, **legs_turn(30, -22, 18)), "in"),
    (10, P(root=(-10, 34, 1), rp=(0, -0.09, -0.36), neck=(-5, -27, -1), rarm=(93, 0, -5), larm=(-34, 0, -12),
           rl=0.10, ll=0.08, **legs_turn(34, -23, 19)), "out"),
    (15, P(root=(-7, 31, 1), rp=(0, -0.08, -0.33), neck=(-4, -23, -1), rarm=(84, 0, -4), larm=(-30, 0, -12),
           rl=0.09, ll=0.07, **legs_turn(31, -21, 17)), "drift"),
    # ---- 2: left hook (the straight's follow-through has the left shoulder back already)
    (19, P(root=(4, 40, -3), rp=(0, -0.08, -0.22), neck=(0, -32, 0), rarm=(40, 0, -8), larm=(35, 0, -72),
           rl=0.08, ll=0.06, **legs_turn(40, -14, 14)), "inout"),
    (20, P(root=(4, 43, -3), rp=(0, -0.09, -0.22), neck=(0, -34, 0), rarm=(42, 0, -8), larm=(36, 0, -76),
           rl=0.08, ll=0.06, **legs_turn(43, -14, 14)), "drift"),
    (22, P(root=(-6, -24, -2), rp=(0, -0.10, -0.30), neck=(-3, 20, 1), rarm=(-30, 0, 10), larm=(84, 0, -14),
           rl=0.08, ll=0.10, **legs_turn(-24, -18, 16)), "in"),
    (23, P(root=(-7, -29, -2), rp=(0, -0.11, -0.32), neck=(-3, 23, 1), rarm=(-33, 0, 10), larm=(88, 0, -10),
           rl=0.08, ll=0.10, **legs_turn(-29, -18, 16)), "out"),
    (29, P(root=(-5, -27, -1), rp=(0, -0.10, -0.30), neck=(-2, 22, 1), rarm=(-28, 0, 10), larm=(80, 0, -12),
           rl=0.08, ll=0.09, **legs_turn(-27, -17, 15)), "drift"),
    # ---- 3: low lunging right body blow (the hook's follow-through has the right shoulder back)
    (33, P(root=(-12, -38, -2), rp=(0, -0.35, 0.05), neck=(10, 30, 0), rarm=(-24, 0, 14), larm=(48, 0, -16),
           rl=0.25, ll=0.25, **legs_turn(-38, -8, 10)), "inout"),
    (34, P(root=(-13, -40, -2), rp=(0, -0.40, 0.07), neck=(11, 31, 0), rarm=(-27, 0, 14), larm=(50, 0, -16),
           rl=0.28, ll=0.28, **legs_turn(-40, -8, 10)), "drift"),
    (37, P(root=(-28, 24, 2), rp=(0, -0.55, -0.62), neck=(22, -22, -1), rarm=(70, 0, -6), larm=(-36, 0, -14),
           rl=0.08, ll=0.08, **legs_turn(24, -42, 38)), "in"),
    (38, P(root=(-31, 27, 2), rp=(0, -0.57, -0.68), neck=(24, -24, -1), rarm=(74, 0, -6), larm=(-38, 0, -14),
           rl=0.08, ll=0.08, **legs_turn(27, -43, 39)), "out"),
    (45, P(root=(-26, 25, 2), rp=(0, -0.52, -0.64), neck=(21, -22, -1), rarm=(66, 0, -6), larm=(-34, 0, -14),
           rl=0.08, ll=0.08, **legs_turn(25, -41, 37)), "drift"),
    # ---- 4: rise, chamber the right knee, a beat of stillness, push-kick
    (50, P(root=(6, 8, 0), rp=(0, -0.10, 0.10), neck=(-6, -6, 0), rarm=(20, 0, 30), larm=(10, 0, -34),
           rleg=(40, 0, 4), lleg=(-4, 0, -3), rl=0.45, ll=0.02), "inout"),
    (54, P(root=(14, 12, -3), rp=(0, 0.0, 0.18), neck=(-10, -10, 0), rarm=(-10, 0, 42), larm=(24, 0, -40),
           rleg=(78, 4, 6), lleg=(-6, 0, -4), rl=0.62, ll=0.02), "out"),
    (55, P(root=(15, 13, -3), rp=(0, 0.0, 0.19), neck=(-10, -11, 0), rarm=(-12, 0, 43), larm=(25, 0, -41),
           rleg=(82, 4, 6), lleg=(-6, 0, -4), rl=0.64, ll=0.02), "drift"),
    (57, P(root=(24, -6, -4), rp=(0, 0.02, 0.32), neck=(-20, 6, 0), rarm=(-42, 0, 28), larm=(-18, 0, -30),
           rleg=(96, 0, 2), lleg=(-10, 0, -4), rl=0.18, ll=0.02), "in"),
    (58, P(root=(26, -7, -4), rp=(0, 0.02, 0.34), neck=(-21, 7, 0), rarm=(-45, 0, 28), larm=(-20, 0, -30),
           rleg=(100, 0, 2), lleg=(-11, 0, -4), rl=0.16, ll=0.02), "out"),
    (64, P(root=(22, -5, -3), rp=(0, 0.0, 0.30), neck=(-18, 5, 0), rarm=(-38, 0, 26), larm=(-16, 0, -28),
           rleg=(94, 0, 2), lleg=(-10, 0, -4), rl=0.18, ll=0.02), "drift"),
    (70, P(root=(8, 0, 0), rp=(0, -0.06, 0.08), neck=(4, 0, 2), rarm=(-8, 0, 10), larm=(-6, 0, -10),
           rleg=(12, -2, 3), lleg=(-2, 2, -3), rl=0.10, ll=0.02), "inout"),
    (76, P(), "inout"),
]

KICK = (47, 51, 67, 72)  # right leg leaves the ground 47->51, back down 67->72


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


def _smooth01(a, b, f):
    if f <= a:
        return 0.0
    if f >= b:
        return 1.0
    return W.smoothstep((f - a) / (b - a))


def right_planted(f):
    a, b, c, d = KICK
    return 1.0 - _smooth01(a, b, f) + _smooth01(c, d, f)


def frame(f):
    """pose at frame f: dict joint -> ((rx,ry,rz),(px,py,pz)) after overlap timing + foot planting."""
    pose = {
        "root": (_sample("root", f), _sample("rp", f)),
        "neck": (_sample("neck", f - HEAD_LAG), (0.0, 0.0, 0.0)),
        "rarm": (_sample("rarm", f + ARM_LEAD), (0.0, 0.0, 0.0)),
        "larm": (_sample("larm", f + ARM_LEAD), (0.0, 0.0, 0.0)),
        "rleg": (_sample("rleg", f), (0.0, _sample("rl", f), 0.0)),
        "lleg": (_sample("lleg", f), (0.0, _sample("ll", f), 0.0)),
    }
    # feet: drop the body until the higher planted foot touches, slide the other leg up (never stretch a leg)
    def lowest(p, side, key):
        R, Pp = W.torso_frame(*p["root"])
        return min(W.leg_point(side, R, Pp, p[key][1][1], p[key][0], c)[1] for c in W.sole_corners(side))
    wr = right_planted(f)
    lo_l = lowest(pose, "L", "lleg")
    lo_r = lowest(pose, "R", "rleg")
    d = (1 - wr) * lo_l + wr * max(lo_l, lo_r)
    rot, pos = pose["root"]
    pose["root"] = (rot, (pos[0], pos[1] - d, pos[2]))
    for side, key, w in (("L", "lleg", 1.0), ("R", "rleg", wr)):
        lo = lowest(pose, side, key)
        if lo < 0:
            r, p = pose[key]
            pose[key] = (r, (p[0], p[1] - lo * w, p[2]))
    return pose


def build():
    return [frame(f) for f in range(CUTS[0], CUTS[-1] + 1)]
