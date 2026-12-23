# flame_core.py - Ryomen Sukuna's Fuga formation (v3, 2026-12-21), R6, RigAnimator space
# (degrees; X pitch +arm forward/+torso back, Y twist +left, Z roll +right arm out). 60 fps.
# Re-authored from the anime reference. The fire lives on his LEFT hand (the bow hand), as in the clip.
# Synced to the server and the (untouched) audio: FlameDraw t = 0, ignite 20, nock 76, "Fuga" 90, release 126.
#   0-15    GATHER: the left fist comes up across his body, he looks down at it; the torso winds to his right
#   20      IGNITE: the fist clenches and bursts into flame
#   22-34   SWEEP: the burning arm drops across his waist and whips out to his left; chest opens, chin up
#   34-45   hold, cocky: the ribbon of fire loops around him
#   53      STACK: left hand low palm up, right hand on top palm down
#   53-68   PULL: the hands draw a braided rope of fire apart on a slant, right high past his temple, left low by the hip
#   74      HOOK: left arm out at the target, the right hand hooks the fire off its fingertips
#   76-82   NOCK: snaps side-on into a wide low archer stance
#   82-124  DRAW to the cheek, sinking; "Fuga" chin-up at 90; tension builds
#   126     RELEASE: string hand snaps open behind him, the bow arm kicks and stays out
#   126-159 recoil and settle
import math
import walk_core as W

FPS = 60
LENGTH = 159
RELEASE = 126
IGNITE = 20
NOCK = 76
FUGA = 90           # he says "Fuga" here (SukunaData.Flame.FugaAt = 1.5 s)
ARM_LEAD = 1.2      # arms lead the torso by ~20 ms (frames @60)
HEAD_LAG = 3.0      # the head arrives last

EASE = {
    "inout": lambda u: 0.5 - 0.5 * math.cos(math.pi * u),
    "in": lambda u: u * u * u,
    "in2": lambda u: u * u,
    "out": lambda u: 1 - (1 - u) ** 2,
    "drift": lambda u: math.sin(u * math.pi / 2),
    "snap": lambda u: 1 - (1 - u) ** 4,
    "creep": lambda u: u,
}

HAND = {"R": (0.5, -1.5, 0.0), "L": (-0.5, -1.5, 0.0)}


def hand_of(side, root, rp, arm):
    """fist centre in character space (y up from the ground, forward -z)"""
    R, P = W.torso_frame(root, rp)
    return W.add(W.add(P, W.mv(R, W.SHOULDER[side])), W.mv(W.mm(R, W.euler(*arm)), HAND[side]))


def reach(side, root, rp, target, guess):
    """arm (pitch, 0, roll) that brings the fist as close as it can get to a point in character space"""
    best = None
    x, z = guess
    step = 24.0
    def cost(a, b):
        h = hand_of(side, root, rp, (a, 0, b))
        return sum((h[i] - target[i]) ** 2 for i in range(3)) + 1e-6 * ((a - guess[0]) ** 2 + (b - guess[1]) ** 2)
    c = cost(x, z)
    while step > 0.02:
        moved = False
        for dx, dz in ((step, 0), (-step, 0), (0, step), (0, -step), (step, step), (-step, -step), (step, -step), (-step, step)):
            c2 = cost(x + dx, z + dz)
            if c2 < c - 1e-9:
                x, z, c, moved = x + dx, z + dz, c2, True
        if not moved:
            step *= 0.5
    return (round(x, 2), 0, round(z, 2))


G = dict(root=(4, 0, 0), rp=(0, 0, 0), neck=(-6, 0, 2), rarm=(-4, 0, 7), larm=(-4, 0, -7),
         rleg=(0, -6, 5), lleg=(0, 6, -5), rl=0.0, ll=0.0)


def plant(root, rp, rleg, rl, lleg, ll):
    """both feet stay planted: drop the body until the higher foot touches, slide the other leg up (never stretch)"""
    def lowest(q, side, rot, lift):
        R, Pp = W.torso_frame(root, q)
        return min(W.leg_point(side, R, Pp, lift, rot, c)[1] for c in W.sole_corners(side))
    d = max(lowest(rp, "L", lleg, ll), lowest(rp, "R", rleg, rl))
    q = (rp[0], rp[1] - d, rp[2])
    lo_l, lo_r = lowest(q, "L", lleg, ll), lowest(q, "R", rleg, rl)
    return q, rl - min(lo_r, 0.0), ll - min(lo_l, 0.0)


def P(**kw):
    p = dict(G)
    p.update(kw)
    q, _, _ = plant(p["root"], p["rp"], p["rleg"], p["rl"], p["lleg"], p["ll"])
    for side, key in (("R", "rarm"), ("L", "larm")):       # a hand can be given as a target: ("to", (x,y,z), guess)
        v = p[key]
        if v[0] == "to":
            p[key] = reach(side, p["root"], q, v[1], v[2])
    return p


def stance(yaw, rx=0, lx=0, rz=5, lz=-5, spread=6):
    return dict(rleg=(rx, yaw - spread, rz), lleg=(lx, yaw + spread, lz))


def to(x, y, z, gx, gz):
    return ("to", (x, y, z), (gx, gz))


KEYS = [  # (frame, pose, easing INTO this key)
    (0, P(), "inout"),
    # --- GATHER: the left fist comes up across his body, the torso winds to his right
    (8, P(root=(3, -12, 1), rp=(0, -0.02, 0), neck=(4, -2, 2), larm=to(-0.55, 2.75, -1.35, 60, 20), rarm=(-10, 0, 10),
          **stance(-9, 2, -2)), "inout"),
    (15, P(root=(-3, -30, 3), rp=(0.03, -0.09, 0), neck=(14, 4, 4), larm=to(0.55, 3.15, -1.45, 78, 38), rarm=(-20, 0, 13),
           rl=0.1, ll=0.1, **stance(-20, 3, -4, 6, -6, 7)), "inout"),
    # --- IGNITE (20): the fist clenches, lifts a touch, bursts into flame
    (20, P(root=(-4, -34, 3), rp=(0.04, -0.12, 0), neck=(10, 6, 4), larm=to(0.62, 3.42, -1.45, 86, 40), rarm=(-24, 0, 14),
           rl=0.13, ll=0.13, **stance(-22, 3, -4, 6, -6, 7)), "out"),
    (22, P(root=(-5, -36, 3), rp=(0.04, -0.13, 0), neck=(9, 8, 4), larm=to(0.60, 3.36, -1.45, 84, 40), rarm=(-25, 0, 14),
           rl=0.14, ll=0.14, **stance(-23, 3, -4, 6, -6, 7)), "creep"),
    # --- SWEEP: drops across his waist and whips out to his left
    (26, P(root=(-9, -14, 0), rp=(0.0, -0.20, -0.04), neck=(8, 6, 0), larm=to(-0.55, 1.95, -1.55, 50, 12), rarm=(-26, 0, 18),
           rl=0.24, ll=0.22, **stance(-10, 4, -4, 7, -7, 8)), "in2"),
    (31, P(root=(0, 20, -3), rp=(-0.05, -0.15, 0), neck=(-3, -10, -2), larm=to(-2.35, 2.30, -0.75, 34, -62), rarm=(-6, 0, 30),
           rl=0.12, ll=0.14, **stance(9, 4, -4, 8, -8, 9)), "out"),
    (35, P(root=(5, 27, -4), rp=(-0.06, -0.12, 0), neck=(-9, -18, -5), larm=to(-2.40, 2.75, -0.10, 14, -72), rarm=(4, 0, 34),
           rl=0.08, ll=0.1, **stance(12, 4, -4, 8, -8, 9)), "out"),
    (45, P(root=(6, 20, -3), rp=(-0.05, -0.10, 0), neck=(-12, -14, -8), larm=to(-2.38, 2.45, -0.45, 20, -62), rarm=(2, 0, 28),
           rl=0.07, ll=0.08, **stance(10, 4, -4, 8, -8, 9)), "drift"),
    # --- STACK: left low palm up, right over it palm down
    (53, P(root=(-5, -2, 0), rp=(0, -0.16, 0), neck=(13, 2, 0), larm=to(-0.12, 2.72, -1.25, 62, 34), rarm=to(0.12, 3.25, -1.40, 82, -34),
           rl=0.16, ll=0.15, **stance(-3, 3, -3, 8, -8, 9)), "inout"),
    # --- PULL: the hands draw a rope of fire apart on a slant, right one high past his temple, left one low by the hip
    (64, P(root=(6, 9, -7), rp=(-0.03, -0.12, 0), neck=(-7, -8, 5), larm=to(-1.46, 2.30, -1.02, 40, -18), rarm=to(1.44, 4.80, -1.00, 142, 18),
           rl=0.09, ll=0.12, **stance(4, 3, -3, 9, -9, 9)), "out"),
    (68, P(root=(7, 10, -8), rp=(-0.03, -0.12, 0), neck=(-8, -9, 6), larm=to(-1.55, 2.24, -0.98, 38, -20), rarm=to(1.54, 4.88, -0.96, 144, 20),
           rl=0.09, ll=0.12, **stance(4, 3, -3, 9, -9, 9)), "creep"),
    # --- HOOK: left arm out at the target, right hand hooks the fire off its fingertips
    (74, P(root=(-7, -42, 1), rp=(0, -0.22, -0.05), neck=(3, 38, 0), larm=to(-0.10, 3.45, -2.05, 92, -30), rarm=to(0.30, 3.80, -1.75, 98, -72),
           rl=0.3, ll=0.22, **stance(-42, -2, -8, 14, -14, 11)), "inout"),
    # --- NOCK (76): snaps side-on into a WIDE low archer stance
    (77, P(root=(-6, -70, 2), rp=(0, -0.36, -0.04), neck=(-4, 66, 0), larm=to(0.34, 3.55, -2.45, 104, -70), rarm=to(0.62, 3.70, -1.05, 112, -78),
           rl=0.46, ll=0.34, **stance(-70, -5, -10, 22, -22, 13)), "snap"),
    (83, P(root=(-4, -73, 2), rp=(0, -0.39, -0.02), neck=(-5, 69, 0), larm=to(0.40, 3.64, -2.45, 104, -70), rarm=to(0.66, 3.74, -0.85, 114, -74),
           rl=0.44, ll=0.33, **stance(-73, -5, -10, 23, -23, 13)), "out"),
    # --- DRAW to the cheek, sinking into the stance
    (118, P(root=(3, -80, 4), rp=(0, -0.46, 0.04), neck=(-5, 76, -5), larm=to(0.46, 3.74, -2.40, 100, -78), rarm=to(0.70, 3.82, -0.22, 124, -52),
            rl=0.52, ll=0.4, **stance(-79, -6, -11, 24, -24, 13)), "in2"),
    (124, P(root=(5, -82, 5), rp=(0, -0.48, 0.06), neck=(-5, 78, -6), larm=to(0.46, 3.75, -2.38, 98, -80), rarm=to(0.70, 3.84, -0.08, 126, -48),
            rl=0.54, ll=0.41, **stance(-80, -6, -11, 24, -24, 13)), "out"),
    # --- RELEASE (126): string hand snaps open behind him; the bow arm kicks and stays out
    (126, P(root=(12, -88, 1), rp=(0, -0.40, 0.14), neck=(-10, 82, 1), larm=to(0.10, 3.95, -2.25, 108, -86), rarm=(80, 0, 34),
            rl=0.44, ll=0.34, **stance(-82, -6, -11, 24, -24, 13)), "in"),
    (131, P(root=(12, -87, 2), rp=(0, -0.38, 0.16), neck=(-13, 81, 3), larm=to(0.10, 3.80, -2.30, 104, -86), rarm=(56, 0, 52),
            rl=0.38, ll=0.3, **stance(-82, -5, -10, 23, -23, 13)), "out"),
    (143, P(root=(7, -76, 1), rp=(0, -0.24, 0.05), neck=(-12, 71, -2), larm=(92, 0, -76), rarm=(34, 0, 38),
            rl=0.2, ll=0.15, **stance(-74, -4, -8, 16, -16, 10)), "drift"),
    (159, P(root=(5, -26, 0), rp=(0, -0.03, 0), neck=(-7, 22, 0), rarm=(8, 0, 14), larm=(6, 0, -12),
            rl=0.02, **stance(-26)), "inout"),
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


def _tremble(f):
    """tension in the held draw: grows with the pull, gone the instant he lets go"""
    if f < NOCK + 4 or f >= RELEASE:
        return 0.0
    return ((f - NOCK - 4) / (RELEASE - NOCK - 4)) ** 2


def _fuga(f):
    """announce accent: a quick chin-up snap on the word, then it eases back (0 outside 86-108)"""
    if f < FUGA - 4 or f > FUGA + 18:
        return 0.0
    if f <= FUGA + 2:
        u = (f - (FUGA - 4)) / 6.0
        return 1 - (1 - u) ** 3
    u = (f - (FUGA + 2)) / 16.0
    return 1 - (0.5 - 0.5 * math.cos(math.pi * u))


def frame(f):
    tr = _tremble(f)
    fu = _fuga(f)
    jit = (0.8 * math.sin(f * 1.9) + 0.5 * math.sin(f * 3.7 + 1.3)) * tr
    breathe = math.sin(f / FPS * 2 * math.pi * 0.9) * (1.0 if f < 60 else 0.4)
    rarm = _sample("rarm", f + ARM_LEAD)
    larm = _sample("larm", f + ARM_LEAD)
    rarm = (rarm[0] + jit * 0.9, rarm[1], rarm[2] + jit * 0.6)
    larm = (larm[0] - jit * 0.4, larm[1], larm[2] + jit * 0.25)
    root = _sample("root", f)
    root = (root[0] + breathe * 0.6, root[1], root[2])
    pose = {
        "root": (root, _sample("rp", f)),
        "neck": (_neck_accent(_sample("neck", f - HEAD_LAG), fu), (0.0, 0.0, 0.0)),
        "rarm": (rarm, (0.0, 0.0, 0.0)),
        "larm": (larm, (0.0, 0.0, 0.0)),
        "rleg": (_sample("rleg", f), (0.0, _sample("rl", f), 0.0)),
        "lleg": (_sample("lleg", f), (0.0, _sample("ll", f), 0.0)),
    }
    rot, pos = pose["root"]
    q, rl, ll = plant(rot, pos, pose["rleg"][0], pose["rleg"][1][1], pose["lleg"][0], pose["lleg"][1][1])
    pose["root"] = (rot, q)
    pose["rleg"] = (pose["rleg"][0], (0.0, rl, 0.0))
    pose["lleg"] = (pose["lleg"][0], (0.0, ll, 0.0))
    return pose


def _neck_accent(n, fu):
    # chin up (-pitch) and a small tilt toward the target while he says it
    return (n[0] - 9 * fu, n[1] + 3 * fu, n[2] - 4 * fu)


def build():
    return [frame(f) for f in range(0, LENGTH + 1)]


def hands(pose):
    """(left, right) fist centres of a finished frame, character space"""
    r, p = pose["root"]
    return hand_of("L", r, p, pose["larm"][0]), hand_of("R", r, p, pose["rarm"][0])


if __name__ == "__main__":
    fr = build()
    for f in (0, 8, 15, 20, 24, 26, 28, 31, 35, 45, 54, 60, 66, 74, 77, 83, 100, 118, 124, 126, 131, 143, 159):
        l, r = hands(fr[f])
        print(f, "L (%.2f %.2f %.2f)" % l, "R (%.2f %.2f %.2f)" % r, "body y %.2f" % fr[f]["root"][1][1])
