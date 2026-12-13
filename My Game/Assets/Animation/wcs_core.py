# wcs_core.py - Ryomen Sukuna's World Cutting Slash cast as ONE continuous action (vault rules 11-17), R6,
# RigAnimator space (degrees; X pitch +arm forward/+torso back, Y twist +left, Z roll +right arm out).
# Synced to the server: WorldWindup is t = 0, the cut lands at t = 1.40 s (SukunaData.World.Windup) = frame 42.
#   0-4    activation: he straightens, chin up, settles his weight (a confident, unhurried start)
#   4      "Scale of the Dragon": right hand rises into the two-finger sign in front of his face
#   15     "Recoil": the hand draws back across his chest, torso coils left (rubber band LOAD, rule 17)
#   26     "Twin Meteors": deeper coil, weight drops, left hand comes under the right; then a beat of stillness
#   40-42  release: torso whips right, the right hand sweeps the cut out to the side, left hand yanked back
#   42-54  follow-through hold (he stays rooted until the server frees him at 1.8 s), head arrives last
#   54-64  recover to his upright stance
import math
import walk_core as W

FPS = 30
LENGTH = 64            # frames (2.13 s)
CUT = 42               # frame of the cut = server windup 1.40 s
BEATS = [4, 15, 26]    # chant phrases (frames)
ARM_LEAD = 0.6
HEAD_LAG = 1.6

EASE = {
    "inout": lambda u: 0.5 - 0.5 * math.cos(math.pi * u),
    "in": lambda u: u * u * u,
    "out": lambda u: 1 - (1 - u) ** 2,
    "drift": lambda u: math.sin(u * math.pi / 2),
    "snap": lambda u: 1 - (1 - u) ** 4,
    "creep": lambda u: u,
}

# his idle-ish stance: slightly wide, chin up, weight back (arrogant)
G = dict(root=(4, 0, 0), rp=(0, 0, 0), neck=(-6, 0, 2), rarm=(-4, 0, 7), larm=(-4, 0, -7),
         rleg=(0, -6, 5), lleg=(0, 6, -5), rl=0.0, ll=0.0)


def P(**kw):
    p = dict(G)
    p.update(kw)
    return p


def stance(yaw, rx=0, lx=0, rz=5, lz=-5):
    return dict(rleg=(rx, yaw - 6, rz), lleg=(lx, yaw + 6, lz))


KEYS = [  # (frame, pose, easing INTO this key)
    (0, P(), "inout"),
    # activation: straighten, settle
    (3, P(root=(6, -4, 0), neck=(-9, 4, 2), rarm=(4, 0, 10), larm=(-8, 0, -9), **stance(-4)), "out"),
    # "Scale of the Dragon": hand up into the sign, face height, slightly across; he looks at nothing in particular
    (7, P(root=(5, -10, 1), neck=(-8, 8, 1), rarm=(118, 0, -26), larm=(-10, 0, -11), **stance(-10)), "snap"),
    (14, P(root=(5, -11, 1), neck=(-8, 9, 1), rarm=(121, 0, -28), larm=(-11, 0, -12), **stance(-11)), "creep"),
    # "Recoil": draw the hand back across the chest, torso coils left, weight to the left leg
    (19, P(root=(0, 26, -2), rp=(0, -0.10, 0.10), neck=(-4, -18, 0), rarm=(84, 0, -70), larm=(18, 0, -30),
           rl=0.06, **stance(26, 0, -6)), "snap"),
    (25, P(root=(0, 29, -2), rp=(0, -0.12, 0.12), neck=(-4, -20, 0), rarm=(86, 0, -74), larm=(20, 0, -32),
           rl=0.07, **stance(29, 0, -6)), "creep"),
    # "Twin Meteors": deeper coil, sink, left hand comes under the right; then absolute stillness
    (30, P(root=(-6, 40, -3), rp=(0, -0.28, 0.20), neck=(2, -30, -1), rarm=(92, 0, -86), larm=(58, 0, 22),
           rl=0.16, ll=0.04, **stance(40, -4, -10)), "snap"),
    (40, P(root=(-7, 42, -3), rp=(0, -0.30, 0.21), neck=(2, -31, -1), rarm=(93, 0, -88), larm=(60, 0, 24),
           rl=0.17, ll=0.04, **stance(42, -4, -10)), "creep"),
    # release: whip right, the hand sweeps out to the side (accelerates INTO the cut), left hand yanked back
    (42, P(root=(-4, -32, 2), rp=(0, -0.26, -0.30), neck=(0, 18, 1), rarm=(50, 0, 82), larm=(-46, 0, -34),
           rl=0.05, ll=0.14, **stance(-32, -14, 10)), "in"),
    (44, P(root=(-3, -40, 2), rp=(0, -0.25, -0.34), neck=(-1, 24, 1), rarm=(34, 0, 98), larm=(-52, 0, -38),
           rl=0.05, ll=0.15, **stance(-40, -15, 11)), "out"),
    # follow-through hold, drifting
    (54, P(root=(0, -36, 1), rp=(0, -0.20, -0.28), neck=(-5, 22, 1), rarm=(28, 0, 92), larm=(-44, 0, -30),
           rl=0.04, ll=0.12, **stance(-36, -12, 9)), "drift"),
    # recover
    (64, P(), "inout"),
]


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


def frame(f):
    pose = {
        "root": (_sample("root", f), _sample("rp", f)),
        "neck": (_sample("neck", f - HEAD_LAG), (0.0, 0.0, 0.0)),
        "rarm": (_sample("rarm", f + ARM_LEAD), (0.0, 0.0, 0.0)),
        "larm": (_sample("larm", f + ARM_LEAD), (0.0, 0.0, 0.0)),
        "rleg": (_sample("rleg", f), (0.0, _sample("rl", f), 0.0)),
        "lleg": (_sample("lleg", f), (0.0, _sample("ll", f), 0.0)),
    }
    # both feet stay planted: drop the body until the higher foot touches, slide the other leg up (never stretch)
    def lowest(p, side, key):
        R, Pp = W.torso_frame(*p["root"])
        return min(W.leg_point(side, R, Pp, p[key][1][1], p[key][0], c)[1] for c in W.sole_corners(side))
    d = max(lowest(pose, "L", "lleg"), lowest(pose, "R", "rleg"))
    rot, pos = pose["root"]
    pose["root"] = (rot, (pos[0], pos[1] - d, pos[2]))
    for side, key in (("L", "lleg"), ("R", "rleg")):
        lo = lowest(pose, side, key)
        if lo < 0:
            r, p = pose[key]
            pose[key] = (r, (p[0], p[1] - lo, p[2]))
    return pose


def build():
    return [frame(f) for f in range(0, LENGTH + 1)]
