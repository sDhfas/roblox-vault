# yuki_moves.py -- Yuki Tsukumo move clips v7 (2026-12-21: rubber-band kick, faster whip). Blender R6 rig, Rule 14.
# Same pose language as combos4/5 + mai_anims (r6_ik): root=(pitch -fwd, yaw +left, roll), p=(x, y up, z back),
# rf/lf=(x, lift, z) IK feet (z- = forward), ra/la=W(fwd, right, up) world arm dirs, head=(pitch +up, yaw).
# Every strike = LOAD (a moving hold that keeps creeping) -> release -> 2-frame 'sharp' contact -> overshoot ->
# hold -> settle, like the M1 v8 rework.
#   YukiCannonKick   right leg COCKED back for a long, trembling charge, then fired straight through (contact 0.75)
#   YukiCannonKick2  the same kick mirrored + faster for the recast (contact 0.40, see kick2_clock)
#   YukiWhipLash     whip arm cocked back over the shoulder, whole body throws it DOWN the aim line (baked at 0.68, played at 0.42, see whip_clock)
#   YukiGravitySlam  hands up gathering mass, SLAM down into a deep crouch, pinned there 1 s (slam 0.32)
#   YukiConstriction sends Garuda with a thrust, then clenches and pulls to squeeze (grip 0.40)
import math, json
from mathutils import Vector
import r6_ik as K
import r6_anim as A
from combos4 import W, NEUTRAL, kick_foot

class Clip:
    def __init__(self, name, mask="FULL", flow=None):
        self.name, self.mask, self.flow = name, mask, flow
        self.keys = [(0.0, dict(NEUTRAL), "stop")]
        self.events = []
    def k(self, t, mode="auto", ev=None, **ch):
        pose = dict(self.keys[-1][1])
        for c, v in ch.items():
            pose[c] = v if isinstance(v, tuple) else (v,)
        self.keys.append((t, pose, mode))
        if ev: self.events.append((t, ev))
        return pose
    def bake(self, key_rig=False):
        track = K.Track(self.keys)
        length = self.keys[-1][0]
        rows = flow_rows(track, length, self.flow, key_rig) if self.flow else None
        if rows is None:
            old = K.FPS; K.FPS = 60
            try: rows = K.bake(track, length, key_rig=key_rig)
            finally: K.FPS = old
        nd = 1 if self.flow else 0      # whole-degree rounding made slow moves step; flow clips keep 0.1 deg
        return {"length": round(length, 4), "mask": self.mask,
                "events": [[round(t, 4), n] for t, n in self.events],
                "frames": [[round(v, nd) if i not in (3, 4, 5) else round(v, 3) for i, v in enumerate(r)] for r in rows]}

# ------------------------------------------------------------------ FLOW bake (2026-12-21, user: "too stiff, more flow")
# Stiffness = every part reaching its key on the same frame. Here the hips lead (yaw), then pitch, then side lean, and
# the free arms + head are damped springs chasing their keys: they drag behind the body, overshoot and settle.
# flow = {"ra": (w, z) or None, "la": ..., "head": ...}  (w = stiffness rad/s, z = damping; None = follow the key exactly)
def flow_rows(track, length, flow, key_rig):
    SUB, FPS = 8, 60
    dt = 1.0 / (FPS * SUB)
    st = {}
    for c in ("ra", "la", "head"):
        v = track.at(c, 0.0); st[c] = [list(v), [0.0] * len(v)]
    rows = []; n = int(round(length * FPS))
    if key_rig: A.clear_anim()
    for f in range(n + 1):
        t = f / FPS
        if f:
            for sub in range(SUB):
                ts = t - 1.0 / FPS + (sub + 1) * dt
                for c in st:
                    tgt = track.at(c, ts); x, v = st[c]
                    if not flow.get(c):
                        st[c][0] = list(tgt); continue
                    w, z = flow[c]
                    # stiffen over the last 0.3 s so the clip really ends in neutral
                    w *= 1.0 + 1.5 * max(0.0, 1.0 - (length - ts) / 0.3)
                    for i in range(len(x)):
                        v[i] += (w * w * (tgt[i] - x[i]) - 2 * z * w * v[i]) * dt
                        x[i] += v[i] * dt
        r0 = track.at("root", max(0, t - 0.012)); ry = track.at("root", t); rr = track.at("root", max(0, t - 0.035))
        root = (r0[0], ry[1], rr[2]); p = list(track.at("p", t))
        rf = track.at("rf", t); lf = track.at("lf", t); hip = track.at("hip", t)[0]
        p[1] += K.auto_height(root, p, rf, lf)
        R = A.R(*root); tw = hip * root[1]
        rl, _ = K.solve_leg(1, rf, R, p, tw); ll, _ = K.solve_leg(-1, lf, R, p, tw)
        pose = {"root": (*root, tuple(p)), "neck": K.solve_neck(st["head"][0][0], st["head"][0][1], R),
                "rarm": K.solve_arm(st["ra"][0], R), "larm": K.solve_arm(st["la"][0], R), "rleg": rl, "lleg": ll}
        if key_rig: A.key(f, pose, "lin")
        row = [*root, *p]
        for c in ("neck", "rarm", "larm", "rleg", "lleg"): row += list(pose[c])
        rows.append(row)
    return rows

def kf(side, root, p, d):
    return kick_foot(side, root, p, d)

# ------------------------------------------------------------------ 1+2. cannon kick v5 (rubber band + flow)
# Built from TRAIN - Animation Lessons: "pull back whilst the body follows, loaded = as far back as it will go, then let go
# of all that tension and release it forward like a cannon with the body following suit; the other hand is the momentum".
#   heavy timing 15:2:11 -> load + creep 0-0.655 | release 0.655-0.75 (3 frames at 30 fps) | overshoot 0.79 | MOVING hold to
#   1.12 (keeps sinking, never parks) | leg folds, heavy landing 1.42 (body squashes over it) | settle
# Kept: one lean side, planted support foot, springs on the arms + head (flow bake), hips lead.
def cannon_kick():
    c = Clip("YukiCannonKick", flow={"ra": (24, 0.5), "la": (24, 0.5), "head": (18, 0.7)})
    def key(t, root, p, leg, near, far, head, mode="auto", ev=None, sup=-0.12, hip=0.85):
        foot = leg if len(leg) == 4 else kf(1, root, p, W(*leg))
        c.k(t, mode, ev=ev, root=root, p=p, rf=foot[:3], lf=(-0.5, 0, sup), ra=W(*near), la=W(*far), head=head, hip=(hip,))
    key(0.11, (2, 6, 1), (0.03, -0.12, -0.05), (0.25, 0.1, -0.96), (-0.2, 0.35, -0.9), (0.35, -0.3, -0.85), (0, 0))
    key(0.34, (-13, -18, 6), (0.10, -0.40, 0.20), (-0.72, 0.1, -0.66), (0.6, 0.3, -0.5), (-0.4, -0.5, -0.75), (6, 0))
    key(0.52, (-24, -34, 10), (0.16, -0.66, 0.42), (-0.95, 0.12, -0.12), (0.85, 0.2, 0.1), (-0.7, -0.6, -0.3), (11, 2))
    key(0.655, (-28, -39, 12), (0.18, -0.73, 0.50), (-0.96, 0.12, 0.08), (0.9, 0.15, 0.25), (-0.8, -0.55, -0.05), (13, 3), mode="stop")
    key(0.70, (-6, -4, 11), (0.12, -0.04, -0.12), (0.05, 0.06, -1.0), (0.3, 0.55, -0.4), (0.0, -0.6, -0.5), (4, 0))
    key(0.75, (24, 16, 13), (0.06, -0.22, -0.72), (1.0, 0.0, 0.12), (-0.75, 0.55, -0.2), (0.6, -0.35, 0.1), (-6, 0), ev="kick")
    key(0.79, (34, 25, 17), (0.05, -0.20, -0.95), (0.93, -0.06, 0.40), (-0.85, 0.5, 0.0), (0.75, -0.25, 0.25), (-11, 0))
    key(0.90, (29, 22, 15), (0.05, -0.24, -0.86), (0.97, -0.05, 0.26), (-0.8, 0.5, -0.15), (0.72, -0.25, 0.15), (-9, 0))
    key(1.12, (25, 20, 13), (0.05, -0.29, -0.78), (0.985, -0.06, 0.15), (-0.7, 0.5, -0.35), (0.65, -0.28, 0.02), (-7, 0))
    key(1.28, (6, 14, 8), (0.04, -0.30, -0.50), (0.62, -0.04, -0.78), (-0.25, 0.45, -0.85), (0.55, -0.3, -0.35), (-2, 0))
    key(1.42, (-10, 8, 3), (0.03, -0.48, -0.36), (0.52, 0, -0.72, 0), (0.25, 0.4, -0.85), (0.3, -0.35, -0.8), (3, 0))
    key(1.64, (-3, 2, 1), (0.01, -0.15, -0.12), (0.5, 0, -0.22, 0), (0.12, 0.2, -1), (0.15, -0.2, -0.95), (0, 0), sup=-0.06, hip=0.7)
    c.k(1.92, "stop", **NEUTRAL)
    return c

# The recast is the same kick mirrored onto the left leg and played on a faster clock (contact 0.40). BlenderYuki builds it
# from the first clip with this same mirror + clock, so the two can never drift apart.
def kick2_clock(t):
    if t <= 0.655: return t * 0.505
    if t <= 0.75: return 0.331 + (t - 0.655) * 0.726
    return 0.40 + (t - 0.75) * 0.8

# ------------------------------------------------------------------ 3. whip LASH v3 (flow)
# One continuous circle of the whip hand: gather in front -> out past the hip -> up behind the head -> over the top ->
# down the lane -> on across to the far hip. The ARM finishes its throw at 0.61 and the wave needs 0.07 more to roll out
# to the tip: the crack is at 0.68 (hand first, tip last = a real whip). Weight goes back foot -> front foot.
def whip_lash():
    c = Clip("YukiWhipLash", flow={"la": (18, 0.55), "head": (15, 0.75)})
    c.k(0.13, root=(-6, 12, -3), p=(0, -0.16, -0.08), ra=W(0.65, 0.0, -0.55), la=W(0.2, -0.5, -0.8), rf=(0.55, 0, 0.1), lf=(-0.55, 0, -0.15), head=(0, 0), hip=(0.85,))
    c.k(0.28, root=(1, -16, 3), p=(0.05, -0.12, 0.16), ra=W(-0.15, 0.85, -0.5), la=W(0.6, -0.35, -0.5), rf=(0.62, 0, 0.35), lf=(-0.55, 0.03, -0.25))
    c.k(0.41, root=(16, -38, 9), p=(0.08, 0.02, 0.38), ra=W(-0.75, 0.55, 0.35), la=W(0.95, -0.15, 0.1), rf=(0.65, 0, 0.5), lf=(-0.52, 0.16, -0.6), head=(-1, 4))
    c.k(0.50, root=(15, -30, 9), p=(0.05, 0.02, 0.18), ra=W(-0.45, 0.3, 0.9), la=W(0.8, -0.3, 0.0), rf=(0.65, 0.03, 0.55), lf=(-0.54, 0.05, -1.1), head=(-3, 4))
    c.k(0.56, root=(-6, -4, 1), p=(0.02, -0.3, -0.25), ra=W(0.45, 0.12, 0.88), la=W(0.2, -0.55, -0.4), lf=(-0.55, 0, -1.25), rf=(0.65, 0.08, 0.6), head=(-7, 2))
    c.k(0.62, root=(-27, 16, -9), p=(0, -0.68, -0.62), ra=W(0.95, -0.02, -0.12), la=W(-0.4, -0.6, -0.6), rf=(0.65, 0.12, 0.62), head=(-13, 0))
    c.k(0.70, ev=None, root=(-37, 29, -14), p=(0, -0.9, -0.82), ra=W(0.68, -0.4, -0.55), la=W(-0.7, -0.5, -0.35), rf=(0.63, 0.14, 0.55), head=(-18, -3))
    c.events.append((0.68, "crack"))
    c.k(0.86, root=(-32, 33, -12), p=(0, -0.82, -0.82), ra=W(0.25, -0.75, -0.6), la=W(-0.5, -0.5, -0.65), rf=(0.6, 0.1, 0.3), head=(-15, -2))
    c.k(1.08, root=(-15, 17, -5), p=(0, -0.45, -0.62), ra=W(0.25, -0.35, -0.85), la=W(0.05, -0.4, -0.9), rf=(0.56, 0.05, -0.2), lf=(-0.55, 0, -0.95), head=(-5, 0))
    c.k(1.32, root=(-3, 4, -1), p=(0, -0.13, -0.2), ra=W(0.12, 0.05, -1), la=W(0.12, -0.18, -1), rf=(0.52, 0, -0.18), lf=(-0.52, 0, -0.32), head=(0, 0))
    c.k(1.60, "stop", **NEUTRAL)
    return c

# v4 (user: "make the whip faster"): same performance on a faster clock - the wind-up takes half the time, the crack is at
# 0.42 s instead of 0.68. BlenderYuki retimes the baked rows with this function.
def whip_clock(t):
    if t <= 0.41: return t * 0.537
    if t <= 0.68: return 0.22 + (t - 0.41) * 0.741
    return 0.42 + (t - 0.68) * 0.72

# Garuda as the whip, same math as YukiData.LashDir / GarudaFollower POSES.lash (kept here so Blender can preview it).
LASH_KEYS = [(0.00, (0.85, -0.10, 0.25)), (0.16, (0.55, 0.80, 0.18)), (0.29, (-0.45, 0.88, 0.22)), (0.41, (-0.95, 0.35, 0.40)),
             (0.49, (-0.55, 0.12, 0.90)), (0.54, (0.35, 0.02, 0.95)), (0.58, (1.0, 0.0, 0.10)), (0.64, (1.0, 0.0, -0.14)), (3.0, (1.0, 0.0, -0.14))]
LASH_LAG, LASH_LEN, LASH_CRACK = 0.10, 22.0, 0.68
def lash_dir(t):
    ks = LASH_KEYS
    if t <= 0: v = ks[0][1]
    else:
        i = 0
        while i < len(ks) - 2 and ks[i + 1][0] < t: i += 1
        t0, a = ks[i]; t1, b = ks[i + 1]; u = min(1, (t - t0) / (t1 - t0)); u = u * u * (3 - 2 * u) * 0.35 + u * 0.65
        v = tuple(x + (y - x) * u for x, y in zip(a, b))
    return Vector(v).normalized()          # (fwd, right, up)
def lash_points(t, hand, n=36):
    """hand = roblox vec; returns points hand -> tip (roblox space, facing -z, floor y = -3)."""
    ext = 0.45 + 0.55 * min(1, max(0, t / 0.45)) ** 1.5
    pts = [Vector(hand)]; seg = LASH_LEN / (n - 1) * ext; e = max(0, t - LASH_CRACK)
    for k in range(1, n):
        s = k / (n - 1); d = lash_dir(t - LASH_LAG * s)
        up, rt = d.z, d.y
        if e > 0:                          # after the crack a wave runs back and forth along him and dies out
            up += 0.55 * s * math.sin(s * 9 - e * 20) * math.exp(-e * 5); rt += 0.3 * s * math.sin(s * 7 - e * 13) * math.exp(-e * 3)
        else: rt += 0.22 * s * math.sin(s * 6 - t * 9)
        w = Vector((rt, up, -d.x)).normalized(); q = pts[-1] + w * seg
        q.y = max(q.y, -2.6); pts.append(q)
    return pts

# ------------------------------------------------------------------ 4. gravity slam (Star Rage: Mass -> gravity)
def gravity_slam():
    c = Clip("YukiGravitySlam")
    c.k(0.12, root=(8, 0, 0), p=(0, 0.1, 0), ra=W(0.1, 0.15, 1), la=W(0.2, -0.5, -0.4), rf=(0.6, 0, 0.1), lf=(-0.6, 0, -0.1), head=(18, 0))
    c.k(0.26, root=(12, 0, 0), p=(0, 0.25, 0.05), ra=W(0.05, 0.12, 1), la=W(0.05, -0.12, 1), rf=(0.7, 0, 0.1), lf=(-0.7, 0, -0.1), head=(25, 0))
    # SLAM: both arms drive the mass into the ground and the weight crushes her down with it
    c.k(0.32, "sharp", ev="slam", root=(-28, 0, 0), p=(0, -1.25, -0.1), ra=W(0.35, 0.35, -0.85), la=W(0.35, -0.35, -0.85),
        rf=(0.95, 0, 0.2), lf=(-0.95, 0, -0.2), head=(-30, 0))
    c.k(0.38, root=(-33, 0, 0), p=(0, -1.42, -0.12), ra=W(0.3, 0.4, -0.86), la=W(0.3, -0.4, -0.86), head=(-34, 0))
    # pinned under her own gravity for a second: small strained shakes
    c.k(0.55, root=(-30, 0, 2), p=(0, -1.32, -0.1), head=(-26, 2))
    c.k(0.75, root=(-31, 0, -2), p=(0, -1.36, -0.1), head=(-28, -2))
    c.k(0.95, root=(-29, 0, 2), p=(0, -1.31, -0.1), head=(-25, 2))
    c.k(1.15, root=(-30, 0, -1), p=(0, -1.34, -0.1), head=(-26, 0))
    c.k(1.32, "stop", root=(-28, 0, 0), p=(0, -1.3, -0.1), head=(-22, 0))
    c.k(1.60, "stop", **NEUTRAL)
    return c

# ------------------------------------------------------------------ 5. constriction: send, then clench and pull
def constriction():
    c = Clip("YukiConstriction", mask="UPPER")
    c.k(0.10, root=(4, 22, 0), ra=W(0.2, 0.6, -0.4), la=W(0.4, -0.4, -0.7), head=(0, -10))
    c.k(0.22, "sharp", ev="send", root=(-10, -14, 0), p=(0, -0.15, -0.25), ra=W(1, 0, 0.08), lf=(-0.55, 0, -0.6), head=(-4, 6))
    c.k(0.40, "sharp", ev="grip", root=(6, -24, -2), p=(0, -0.2, 0.15), ra=W(0.55, 0.35, 0.12), la=W(0.6, -0.2, -0.5), head=(-2, 10))
    c.k(0.60, root=(8, -26, -3), p=(0, -0.22, 0.18), ra=W(0.5, 0.4, 0.15))
    c.k(1.00, root=(7, -27, -1), ra=W(0.48, 0.42, 0.16))
    c.k(1.40, root=(9, -28, -3), ra=W(0.46, 0.44, 0.18))
    c.k(1.90, "stop", root=(8, -27, -2), ra=W(0.47, 0.43, 0.17))
    c.k(2.30, "stop", **NEUTRAL)
    return c

CLIPS = [cannon_kick, whip_lash, gravity_slam, constriction]

def export(path):
    out = {}
    for fn in CLIPS:
        c = fn()
        out[c.name] = c.bake()
    with open(path, "w") as f:
        json.dump(out, f)
    return {n: (v["length"], v["events"], len(v["frames"])) for n, v in out.items()}

def preview(name):
    for fn in CLIPS:
        c = fn()
        if c.name == name:
            c.bake(key_rig=True)
            return c.keys[-1][0], c.events

def strip(name, times, out_dir, cam=(-7, 4, -7)):
    import bpy
    length, ev = preview(name)
    bpy.context.scene.render.fps = 60
    return A.render_strip([int(round(t * 60)) for t in times], out_dir, name, cam, (0, 2.4, 0))
