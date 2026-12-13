# walk_core.py - R6 "confident boss" walk cycle generator (pure Python, math only).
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
    for _round in range(6):
        for _ in range(3):
            t2 = {s: stance_track(s, py_of_u, lambda side, k: lifts[side].get(k, 0.0)) for s in ("R", "L")}
            for s in ("R", "L"):
                for k, (th, ph, low, _) in t2[s].items():
                    lifts[s][k] = lifts[s][k] - low   # push the lowest sole corner exactly onto the ground
        deficit = MARGIN - min(min(v.values()) for v in lifts.values())
        if deficit <= 1e-6:
            break
        # a planted leg would have to stretch: lower the whole body and solve again
        shift -= deficit + 0.001
        py_of_u = (lambda sh: (lambda u: bob_shape(u) + sh))(shift)
        for s in ("R", "L"):
            for k in lifts[s]:
                lifts[s][k] += deficit + 0.001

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
            base = l_to + (l_hs - l_to) * smoothstep(t)        # no overshoot: the leg never stretches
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
