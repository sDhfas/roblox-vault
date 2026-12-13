# SukunaWalk_R6.py - Sukuna's R6 walk cycle, built and animated in Blender.
# Run it from Blender's Scripting tab (Run Script). It:
#   1. builds a plain R6 mannequin rig (HumanoidRootPart > Torso > Head, Right/Left Arm, Right/Left Leg, R6 joint pivots)
#   2. keys the walk on it (action "SukunaWalk_R6", in place, 36 frames at 30 fps, seamless loop) and walks the
#      rig forward on the grid at the authored speed so you can see the feet stay planted
#   3. saves SukunaWalk_R6.blend next to this script (roblox-vault/My Game/Assets/Animation)
#   4. reads the animation back out of Blender and writes SukunaWalkCycle.lua there too
#      (the game's RigAnimator format), also copied to the clipboard
# Edit the keys in Blender, set EXPORT_ONLY = True (near the bottom) and run again to re-export.
# ---- R6 "confident boss" walk cycle generator (pure Python, math only).
# Runs the same inside Blender and outside it. Produces poses in the game's RigAnimator convention:
#   degrees, CFrame.Angles order (R = Rx * Ry * Rz), Roblox axes (X right, Y up, Z back; forward = -Z).
#   root  = torso relative to the HumanoidRootPart (rotation about the torso centre + position offset p)
#   neck / rarm / larm = relative to the torso
#   rleg / lleg = relative to the UPRIGHT body (RigAnimator undoes the torso rotation for legs) + hip offset p
#              (p is in torso axes; +Y = the leg slides up into the torso = the R6 stand-in for a bending knee)
# Unscaled R6 studs. The cycle is one stride (two steps) starting at RIGHT heel strike.
import math

RAD = math.pi / 180.0
DEG = 180.0 / math.pi

# ------------------------------------------------------------------ tunables
FPS = 30
CYCLE_FRAMES = 36          # one stride (two steps) = 1.2 s at 30 fps: ~100 steps a minute, unhurried
BETA = 0.60                # stance fraction of each foot (slow walks spend longer on the ground)
STRIDE = 2.40              # studs the body travels per stride at the authored speed (feet planted exactly)
HS_ANGLE = 19.0            # leg pitch at heel strike (deg, + = forward)
TOE_OUT = 3.0              # toes turned out (deg)
FOOT_X = 0.58              # planted foot centre line, studs from the midline (rest is 0.5: slightly wide stance)
SWING_LIFT = 0.24          # extra leg lift at mid swing (the R6 "knee bend" that clears the foot)
MARGIN = 0.004             # minimum leg lift while planted (legs never need to grow)

TAU = 2.0 * math.pi


# ------------------------------------------------------------------ small 3D maths (row-major 3x3 tuples)
def rx(a):
    c, s = math.cos(a), math.sin(a)
    return ((1.0, 0.0, 0.0), (0.0, c, -s), (0.0, s, c))


def ry(a):
    c, s = math.cos(a), math.sin(a)
    return ((c, 0.0, s), (0.0, 1.0, 0.0), (-s, 0.0, c))


def rz(a):
    c, s = math.cos(a), math.sin(a)
    return ((c, -s, 0.0), (s, c, 0.0), (0.0, 0.0, 1.0))


def mm(A, B):
    return tuple(tuple(A[i][0] * B[0][j] + A[i][1] * B[1][j] + A[i][2] * B[2][j] for j in range(3)) for i in range(3))


def mv(A, v):
    return (A[0][0] * v[0] + A[0][1] * v[1] + A[0][2] * v[2],
            A[1][0] * v[0] + A[1][1] * v[1] + A[1][2] * v[2],
            A[2][0] * v[0] + A[2][1] * v[1] + A[2][2] * v[2])


def tr(A):
    return tuple(tuple(A[j][i] for j in range(3)) for i in range(3))


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def scl(a, k):
    return (a[0] * k, a[1] * k, a[2] * k)


def euler(xd, yd, zd):
    """CFrame.Angles(x, y, z) in degrees -> matrix (Rx * Ry * Rz)."""
    return mm(mm(rx(xd * RAD), ry(yd * RAD)), rz(zd * RAD))


def to_euler(R):
    """inverse of euler(): Roblox ToEulerAnglesXYZ, degrees."""
    b = math.asin(max(-1.0, min(1.0, R[0][2])))
    a = math.atan2(-R[1][2], R[2][2])
    c = math.atan2(-R[0][1], R[0][0])
    return (a * DEG, b * DEG, c * DEG)


def smoothstep(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


def hermite(p0, m0, p1, m1, t):
    t2, t3 = t * t, t * t * t
    return (2 * t3 - 3 * t2 + 1) * p0 + (t3 - 2 * t2 + t) * m0 + (-2 * t3 + 3 * t2) * p1 + (t3 - t2) * m1


# ------------------------------------------------------------------ R6 geometry (unscaled studs)
HRP_Y = 3.0                                   # HumanoidRootPart centre above the ground
NECK = (0.0, 1.0, 0.0)                        # torso-local joint pivots
SHOULDER = {"R": (1.0, 0.5, 0.0), "L": (-1.0, 0.5, 0.0)}
ARM_CENTRE = {"R": (0.5, -0.5, 0.0), "L": (-0.5, -0.5, 0.0)}   # arm centre from its pivot (arm local)
HIP = {"R": (1.0, -1.0, 0.0), "L": (-1.0, -1.0, 0.0)}
LEG_CENTRE = {"R": (-0.5, -1.0, 0.0), "L": (0.5, -1.0, 0.0)}   # leg centre from its pivot (leg local)
SOLE_X = {"R": -0.5, "L": 0.5}                # sole centre line from the pivot (leg local)
SIDE_SIGN = {"R": 1.0, "L": -1.0}


def heel(side):
    return (SOLE_X[side], -2.0, 0.5)          # +Z = back edge of the sole


def toe(side):
    return (SOLE_X[side], -2.0, -0.5)


def sole_corners(side):
    x0 = SOLE_X[side] - 0.5
    return [(x0 + dx, -2.0, z) for dx in (0.0, 1.0) for z in (-0.5, 0.5)]


# ------------------------------------------------------------------ upper body (closed form, periodic in u)
# u = 0 is RIGHT heel strike, u = 0.5 LEFT heel strike. All small asymmetries are deliberate.
LEAN = 3.0       # torso tipped back (chest up, hips leading)
CHIN = 4.0       # head tipped back on top of the lean: ~7 degrees of chin overall
HEAD_TILT = 2.4  # head cocked slightly to his left


def torso_pose(u):
    w = TAU * u
    pitch = LEAN - 0.45 * math.cos(2 * TAU * (u - 0.07))      # dips forward a touch as each foot takes weight
    yaw = -4.8 * math.cos(TAU * (u - 0.03)) - 0.4             # shoulders counter-rotate against the hips
    roll = -1.9 * math.sin(TAU * (u - 0.02)) - 0.2            # leans over the planted leg (shoulder sway)
    px = 0.06 * math.sin(w)                                   # weight shifts over the planted foot
    return (pitch, yaw, roll), (px, 0.0, 0.0)


def bob_shape(u):
    """vertical body motion: lowest just after each heel strike, highest at mid stance (unshifted)."""
    return -0.025 * (1.0 - math.cos(2 * TAU * (u - 0.30)))


def neck_pose(u):
    pitch = CHIN + 0.36 * math.cos(2 * TAU * (u - 0.10))      # cancels most of the torso nod: steady head
    yaw = 4.1 * math.cos(TAU * (u - 0.07)) + 0.6              # cancels most of the shoulder turn, a beat late
    roll = HEAD_TILT + 1.5 * math.sin(TAU * (u - 0.06))       # cancels most of the sway, keeps the tilt
    return (pitch, yaw, roll)


def arm_pose(side, u):
    if side == "R":   # right arm swings back while the right leg is forward; bigger swing, slightly earlier
        lag = 0.05
        x = -4.0 - 14.0 * math.cos(TAU * (u - lag)) - 1.2 * math.sin(2 * TAU * (u - lag))
        z = 5.0 + 1.3 * math.cos(TAU * (u - lag))
        return (x, 0.0, z)
    lag = 0.065       # left arm: smaller and lazier
    x = -4.0 + 12.5 * math.cos(TAU * (u - lag)) + 1.0 * math.sin(2 * TAU * (u - lag))
    z = -(5.5 + 1.2 * math.cos(TAU * (u - lag - 0.5)))
    return (x, 0.0, z)


# ------------------------------------------------------------------ forward kinematics (Roblox frame, in place)
def torso_frame(rot, pos):
    R = euler(*rot)
    P = (pos[0], HRP_Y + pos[1], pos[2])
    return R, P


def hip_pivot(side, R, P, lift):
    h = HIP[side]
    return add(P, mv(R, (h[0], h[1] + lift, h[2])))


def leg_point(side, R, P, lift, legrot, local):
    piv = hip_pivot(side, R, P, lift)
    return add(piv, mv(euler(*legrot), local))


# ------------------------------------------------------------------ planted-foot solver
def _solve_xz(side, R, P, lift, psi, target, local, th, ph):
    """find leg pitch th / roll ph so the sole point `local` sits at target (x, z)."""
    for _ in range(40):
        p = leg_point(side, R, P, lift, (th, psi, ph), local)
        fx, fz = p[0] - target[0], p[2] - target[1]
        if abs(fx) + abs(fz) < 1e-10:
            break
        h = 1e-3
        pa = leg_point(side, R, P, lift, (th + h, psi, ph), local)
        pb = leg_point(side, R, P, lift, (th, psi, ph + h), local)
        a11, a12 = (pa[0] - p[0]) / h, (pb[0] - p[0]) / h
        a21, a22 = (pa[2] - p[2]) / h, (pb[2] - p[2]) / h
        det = a11 * a22 - a12 * a21
        if abs(det) < 1e-12:
            break
        dth = (fx * a22 - fz * a12) / det
        dph = (a11 * fz - a21 * fx) / det
        th -= dth
        ph -= dph
    return th, ph


def _lowest(side, R, P, lift, legrot):
    return min(leg_point(side, R, P, lift, legrot, c)[1] for c in sole_corners(side))


def _upper(u):
    trot, tpos = torso_pose(u)
    return trot, tpos


def build(n=CYCLE_FRAMES, oversample=12):
    """returns a list of n frames (u = k/n). Each frame is a dict of joint -> ((rx,ry,rz), (px,py,pz))."""
    N = n * oversample
    us = [k / N for k in range(N)]
    psi = {"R": -TOE_OUT, "L": TOE_OUT}
    start = {"R": 0.0, "L": 0.5}

    # ---- pass 1: stance solution with the body at bob = 0, to learn how high each planted leg can hold the hips
    def stance_track(side, py_of_u, lift_of_u):
        """solve the planted leg over its stance. returns dict k -> (th, ph, lowest_y)."""
        out = {}
        k0 = int(round(start[side] * N))
        ks = int(round(BETA * N))
        # heel strike: pitch fixed, roll chosen so the heel lands on the foot line
        u0 = start[side] % 1.0
        trot, tpos = _upper(u0)
        R, P = torso_frame(trot, (tpos[0], py_of_u(u0), tpos[2]))
        lift0 = lift_of_u(side, k0 % N)
        ph = 0.0
        for _ in range(30):
            p = leg_point(side, R, P, lift0, (HS_ANGLE, psi[side], ph), heel(side))
            err = p[0] - SIDE_SIGN[side] * FOOT_X
            p2 = leg_point(side, R, P, lift0, (HS_ANGLE, psi[side], ph + 1e-3), heel(side))
            d = (p2[0] - p[0]) / 1e-3
            ph -= err / d
        hs = leg_point(side, R, P, lift0, (HS_ANGLE, psi[side], ph), heel(side))
        anchor = (hs[0], hs[2])           # planted heel (x, z) at heel strike, in the body frame
        contact, anchor_u = heel(side), u0
        th = HS_ANGLE
        for j in range(ks + 1):
            k = (k0 + j) % N
            u = (start[side] + j / N)
            uu = u % 1.0
            trot, tpos = _upper(uu)
            R, P = torso_frame(trot, (tpos[0], py_of_u(uu), tpos[2]))
            lift = lift_of_u(side, k)
            target = (anchor[0], anchor[1] + STRIDE * (u - anchor_u))   # the ground slides back under the body
            th2, ph2 = _solve_xz(side, R, P, lift, psi[side], target, contact, th, ph)
            if contact == heel(side) and th2 < 0.0:
                # sole is flat: the toe edge takes the weight. Find the exact moment and plant the toe there.
                lo, hi = u - 1.0 / N, u
                for _ in range(40):
                    mid = 0.5 * (lo + hi)
                    mu = mid % 1.0
                    trm, tpm = _upper(mu)
                    Rm, Pm = torso_frame(trm, (tpm[0], py_of_u(mu), tpm[2]))
                    tgt = (anchor[0], anchor[1] + STRIDE * (mid - anchor_u))
                    tm, pm = _solve_xz(side, Rm, Pm, lift, psi[side], tgt, contact, th, ph)
                    if tm > 0.0:
                        lo = mid
                    else:
                        hi = mid
                mu = hi % 1.0
                trm, tpm = _upper(mu)
                Rm, Pm = torso_frame(trm, (tpm[0], py_of_u(mu), tpm[2]))
                tgt = (anchor[0], anchor[1] + STRIDE * (hi - anchor_u))
                tm, pm = _solve_xz(side, Rm, Pm, lift, psi[side], tgt, contact, th, ph)
                tp = leg_point(side, Rm, Pm, lift, (tm, psi[side], pm), toe(side))
                anchor, anchor_u, contact = (tp[0], tp[2]), hi, toe(side)
                target = (anchor[0], anchor[1] + STRIDE * (u - anchor_u))
                th2, ph2 = _solve_xz(side, R, P, lift, psi[side], target, contact, tm, pm)
            th, ph = th2, ph2
            out[k] = (th, ph, _lowest(side, R, P, lift, (th, psi[side], ph)), contact == heel(side))
        return out

    zero_py = lambda u: 0.0
    zero_lift = lambda side, k: 0.0
    t1 = {s: stance_track(s, zero_py, zero_lift) for s in ("R", "L")}

    # ---- choose the body bob: natural shape, pushed down until every planted leg reaches the ground
    # with lift >= MARGIN (lift = how far the leg slides up into the torso = how much the "knee" bends)
    shift = math.inf
    for s in ("R", "L"):
        for k, (th, ph, low, _) in t1[s].items():
            u = us[k]
            # with bob b the leg needs lift = -(low + b) to touch; we want lift >= MARGIN
            shift = min(shift, -low - bob_shape(u) - MARGIN)
    py_of_u = lambda u: bob_shape(u) + shift

    # ---- pass 2..3: re-solve with the final body height + lifts (lift tilts with the torso, so iterate)
    lifts = {s: {} for s in ("R", "L")}
    for s in ("R", "L"):
        for k, (th, ph, low, _) in t1[s].items():
            lifts[s][k] = max(MARGIN, -(low + py_of_u(us[k]) - 0.0))
    for _ in range(3):
        t2 = {s: stance_track(s, py_of_u, lambda side, k: lifts[side].get(k, 0.0)) for s in ("R", "L")}
        for s in ("R", "L"):
            for k, (th, ph, low, _) in t2[s].items():
                lifts[s][k] = lifts[s][k] - low   # push the lowest sole corner exactly onto the ground

    # ---- swing: Hermite curves from toe-off to the next heel strike, velocities matched at both ends
    legs = {s: [None] * N for s in ("R", "L")}
    for s in ("R", "L"):
        st = t2[s]
        for k, (th, ph, low, onheel) in st.items():
            legs[s][k] = (th, ph, lifts[s][k], "stance")
        k0 = int(round(start[s] * N)) % N
        ks = int(round(BETA * N))
        kto = (k0 + ks) % N
        kpre = (k0 + ks - 1) % N
        knext = k0
        kn1 = (k0 + 1) % N
        th_to, ph_to, l_to = st[kto][0], st[kto][1], lifts[s][kto]
        th_hs, ph_hs, l_hs = st[knext][0], st[knext][1], lifts[s][knext]
        d = 1.0 / N
        dth_to = (st[kto][0] - st[kpre][0]) / d
        dph_to = (st[kto][1] - st[kpre][1]) / d
        dl_to = (lifts[s][kto] - lifts[s][kpre]) / d
        dth_hs = (st[kn1][0] - st[knext][0]) / d
        dph_hs = (st[kn1][1] - st[knext][1]) / d
        dl_hs = (lifts[s][kn1] - lifts[s][knext]) / d
        span = 1.0 - BETA
        nsw = N - ks
        for j in range(1, nsw):
            k = (kto + j) % N
            t = j / nsw
            th = hermite(th_to, dth_to * span, th_hs, dth_hs * span, t)
            ph = hermite(ph_to, dph_to * span, ph_hs, dph_hs * span, t)
            base = hermite(l_to, dl_to * span, l_hs, dl_hs * span, t)
            bump = SWING_LIFT * math.sin(math.pi * t ** 0.8) ** 2
            legs[s][k] = (th, ph, base + bump, "swing")

    # ---- assemble frames
    frames = []
    for i in range(n):
        k = i * oversample
        u = us[k]
        trot, tpos = _upper(u)
        f = {
            "root": (trot, (tpos[0], py_of_u(u), tpos[2])),
            "neck": (neck_pose(u), (0.0, 0.0, 0.0)),
            "rarm": (arm_pose("R", u), (0.0, 0.0, 0.0)),
            "larm": (arm_pose("L", u), (0.0, 0.0, 0.0)),
        }
        for s, key in (("R", "rleg"), ("L", "lleg")):
            th, ph, lift, phase = legs[s][k]
            f[key] = ((th, psi[s], ph), (0.0, lift, 0.0))
        frames.append(f)
    info = {"shift": shift, "stride": STRIDE, "speed": STRIDE * FPS / CYCLE_FRAMES}
    return frames, info


# ------------------------------------------------------------------ FK of a whole pose (for checks / previews)
def pose_parts(f):
    """world transforms (Roblox frame, in place) of each R6 part: name -> (R, centre)."""
    trot, tpos = f["root"]
    R, P = torso_frame(trot, tpos)
    parts = {"Torso": (R, P)}
    nr = mm(R, euler(*f["neck"][0]))
    npiv = add(P, mv(R, NECK))
    parts["Head"] = (nr, add(npiv, mv(nr, (0.0, 0.5, 0.0))))
    for s, key, name in (("R", "rarm", "Right Arm"), ("L", "larm", "Left Arm")):
        ar = mm(R, euler(*f[key][0]))
        piv = add(P, mv(R, SHOULDER[s]))
        parts[name] = (ar, add(piv, mv(ar, ARM_CENTRE[s])))
    for s, key, name in (("R", "rleg", "Right Leg"), ("L", "lleg", "Left Leg")):
        lr = euler(*f[key][0])
        piv = hip_pivot(s, R, P, f[key][1][1])
        parts[name] = (lr, add(piv, mv(lr, LEG_CENTRE[s])))
    return parts


PART_SIZE = {"Torso": (2.0, 2.0, 1.0), "Head": (1.2, 1.2, 1.2), "Right Arm": (1.0, 2.0, 1.0),
             "Left Arm": (1.0, 2.0, 1.0), "Right Leg": (1.0, 2.0, 1.0), "Left Leg": (1.0, 2.0, 1.0)}


def corners(R, C, size):
    hx, hy, hz = size[0] / 2, size[1] / 2, size[2] / 2
    return [add(C, mv(R, (sx * hx, sy * hy, sz * hz))) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]


def luau_rows(frames):
    """rows in the BlenderSukuna column layout: root r(3) p(3), neck r, rarm r, larm r, rleg r, lleg r, rleg p, lleg p."""
    rows = []
    for f in frames:
        v = list(f["root"][0]) + list(f["root"][1]) + list(f["neck"][0]) + list(f["rarm"][0]) + list(f["larm"][0])
        v += list(f["rleg"][0]) + list(f["lleg"][0]) + list(f["rleg"][1]) + list(f["lleg"][1])
        rows.append(v)
    return rows


# =====================================================================================================================
# BLENDER SIDE. Everything above is plain maths; everything below needs Blender (bpy / mathutils).
# =====================================================================================================================
EXPORT_ONLY = False   # True: don't rebuild, just re-export the Luau cycle from the (edited) action in this file

import os
import datetime

OUT_DIR = os.path.join(os.path.expanduser("~"), "roblox-vault", "My Game", "Assets", "Animation")
BLEND_PATH = os.path.join(OUT_DIR, "SukunaWalk_R6.blend")
LUA_PATH = os.path.join(OUT_DIR, "SukunaWalkCycle.lua")
SCENE_NAME = "SukunaWalk_R6"
ARM_NAME = "SukunaWalk_R6_Rig"
ACTION_NAME = "SukunaWalk_R6"
PATH_NAME = "SukunaWalk_RootMotion"
GAME_STRIDE = 10.0    # in-game studs per stride (x character scale); see the Luau header

# Roblox (x right, y up, z back) <-> Blender (character faces -Y, his right is -X, Z up). The map is its own inverse.
MM = ((-1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, 1.0, 0.0))


def r2b_vec(v):
    return (-v[0], v[2], v[1])


b2r_vec = r2b_vec


def r2b_rot(R):
    return mm(mm(MM, R), MM)


b2r_rot = r2b_rot

BONES = [  # name, parent, rest pivot (Roblox, in place), tail direction (Roblox)
    ("HumanoidRootPart", None, (0.0, 3.0, 0.0), (0.0, 1.0, 0.0)),
    ("Torso", "HumanoidRootPart", (0.0, 3.0, 0.0), (0.0, 1.0, 0.0)),
    ("Head", "Torso", (0.0, 4.0, 0.0), (0.0, 1.0, 0.0)),
    ("Right Arm", "Torso", (1.0, 3.5, 0.0), (0.0, -2.0, 0.0)),
    ("Left Arm", "Torso", (-1.0, 3.5, 0.0), (0.0, -2.0, 0.0)),
    ("Right Leg", "Torso", (1.0, 2.0, 0.0), (0.0, -2.0, 0.0)),
    ("Left Leg", "Torso", (-1.0, 2.0, 0.0), (0.0, -2.0, 0.0)),
]
PARTS = [  # mesh name, bone, rest centre (Roblox), size (Roblox x, y, z), colour
    ("R6_Torso", "Torso", (0.0, 3.0, 0.0), (2.0, 2.0, 1.0), (0.46, 0.48, 0.52)),
    ("R6_Head", "Head", (0.0, 4.5, 0.0), (1.2, 1.2, 1.2), (0.70, 0.70, 0.72)),
    ("R6_RightArm", "Right Arm", (1.5, 3.0, 0.0), (1.0, 2.0, 1.0), (0.58, 0.58, 0.61)),
    ("R6_LeftArm", "Left Arm", (-1.5, 3.0, 0.0), (1.0, 2.0, 1.0), (0.58, 0.58, 0.61)),
    ("R6_RightLeg", "Right Leg", (0.5, 1.0, 0.0), (1.0, 2.0, 1.0), (0.30, 0.31, 0.34)),
    ("R6_LeftLeg", "Left Leg", (-0.5, 1.0, 0.0), (1.0, 2.0, 1.0), (0.30, 0.31, 0.34)),
    ("R6_FaceMark", "Head", (0.0, 4.55, -0.61), (0.5, 0.25, 0.04), (0.12, 0.12, 0.14)),  # shows which way he faces
]


def part_frames(f):
    """bone name -> (part rotation, joint pivot), Roblox frame, in place."""
    trot, tpos = f["root"]
    R, P = torso_frame(trot, tpos)
    out = {"HumanoidRootPart": (euler(0, 0, 0), (0.0, HRP_Y, 0.0)), "Torso": (R, P)}
    out["Head"] = (mm(R, euler(*f["neck"][0])), add(P, mv(R, NECK)))
    out["Right Arm"] = (mm(R, euler(*f["rarm"][0])), add(P, mv(R, SHOULDER["R"])))
    out["Left Arm"] = (mm(R, euler(*f["larm"][0])), add(P, mv(R, SHOULDER["L"])))
    out["Right Leg"] = (euler(*f["rleg"][0]), add(P, mv(R, add(HIP["R"], f["rleg"][1]))))
    out["Left Leg"] = (euler(*f["lleg"][0]), add(P, mv(R, add(HIP["L"], f["lleg"][1]))))
    return out


def joints_from_parts(parts_b):
    """inverse of part_frames, from BLENDER-space part rotations / pivots. -> RigAnimator joint values."""
    Rt = b2r_rot(parts_b["Torso"][0])
    Pt = b2r_vec(parts_b["Torso"][1])
    Rti = tr(Rt)
    j = {"root": (to_euler(Rt), (Pt[0], Pt[1] - HRP_Y, Pt[2]))}
    j["neck"] = (to_euler(mm(Rti, b2r_rot(parts_b["Head"][0]))), (0.0, 0.0, 0.0))
    j["rarm"] = (to_euler(mm(Rti, b2r_rot(parts_b["Right Arm"][0]))), (0.0, 0.0, 0.0))
    j["larm"] = (to_euler(mm(Rti, b2r_rot(parts_b["Left Arm"][0]))), (0.0, 0.0, 0.0))
    for side, key, name in (("R", "rleg", "Right Leg"), ("L", "lleg", "Left Leg")):
        Rl = b2r_rot(parts_b[name][0])
        piv = b2r_vec(parts_b[name][1])
        p = sub(mv(Rti, sub(piv, Pt)), HIP[side])
        j[key] = (to_euler(Rl), p)
    return j


def luau_module(frames_j, source):
    rows = luau_rows(frames_j)
    body = ",\n".join("\t{" + ",".join(("%.5f" % x).rstrip("0").rstrip(".") if abs(x) >= 5e-6 else "0" for x in r) + "}" for r in rows)
    speed = STRIDE * FPS / CYCLE_FRAMES
    return """-- ReplicatedStorage/Shared/SukunaWalkCycle (ModuleScript)
-- Blender: %(blend)s (script SukunaWalk_R6.py), exported %(when)s from %(source)s.
-- Sukuna's R6 walk: one stride (two steps) from RIGHT heel strike, %(n)d samples, seamless loop.
-- Columns (same layout as BlenderSukuna): root r(3) p(3), neck r, rarm r, larm r, rleg r, lleg r, rleg p, lleg p.
-- Degrees / unscaled studs in RigAnimator space: X pitch, Y twist (+ left), Z roll; legs relative to the upright body;
-- leg p = hip offset in torso axes (+Y = the leg slides up into the torso: the R6 stand-in for a bending knee).
-- Authored: %(stride).2f studs per stride at %(cps).3f strides/s = %(speed).2f studs/s x character scale. At that
-- speed the feet are exactly planted (heel strike -> flat -> toe off, no sliding, no ground clipping).
-- In game the stride is driven by distance walked: GameStride studs (x scale) per stride.
local frames = {
%(body)s,
}

local Cycle = {
	Frames = %(n)d,
	FPS = %(fps)d,
	Stride = %(stride).4f, -- studs per stride where the feet are exactly planted (x character scale)
	GameStride = %(gstride).2f, -- studs per stride in game (x character scale); smaller = quicker steps, less sliding
}
Cycle.frames = frames

local V3 = Vector3.new
local ZERO = Vector3.zero

-- Catmull-Rom through the samples (wraps: the cycle is seamless)
local function cr(a, b, c, d, t)
	local t2, t3 = t * t, t * t * t
	return 0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t2 + (-a + 3 * b - 3 * c + d) * t3)
end

-- pose at cycle position u (0..1, 0 = right heel strike) for a character of the given scale
function Cycle.Sample(u, scale)
	local n = #frames
	local x = (u %% 1) * n
	local i = math.floor(x)
	local t = x - i
	local f0, f1 = frames[(i - 1) %% n + 1], frames[i %% n + 1]
	local f2, f3 = frames[(i + 1) %% n + 1], frames[(i + 2) %% n + 1]
	local function c(j)
		return cr(f0[j], f1[j], f2[j], f3[j], t)
	end
	scale = scale or 1
	return {
		root = { r = V3(c(1), c(2), c(3)), p = V3(c(4), c(5), c(6)) * scale },
		neck = { r = V3(c(7), c(8), c(9)), p = ZERO },
		rarm = { r = V3(c(10), c(11), c(12)), p = ZERO },
		larm = { r = V3(c(13), c(14), c(15)), p = ZERO },
		rleg = { r = V3(c(16), c(17), c(18)), p = V3(c(22), c(23), c(24)) * scale },
		lleg = { r = V3(c(19), c(20), c(21)), p = V3(c(25), c(26), c(27)) * scale },
	}
end

return Cycle
""" % {"blend": os.path.basename(BLEND_PATH), "when": datetime.date.today().isoformat(), "source": source,
       "n": len(rows), "body": body, "stride": STRIDE, "cps": FPS / CYCLE_FRAMES, "speed": speed,
       "fps": FPS, "gstride": GAME_STRIDE}


def run_blender():
    import bpy
    from mathutils import Matrix

    def M4(R, t):
        return Matrix(((R[0][0], R[0][1], R[0][2], t[0]), (R[1][0], R[1][1], R[1][2], t[1]),
                       (R[2][0], R[2][1], R[2][2], t[2]), (0.0, 0.0, 0.0, 1.0)))

    def T3(m):
        return tuple(tuple(float(m[i][j]) for j in range(3)) for i in range(3))

    def action_fcurves(action):
        try:
            return list(action.fcurves)
        except Exception:
            pass
        out = []
        for layer in getattr(action, "layers", []):
            for strip in layer.strips:
                for cb in getattr(strip, "channelbags", []):
                    out.extend(cb.fcurves)
        return out

    def make_cyclic(obj, mode="REPEAT"):
        ad = obj.animation_data
        if not ad or not ad.action:
            return
        for fc in action_fcurves(ad.action):
            for m in list(fc.modifiers):
                fc.modifiers.remove(m)
            mod = fc.modifiers.new(type="CYCLES")
            mod.mode_before = mode
            mod.mode_after = mode

    def remove_old(scene):
        for name in (ARM_NAME, PATH_NAME, "WalkCam", "WalkCamAim", "WalkKeyLight", "Ground") + tuple(p[0] for p in PARTS):
            ob = bpy.data.objects.get(name)
            if ob:
                bpy.data.objects.remove(ob, do_unlink=True)
        for name in (ACTION_NAME, PATH_NAME + "_Action"):
            ac = bpy.data.actions.get(name)
            if ac:
                bpy.data.actions.remove(ac)
        a = bpy.data.armatures.get(ARM_NAME)
        if a:
            bpy.data.armatures.remove(a)
        for name, *_ in PARTS:
            me = bpy.data.meshes.get(name)
            if me:
                bpy.data.meshes.remove(me)

    # --------------------------------------------------------------- scene (the current one; our objects get a collection)
    scene = bpy.context.scene
    if EXPORT_ONLY:
        if bpy.data.objects.get(ARM_NAME) is None:
            raise RuntimeError("EXPORT_ONLY: build the rig first (set EXPORT_ONLY = False)")
    else:
        remove_old(scene)
        cube = bpy.data.objects.get("Cube")       # Blender's startup cube would sit inside the rig
        if cube and cube.type == "MESH" and len(cube.data.vertices) == 8:
            bpy.data.objects.remove(cube, do_unlink=True)
    coll = bpy.data.collections.get(SCENE_NAME)
    if coll is None:
        coll = bpy.data.collections.new(SCENE_NAME)
    if coll.name not in scene.collection.children:
        scene.collection.children.link(coll)
    scene.render.fps = FPS
    scene.frame_start = 1
    scene.frame_end = CYCLE_FRAMES
    scene.frame_set(1)

    if not EXPORT_ONLY:
        frames, info = build(n=CYCLE_FRAMES)

        # root-motion carrier: walks the rig forward at the authored speed so the planted feet stay put on the grid
        path = bpy.data.objects.new(PATH_NAME, None)
        path.empty_display_type = "ARROWS"
        path.empty_display_size = 0.6
        coll.objects.link(path)

        # armature
        arm_data = bpy.data.armatures.new(ARM_NAME)
        arm = bpy.data.objects.new(ARM_NAME, arm_data)
        coll.objects.link(arm)
        arm.parent = path
        arm_data.display_type = "STICK"
        arm.show_in_front = True
        bpy.context.view_layer.objects.active = arm
        for ob in bpy.context.view_layer.objects:
            ob.select_set(ob == arm)
        bpy.ops.object.mode_set(mode="EDIT")
        for name, parent, piv, tail in BONES:
            eb = arm_data.edit_bones.new(name)
            eb.head = r2b_vec(piv)
            eb.tail = r2b_vec(add(piv, tail))
            eb.roll = 0.0
            if parent:
                eb.parent = arm_data.edit_bones[parent]
                eb.use_connect = False
        bpy.ops.object.mode_set(mode="OBJECT")

        # R6 block meshes, each parented to its bone
        bpy.context.view_layer.update()
        for name, bone, centre, size, col in PARTS:
            hx, hy, hz = size[0] / 2, size[2] / 2, size[1] / 2      # Blender x, y(depth), z(height)
            verts = [(sx * hx, sy * hy, sz * hz) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
            faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
            me = bpy.data.meshes.new(name)
            me.from_pydata(verts, [], faces)
            me.update()
            ob = bpy.data.objects.new(name, me)
            coll.objects.link(ob)
            mat = bpy.data.materials.get(name + "_Mat") or bpy.data.materials.new(name + "_Mat")
            mat.diffuse_color = (col[0], col[1], col[2], 1.0)
            ob.data.materials.append(mat)
            if name == "R6_Head":
                bev = ob.modifiers.new("Rounded", "BEVEL")
                bev.width = 0.18
                bev.segments = 3
            ob.parent = arm
            ob.parent_type = "BONE"
            ob.parent_bone = bone
            bpy.context.view_layer.update()
            ob.matrix_world = arm.matrix_world @ M4(euler(0, 0, 0), r2b_vec(centre))

        # ground + camera + lights
        gme = bpy.data.meshes.get("Ground") or bpy.data.meshes.new("Ground")
        gme.clear_geometry()
        gme.from_pydata([(-20, 12, 0), (20, 12, 0), (20, -60, 0), (-20, -60, 0)], [], [(0, 1, 2, 3)])
        gme.update()
        ground = bpy.data.objects.new("Ground", gme)
        coll.objects.link(ground)
        gm = bpy.data.materials.get("Ground_Mat") or bpy.data.materials.new("Ground_Mat")
        gm.diffuse_color = (0.80, 0.80, 0.78, 1.0)
        if not gme.materials:
            gme.materials.append(gm)
        cam_data = bpy.data.cameras.new("WalkCam")
        cam_data.lens = 50
        cam = bpy.data.objects.new("WalkCam", cam_data)
        coll.objects.link(cam)
        cam.parent = path   # rides along: the ground slides past, the feet stay planted on it
        cam.location = (-13.0, -9.0, 4.2)
        con = cam.constraints.new("TRACK_TO")
        con.target = path
        con.track_axis = "TRACK_NEGATIVE_Z"
        con.up_axis = "UP_Y"
        scene.camera = cam
        aim = bpy.data.objects.new("WalkCamAim", None)
        coll.objects.link(aim)
        aim.parent = path
        aim.location = (0.0, 0.0, 2.6)
        con.target = aim
        key = bpy.data.lights.new("WalkKeyLight", "SUN")
        key.energy = 3.0
        kl = bpy.data.objects.new("WalkKeyLight", key)
        coll.objects.link(kl)
        kl.rotation_euler = (0.9, 0.2, -0.6)

        # --------------------------------------------------------------- keyframes (every frame: exact planted feet)
        bones = arm.data.bones
        rest = {b.name: b.matrix_local.copy() for b in bones}
        restR = {n: m.to_3x3().to_4x4() for n, m in rest.items()}
        arm.animation_data_create()
        action = bpy.data.actions.new(ACTION_NAME)
        action.use_fake_user = True
        arm.animation_data.action = action
        prev = {}
        for pb in arm.pose.bones:
            pb.rotation_mode = "XYZ"
        for fi in range(CYCLE_FRAMES + 1):            # last key repeats the first: seamless Bezier wrap
            f = frames[fi % CYCLE_FRAMES]
            pf = part_frames(f)
            pose_m = {}
            for name, (R, piv) in pf.items():
                pose_m[name] = M4(r2b_rot(R), r2b_vec(piv)) @ restR[name]
            for name, parent, _, _ in BONES:
                pb = arm.pose.bones[name]
                if parent is None:
                    basis = rest[name].inverted() @ pose_m[name]
                else:
                    basis = rest[name].inverted() @ rest[parent] @ pose_m[parent].inverted() @ pose_m[name]
                pb.location = basis.to_translation()
                e = basis.to_euler("XYZ", prev[name]) if name in prev else basis.to_euler("XYZ")
                prev[name] = e
                pb.rotation_euler = e
                pb.keyframe_insert("location", frame=fi + 1, group=name)
                pb.keyframe_insert("rotation_euler", frame=fi + 1, group=name)
        make_cyclic(arm, "REPEAT")

        # root motion: STRIDE studs forward (-Y) per cycle, linear, repeating with offset
        path.animation_data_create()
        pa = bpy.data.actions.new(PATH_NAME + "_Action")
        path.animation_data.action = pa
        path.location = (0.0, 0.0, 0.0)
        path.keyframe_insert("location", frame=1)
        path.location = (0.0, -STRIDE, 0.0)
        path.keyframe_insert("location", frame=CYCLE_FRAMES + 1)
        for fc in action_fcurves(pa):
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"
        make_cyclic(path, "REPEAT_OFFSET")
        path.location = (0.0, 0.0, 0.0)

        # viewports: look through the walking camera, solid shading with material colours
        for window in bpy.context.window_manager.windows:
            for area in window.screen.areas:
                if area.type == "VIEW_3D":
                    sp = area.spaces.active
                    sp.region_3d.view_perspective = "CAMERA"
                    sp.shading.type = "SOLID"
                    sp.shading.color_type = "MATERIAL"
                    sp.overlay.show_floor = True

    # --------------------------------------------------------------- export: read the animation BACK out of Blender
    arm = bpy.data.objects[ARM_NAME]
    rest = {b.name: b.matrix_local.copy() for b in arm.data.bones}
    restRi = {n: m.to_3x3().inverted() for n, m in rest.items()}
    out = []
    for fi in range(CYCLE_FRAMES):
        scene.frame_set(fi + 1)
        parts_b = {}
        for name, _, _, _ in BONES:
            pm = arm.pose.bones[name].matrix          # armature space (in place: the root motion is on the parent)
            parts_b[name] = (T3(pm.to_3x3() @ restRi[name]), tuple(pm.to_translation()))
        out.append(joints_from_parts(parts_b))
    scene.frame_set(1)
    text = luau_module(out, "the '%s' action" % ACTION_NAME)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(LUA_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    bpy.context.window_manager.clipboard = text
    bpy.ops.wm.save_as_mainfile(filepath=BLEND_PATH)
    msg = "SukunaWalk_R6: %d frames exported to %s (copied to the clipboard); blend: %s" % (
        len(out), LUA_PATH, bpy.data.filepath)
    print(msg)
    readme = bpy.data.texts.get("SukunaWalk_README") or bpy.data.texts.new("SukunaWalk_README")
    readme.clear()
    readme.write(msg + "\n\nPlay (Space) to see the walk. The rig is R6: HumanoidRootPart > Torso > Head, arms, legs.\n"
                 "Action '%s' is in place; '%s' only carries the root motion for the preview.\n"
                 "To re-export after editing keys: set EXPORT_ONLY = True at the top of SukunaWalk_R6.py and run it.\n"
                 % (ACTION_NAME, PATH_NAME))
    return msg


if __name__ == "__main__":
    run_blender()
