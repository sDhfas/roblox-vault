# combos5.py -- Todo + Yuki M1s v5 (2026-12-09), after the user's "rubber band" lesson:
#   "you start down, tilt the hand pull back whilst the body follows ... once in the loaded position (as far back as it
#    will go) you let go of all that tension and release it forward like a cannon with the body following suit.
#    the other hand should look like momentum for the punch."
# So every punch is: arm starts DOWN -> tilts back -> PULLS BACK (arm leads, torso coils after it, weight rocks back)
#   -> loaded (a short creep = tension) -> CANNON release straight at the target in the sagittal plane (no side swing)
#   with the body following -> overshoot -> settle. The other hand is the counterweight: it comes forward while the
#   punch loads and YANKS back to the hip as the punch fires.
# Arms LEAD the torso here (ARM_LAG < 0), the head trails.
# Yuki's finisher: spin, DROP and PLANT both hands on the floor (body ~horizontal), mule-kick straight back into the
# target, push up off the hands and finish the spin to face front.
import math
from mathutils import Vector
import r6_ik as K
import r6_anim as A
from combos4 import W, Wy, NEUTRAL, kick_foot, under_hip, spin_p, Seq

ARM_LAG = -0.02          # arm leads, body follows (user's description); restored after export

def mir(s, v):           # mirror an x-ish value by side
    return s * v

def punch(s, side, kind, T, nxt=0.5):
    """one rubber-band punch. side=+1 right arm, -1 left arm. kind: straight | body | upper | heavy.
    T = (start, load, creep, contact) seconds into the hit. Keys are added to Seq `s`; returns nothing."""
    t_start, t_load, t_creep, t_hit = T
    d = side
    heavy = kind == "heavy"; upper = kind == "upper"; body = kind == "body"
    L_yaw = 55 if heavy else (32 if upper else 42)
    L_pitch = -16 if upper else (2 if not body else -6)
    L_p = (d * 0.05, -0.42 if upper else (-0.28 if body else (-0.2 if heavy else -0.12)), 0.35 if heavy else 0.22)
    back_arm = W(-0.72, d * 0.32, -0.62) if heavy else (W(-0.45, d * 0.3, -0.84) if upper else W(-0.62, d * 0.3, -0.72))
    # 1) start down, tilt the hand back (arm leads, torso has barely moved)
    s.k(t_start, "auto", **{("ra" if d > 0 else "la"): W(-0.18, d * 0.2, -0.96),
        ("la" if d > 0 else "ra"): W(0.25, d * 0.1, -0.95)})
    # 2) pull back, body follows -> LOADED (as far back as it goes); counterweight hand comes forward
    s.k(t_load, "auto", root=(L_pitch, -d * L_yaw, -d * 3), p=L_p,
        **{("rf" if d > 0 else "lf"): (d * 0.6, 0, 0.5 if heavy else 0.42),
           ("lf" if d > 0 else "rf"): (-d * 0.55, 0.1, -0.3),
           ("ra" if d > 0 else "la"): back_arm,
           ("la" if d > 0 else "ra"): W(0.62, d * 0.14, -0.62)},
        head=(-6 if upper else -3, -d * L_yaw * 0.4))
    # 3) tension creep: a little further back, then the band is released
    s.k(t_creep, "stop", root=(L_pitch - 1, -d * (L_yaw + 5), -d * 3), p=(L_p[0], L_p[1] - 0.03, L_p[2] + 0.05),
        **{("ra" if d > 0 else "la"): Vector(back_arm).lerp(Vector(W(-0.8, d * 0.28, -0.55)), 0.5).normalized().to_tuple(),
           ("la" if d > 0 else "ra"): W(0.66, d * 0.15, -0.58)})
    # 4) CANNON: straight at the target, body follows, counterweight yanks back to the hip
    if upper:
        arm_hit = W(0.45, -d * 0.1, 0.88); C_root = (7, d * 20, d * 3); C_p = (-d * 0.04, 0.06, -0.5)
    elif body:
        arm_hit = W(1, -d * 0.12, -0.32); C_root = (-18, d * 26, d * 4); C_p = (-d * 0.05, -0.3, -0.62)
    elif heavy:
        arm_hit = W(1, -d * 0.1, 0.05); C_root = (-16, d * 36, d * 5); C_p = (-d * 0.06, -0.16, -1.05)
    else:
        arm_hit = W(1, -d * 0.12, 0.06); C_root = (-12, d * 24, d * 4); C_p = (-d * 0.05, -0.1, -0.66)
    front_z = -1.25 if heavy else -0.8
    # mid-release key (2-frame strike, never >~90 deg per frame): torso halfway, the fist passes LOW and FORWARD
    # under the shoulder (straight line to the target in the side plane -- not a sideways swing)
    prev = s.keys[-1][1]
    lerp = lambda a, b, w: tuple(x + (y - x) * w for x, y in zip(a, b))
    mid_arm = W(0.55, -d * 0.05, -0.83) if upper else W(0.4, -d * 0.06, -0.92)
    s.k((t_creep + t_hit) / 2, "auto", root=lerp(prev["root"], C_root, 0.4), p=lerp(prev["p"], C_p, 0.45),
        **{("ra" if d > 0 else "la"): mid_arm,
           ("la" if d > 0 else "ra"): W(0.1, -d * 0.2, -0.97)})
    s.k(t_hit, "sharp", True, root=C_root, p=C_p,
        **{("ra" if d > 0 else "la"): arm_hit,
           ("la" if d > 0 else "ra"): W(-0.42, -d * 0.25, -0.87),
           ("lf" if d > 0 else "rf"): (-d * 0.55, 0, front_z),
           ("rf" if d > 0 else "lf"): (d * 0.6, 0.14, 0.42)},
        head=(4 if upper else -8, d * C_root[1] * 0.3))
    # 5) overshoot (the body carries on past the fist), 6) settle
    o = 0.04 if heavy else 0.033
    s.k(t_hit + o, root=(C_root[0] - 2, C_root[1] + d * 6, C_root[2]), p=(C_p[0], C_p[1] - 0.03, C_p[2] - 0.08),
        **{("ra" if d > 0 else "la"): Vector(arm_hit).lerp(Vector(W(0.97, -d * 0.2, 0.1 if not upper else 0.95)), 0.6).normalized().to_tuple()})
    s.k(t_hit + o + 0.07, "stop", root=C_root, p=C_p)
    # 7) follow-through drift = next hit's starting point: fist comes back to a low guard, weight recentres
    if nxt:
        s.k(nxt, root=(C_root[0] * 0.5, C_root[1] * 0.6, 0), p=(0, C_p[1] * 0.5, C_p[2] * 0.55),
            **{("ra" if d > 0 else "la"): W(0.5, d * 0.08, -0.78),
               ("rf" if d > 0 else "lf"): (d * 0.6, 0, 0.3)})


def todo():
    s = Seq()
    s.hit(); punch(s, +1, "straight", (0.04, 0.13, 0.17, 0.235), nxt=0.52)
    s.hit(); punch(s, -1, "straight", (0.04, 0.13, 0.17, 0.235), nxt=0.52)
    s.hit(); punch(s, +1, "upper", (0.04, 0.14, 0.18, 0.245), nxt=0.52)
    s.hit(); punch(s, -1, "heavy", (0.05, 0.24, 0.30, 0.37), nxt=None)
    s.k(0.72, root=(-15, -34, -4), p=(0.05, -0.15, -1.0))                       # held impact
    s.k(0.92, root=(-6, -14, -2), p=(0.02, -0.05, -0.5), lf=(-0.55, 0, -0.6), rf=(0.6, 0.08, 0.2),
        la=W(0.55, 0.0, -0.8), ra=W(0.3, 0.1, -0.93), head=(-3, -4))
    s.k(1.2, "stop", **{k: v for k, v in NEUTRAL.items()})
    return s.end()

# ---------------------------------------------------------------- Yuki finisher helpers (hand plant)
PLANT_PITCH = 92
def plant(yaw, pitch, px, pz, reach_up=0.0):
    """root, p, lf and both arm dirs for a hands-on-the-floor pose (body ~horizontal, head toward +z)."""
    root = (pitch, yaw, 0)
    R = A.R(*root)
    # height: shoulder line (arm origin) 1.5 above the floor (arm reach from the pivot)
    O = R @ Vector((1.5, 0.5, 0.0))
    py = -3.0 + 1.5 + reach_up - O.y
    p = (px, py, pz)
    arms = {}
    for side, key in ((1, "ra"), (-1, "la")):
        o = Vector(p) + R @ Vector((side * 1.5, 0.5, 0.0))
        tgt = Vector((o.x, -3.0, o.z + 0.25))
        arms[key] = (tgt - o).normalized().to_tuple()
    # support (left) foot: tucked forward under the body, exactly one leg length from the hip
    hip = K.hip_pivot(-1, R, p)
    dy = hip.y + 3.0
    h = math.sqrt(max(0.0, (K.LEG_LEN * 0.97) ** 2 - dy * dy))
    fwd = A.R(0, yaw, 0) @ Vector((0, 0, -1))          # the body's front, flat
    lf = (hip.x + fwd.x * h, 0.0, hip.z + fwd.z * h)
    return root, p, lf, arms

def yuki():
    s = Seq()
    s.hit(); punch(s, -1, "straight", (0.03, 0.1, 0.125, 0.19), nxt=0.47)
    s.hit(); punch(s, +1, "body", (0.03, 0.1, 0.125, 0.19), nxt=0.47)
    s.hit(); punch(s, -1, "upper", (0.03, 0.11, 0.135, 0.20), nxt=0.47)
    # ---------------- 4. spinning back kick with a HAND PLANT
    s.hit()
    LF0 = (0.2, 0, -0.5)
    root = (2, -95, 0); p = spin_p(root, LF0, -1.05)
    s.k(0.07, root=root, p=p, hip=1.0, lf=LF0, rf=under_hip(1, root, p, 0.6, 0.35),
        ra=Wy(-95, 0.55, 0.3, -0.78), la=Wy(-95, 0.55, -0.3, -0.78), head=(-5, -150))
    # dive: turning past side-on, reaching for the floor
    root = (45, -150, 0); p = (0.25, -0.9, 0.2)
    s.k(0.115, root=root, p=p, lf=(0.6, 0.0, 0.1), rf=kick_foot(1, root, p, W(-0.6, 0.1, -0.45)),
        ra=Wy(-150, 0.75, 0.15, -0.65), la=Wy(-150, 0.75, -0.15, -0.65), head=(30, -190))
    # hands planted, kicking knee chambered toward the chest
    root, p, lf, arms = plant(-180, PLANT_PITCH, 0.3, 0.3)
    s.k(0.14, "stop", root=root, p=p, lf=lf, rf=kick_foot(1, root, p, W(-0.65, 0.1, -0.6)),
        ra=arms["ra"], la=arms["la"], head=(70, -200))
    # MULE KICK straight back into the target
    root2, p2, lf2, arms2 = plant(-180, PLANT_PITCH + 3, 0.3, 0.25)
    s.k(0.17, root=root2, p=p2, lf=lf2, rf=kick_foot(1, root2, p2, W(0.75, 0.25, -0.55)))   # leg sweeps back just above the floor
    s.k(0.20, "sharp", True, root=root2, p=p2, lf=lf2, rf=kick_foot(1, root2, p2, W(1, 0.28, 0.42)),
        ra=arms2["ra"], la=arms2["la"], head=(75, -205))
    root3, p3, lf3, arms3 = plant(-181, PLANT_PITCH + 5, 0.3, 0.22)
    s.k(0.235, root=root3, p=p3, lf=lf3, rf=kick_foot(1, root3, p3, W(1, 0.28, 0.5)),
        ra=arms3["ra"], la=arms3["la"])
    s.k(0.30, "stop", root=root2, p=p2, lf=lf2, rf=kick_foot(1, root2, p2, W(1, 0.28, 0.45)),
        ra=arms2["ra"], la=arms2["la"])
    s.k(0.44, root=root2, p=p2, lf=lf2, rf=kick_foot(1, root2, p2, W(1, 0.28, 0.43)),
        ra=arms2["ra"], la=arms2["la"])                                          # held kick
    # push up off the hands, leg folds back under, keep turning
    root = (30, -240, 0); p = (0.1, -0.45, 0.0)
    s.k(0.55, root=root, p=p, lf=(0.3, 0, 0.3), rf=under_hip(1, root, p, 0.5, 0.2),
        ra=Wy(-240, 0.45, 0.3, -0.8), la=Wy(-240, 0.45, -0.3, -0.8), head=(10, -280))
    s.k(0.68, root=(-4, -320, 0), p=(0, -0.05, -0.05), rf=(0.5, 0, 0.1), lf=(-0.5, 0, -0.15),
        ra=Wy(-320, 0.35, 0.15, -0.92), la=Wy(-320, 0.35, -0.15, -0.92), head=(-2, -348))
    s.k(0.85, "stop", **{**NEUTRAL, "root": (0, -360, 0), "head": (0, -360), "hip": (1.0,)})
    return s.end()

COMBOS = {"AoiTodo": todo, "YukiTsukumo": yuki}

def export(path):
    import json
    old = K.ARM_LAG; K.ARM_LAG = ARM_LAG
    try:
        out = {}
        for cls, fn in COMBOS.items():
            track, cuts, hits = fn()
            rows = K.bake(track, cuts[-1])
            fc = [int(round(c * K.FPS)) for c in cuts]
            fh = [int(math.ceil((h + max(0.0, K.ARM_LAG)) * K.FPS - 0.01)) for h in hits]   # first frame AT/after contact
            out[cls] = {"cuts": fc, "hits": fh,
                        "frames": [[round(v) if i not in (3, 4, 5) else round(v, 2) for i, v in enumerate(r)] for r in rows]}
        with open(path, "w") as f: json.dump(out, f)
    finally:
        K.ARM_LAG = old
    return {c: (v["cuts"], v["hits"], len(v["frames"])) for c, v in out.items()}

def preview(fn):
    """bake one combo onto the Blender rig with the v5 arm lead (for renders)."""
    old = K.ARM_LAG; K.ARM_LAG = ARM_LAG
    try:
        track, cuts, hits = fn()
        K.bake(track, cuts[-1])
    finally:
        K.ARM_LAG = old
    return [round(c * K.FPS) for c in cuts], [round(h * K.FPS) for h in hits]
