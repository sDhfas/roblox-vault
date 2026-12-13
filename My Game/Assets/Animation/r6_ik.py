# r6_ik.py -- v4 animation core (2026-12-09), written after studying the user's training videos.
# What it adds on top of r6_anim.py (the R6 rig):
#   * IK LEGS: each foot is a planted target (x, lift, z) in HRP space. Every frame the leg is aimed at its foot,
#     twisted with the hips, and the root sinks automatically when the stance gets wider than the legs can reach.
#     => feet stay on the floor while the torso twists, dips and lunges (the #1 lesson from the Blender combo video).
#   * ONE CONTINUOUS SPLINE per combo (cubic Hermite through all keys, Catmull-Rom tangents), so nothing stops dead
#     at a key unless asked ('stop'), and contact keys can arrive fast and halt ('sharp').
#   * OVERLAP: torso first, arms ARM_LAG later, head HEAD_LAG later (torso -> arms -> head, General + Combo 2 videos).
# Poses: root=(pitch X-, yaw Y+ = turn left, roll Z), p=(x right, y up, z back) studs,
#        rf/lf=(x, lift, z) foot bottom in HRP space (floor = lift 0), ra/la=W(fwd, right, up) world dir,
#        head=(pitch, yaw) world.
import math
import bpy
from mathutils import Vector
import r6_anim as A

FPS = 30
ARM_LAG = 0.025
HEAD_LAG = 0.05
LEG_LEN = math.hypot(0.5, 2.0)          # hip pivot -> foot bottom centre (R6 leg is offset 0.5 sideways)
CHANNELS = ("root", "p", "rf", "lf", "ra", "la", "head", "hip")

def W(f, r, u):
    v = Vector((r, u, -f)).normalized()  # roblox vector: x right, y up, -z forward
    return (v.x, v.y, v.z)

def solve_arm(d, Rroot):
    """shortest swing from hanging-down to `d` (no Euler X/Z decomposition -> no 180 deg roll flips between frames)."""
    dl = (Rroot.transposed() @ Vector(d)).normalized()
    q = Vector((0.0, -1.0, 0.0)).rotation_difference(dl)
    return euler_of(q.to_matrix())

def euler_of(M):
    e = M.to_euler('ZYX')                # Rx*Ry*Rz == CFrame.Angles order
    return (math.degrees(e.x), math.degrees(e.y), math.degrees(e.z))

def solve_neck(pitch, yaw, Rroot):
    return euler_of(Rroot.transposed() @ A.R(pitch, yaw, 0))

def hip_pivot(side, Rroot, p):
    return Vector(p) + Rroot @ Vector((side * 1.0, -1.0, 0.0))

def solve_leg(side, foot, Rroot, p, twist):
    """aim the leg so its foot bottom sits on `foot`; returns (upright-relative euler, reach error)."""
    piv = hip_pivot(side, Rroot, p)
    tgt = Vector((foot[0], -3.0 + foot[1], foot[2])) - piv
    if foot[1] < 0.3 and tgt.length < LEG_LEN:
        # a straight R6 leg can't bend: if the floor target is closer than the leg, slide the foot OUT along the floor
        # (same direction, same height) instead of driving the leg through the floor
        flat = Vector((tgt.x, 0.0, tgt.z))
        h = math.sqrt(max(0.0, LEG_LEN ** 2 - tgt.y ** 2))
        flat = flat.normalized() if flat.length > 1e-4 else Vector((0.0, 0.0, 0.0))
        tgt = flat * h + Vector((0.0, tgt.y, 0.0))
    Mt = A.R(0, twist, 0)
    u = Mt @ Vector((-side * 0.5, -2.0, 0.0)).normalized()
    q = u.rotation_difference(tgt.normalized())
    M = q.to_matrix() @ Mt
    return euler_of(M), tgt.length - LEG_LEN

def auto_height(root, p, rf, lf):
    """lower the root just enough that the farther foot is reachable (wide stance = sink)."""
    Rroot = A.R(*root)
    lo, hi = -1.6, 0.0
    def worst(dy):
        pp = (p[0], p[1] + dy, p[2])
        e = 0.0
        for side, f in ((1, rf), (-1, lf)):
            if f[1] > 0.3: continue          # a lifted / kicking foot never drags the body down
            piv = hip_pivot(side, Rroot, pp)
            e = max(e, (Vector((f[0], -3.0 + f[1], f[2])) - piv).length - LEG_LEN)
        return e
    if worst(0.0) <= 0:
        return 0.0
    for _ in range(30):
        mid = (lo + hi) / 2
        if worst(mid) > 0: hi = mid
        else: lo = mid
    return hi

# ---------------------------------------------------------------- spline
def _tangents(ts, vs, modes, tension=0.85):
    n = len(ts); tin = [None] * n; tout = [None] * n
    for i in range(n):
        if i == 0: m = [(b - a) / (ts[1] - ts[0]) for a, b in zip(vs[0], vs[1])] if n > 1 else [0] * len(vs[0])
        elif i == n - 1: m = [(b - a) / (ts[i] - ts[i - 1]) for a, b in zip(vs[i - 1], vs[i])]
        else: m = [(c - a) / (ts[i + 1] - ts[i - 1]) for a, c in zip(vs[i - 1], vs[i + 1])]
        m = [x * tension for x in m]
        mode = modes[i]
        if mode == "stop":
            tin[i] = [0] * len(m); tout[i] = [0] * len(m)
        elif mode == "sharp":   # arrive fast (keep incoming speed), leave from rest
            inc = [(b - a) / (ts[i] - ts[i - 1]) * 1.5 for a, b in zip(vs[i - 1], vs[i])] if i > 0 else m
            tin[i] = inc; tout[i] = [0] * len(m)
        else:
            tin[i] = m; tout[i] = m
    return tin, tout

class Track:
    def __init__(self, keys):
        # keys: [(t, pose(dict with every channel), mode)]
        self.ts = [k[0] for k in keys]
        self.modes = [k[2] for k in keys]
        self.ch = {}
        for c in CHANNELS:
            vs = [tuple(k[1][c]) if isinstance(k[1][c], (tuple, list)) else (k[1][c],) for k in keys]
            self.ch[c] = (vs,) + _tangents(self.ts, vs, self.modes)
    def at(self, c, t):
        ts = self.ts; vs, tin, tout = self.ch[c]
        if t <= ts[0]: return vs[0]
        if t >= ts[-1]: return vs[-1]
        i = 0
        while ts[i + 1] < t: i += 1
        h = ts[i + 1] - ts[i]; u = (t - ts[i]) / h
        h00 = 2*u**3 - 3*u**2 + 1; h10 = u**3 - 2*u**2 + u; h01 = -2*u**3 + 3*u**2; h11 = u**3 - u**2
        return tuple(h00*a + h10*h*ma + h01*b + h11*h*mb for a, ma, b, mb in zip(vs[i], tout[i], vs[i + 1], tin[i + 1]))

def frame_pose(track, t):
    root = track.at("root", t); p = list(track.at("p", t))
    rf = track.at("rf", t); lf = track.at("lf", t); hip = track.at("hip", t)[0]
    p[1] += auto_height(root, p, rf, lf)
    Rroot = A.R(*root)
    out = {"root": (*root, tuple(p))}
    tw = hip * root[1]
    out["rleg"], erf = solve_leg(1, rf, Rroot, p, tw)
    out["lleg"], elf = solve_leg(-1, lf, Rroot, p, tw)
    # overlap: arms and head read the spline a little in the past, but in the CURRENT torso frame
    ra = track.at("ra", max(0, t - ARM_LAG)); la = track.at("la", max(0, t - ARM_LAG))
    out["rarm"] = solve_arm(ra, Rroot); out["larm"] = solve_arm(la, Rroot)
    hd = track.at("head", max(0, t - HEAD_LAG))
    out["neck"] = solve_neck(hd[0], hd[1], Rroot)
    return out, (erf, elf)

def bake(track, t_end, key_rig=True):
    """returns rows (21 numbers: root xyz, p xyz, neck, rarm, larm, rleg, lleg) at 30 fps; keys the Blender rig too."""
    rows = []; n = int(round(t_end * FPS))
    if key_rig: A.clear_anim()
    for f in range(n + 1):
        t = f / FPS
        pose, _ = frame_pose(track, t)
        if key_rig:
            A.key(f, {"root": pose["root"], "neck": pose["neck"], "rarm": pose["rarm"], "larm": pose["larm"],
                      "rleg": pose["rleg"], "lleg": pose["lleg"]}, "lin")
        r = pose["root"]
        row = [r[0], r[1], r[2], r[3][0], r[3][1], r[3][2]]
        for k in ("neck", "rarm", "larm", "rleg", "lleg"): row += list(pose[k])
        rows.append(row)
    if key_rig:
        bpy.context.scene.frame_start = 0; bpy.context.scene.frame_end = n
    return rows
