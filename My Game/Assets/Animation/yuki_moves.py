# yuki_moves.py -- Yuki Tsukumo move clips v2 (2026-12-13, user revamp). Blender R6 rig, Rule 14.
# Same pose language as combos4/5 + mai_anims (r6_ik): root=(pitch -fwd, yaw +left, roll), p=(x, y up, z back),
# rf/lf=(x, lift, z) IK feet (z- = forward), ra/la=W(fwd, right, up) world arm dirs, head=(pitch +up, yaw).
# Every strike = LOAD (a moving hold that keeps creeping) -> release -> 2-frame 'sharp' contact -> overshoot ->
# hold -> settle, like the M1 v8 rework.
#   YukiCannonKick   right leg COCKED back for a long, trembling charge, then fired straight through (contact 0.75)
#   YukiCannonKick2  the quicker left-leg cannon for the recast (contact 0.40)
#   YukiWhipLash     whip arm cocked back over the shoulder, whole body throws it DOWN the aim line (crack 0.60)
#   YukiGravitySlam  hands up gathering mass, SLAM down into a deep crouch, pinned there 1 s (slam 0.32)
#   YukiConstriction sends Garuda with a thrust, then clenches and pulls to squeeze (grip 0.40)
import math, json
from mathutils import Vector
import r6_ik as K
import r6_anim as A
from combos4 import W, NEUTRAL, kick_foot

class Clip:
    def __init__(self, name, mask="FULL"):
        self.name, self.mask = name, mask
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
        old = K.FPS; K.FPS = 60
        try: rows = K.bake(track, length, key_rig=key_rig)
        finally: K.FPS = old
        return {"length": round(length, 4), "mask": self.mask,
                "events": [[round(t, 4), n] for t, n in self.events],
                "frames": [[round(v) if i not in (3, 4, 5) else round(v, 2) for i, v in enumerate(r)] for r in rows]}

def kf(side, root, p, d):
    return kick_foot(side, root, p, d)

# ------------------------------------------------------------------ 1. cannon kick (right leg) v3
# v2 read as "dancing" (user, 2026-12-13): the body tilted one way while loading and flipped the other way at contact,
# both arms flailed wide and she stepped forward then slid back. v3 is a grounded front THRUST kick:
#   * ONE lean direction the whole move: back + slightly away from the kicking leg, building, never flipping
#   * support foot stays planted (no hop), the root drives forward INTO the kick
#   * arms compact: left fist guards in front of the chest, right arm pulls back low for balance
#   * small yaw only (hips square to the target), leg retracts back into stance; no step-shuffle
#   load 0-0.66 (sink + draw, moving hold) -> release 0.71 -> contact 0.75 (2 frames) -> overshoot -> hold -> retract
def cannon_kick():
    c = Clip("YukiCannonKick")
    GUARD_L = W(0.55, -0.15, 0.25)      # left fist up in front of the chest
    BAL_R = W(-0.35, 0.55, -0.75)       # right arm back and low
    # sink and shift onto the left leg
    r, p = (-4, -6, 3), (0.08, -0.3, 0.05)
    c.k(0.16, root=r, p=p, rf=(0.55, 0.05, 0.2), lf=(-0.5, 0, -0.15), ra=BAL_R, la=GUARD_L, head=(0, 0), hip=(0.9,))
    # draw: the leg goes back and up, torso tips forward over the support leg to balance it (still the same tilt side)
    r, p = (-14, -10, 6), (0.12, -0.5, 0.18)
    c.k(0.36, root=r, p=p, rf=kf(1, r, p, W(-0.8, 0.08, -0.5)), lf=(-0.5, 0, -0.15), ra=W(-0.45, 0.5, -0.6), la=GUARD_L, head=(6, 0))
    # moving hold: keeps loading a little (tension)
    r, p = (-17, -12, 7), (0.13, -0.56, 0.24)
    c.k(0.52, root=r, p=p, rf=kf(1, r, p, W(-0.88, 0.08, -0.3)), head=(8, 0))
    r, p = (-19, -13, 8), (0.14, -0.6, 0.28)
    c.k(0.66, root=r, p=p, rf=kf(1, r, p, W(-0.92, 0.08, -0.2)), ra=W(-0.5, 0.5, -0.55), head=(9, 0))
    # release: hips drive forward first, leg comes through low
    r, p = (-2, -4, 8), (0.1, -0.4, -0.1)
    c.k(0.71, root=r, p=p, rf=kf(1, r, p, W(0.4, 0.05, -0.9)), head=(3, 0))
    # CONTACT: leg locked out straight at the target, body leaning back + away (counterweight), root driven forward,
    # guard fist pulls in, balance arm swings back
    r, p = (20, 4, 12), (0.05, -0.3, -0.55)
    c.k(0.75, "sharp", ev="kick", root=r, p=p, rf=kf(1, r, p, W(1, 0.02, 0.12)), lf=(-0.5, 0, -0.25),
        ra=W(-0.7, 0.45, -0.5), la=W(0.35, -0.3, 0.1), head=(-6, 0))
    r, p = (24, 5, 14), (0.05, -0.32, -0.66)
    c.k(0.80, root=r, p=p, rf=kf(1, r, p, W(0.97, 0.02, 0.24)), ra=W(-0.75, 0.45, -0.45), head=(-8, 0))
    r, p = (21, 4, 12), (0.05, -0.3, -0.6)
    c.k(0.98, "stop", root=r, p=p, rf=kf(1, r, p, W(0.99, 0.02, 0.16)), head=(-6, 0))
    # retract: leg folds back down to its own spot, body comes upright, guard stays up
    r, p = (2, -2, 4), (0.05, -0.3, -0.15)
    c.k(1.16, root=r, p=p, rf=(0.55, 0.15, 0.05), lf=(-0.5, 0, -0.2), ra=BAL_R, la=GUARD_L, head=(0, 0))
    c.k(1.45, "stop", **NEUTRAL)
    return c

# ------------------------------------------------------------------ 2. cannon kick, recast (left leg, quicker), same rules
def cannon_kick2():
    c = Clip("YukiCannonKick2")
    GUARD_R = W(0.55, 0.15, 0.25)
    BAL_L = W(-0.35, -0.55, -0.75)
    r, p = (-14, 10, -6), (-0.12, -0.5, 0.18)
    c.k(0.14, root=r, p=p, lf=kf(-1, r, p, W(-0.8, -0.08, -0.5)), rf=(0.5, 0, -0.15), la=W(-0.45, -0.5, -0.6), ra=GUARD_R, head=(6, 0), hip=(0.9,))
    r, p = (-19, 13, -8), (-0.14, -0.6, 0.28)
    c.k(0.33, root=r, p=p, lf=kf(-1, r, p, W(-0.92, -0.08, -0.2)), head=(9, 0))
    r, p = (-2, 4, -8), (-0.1, -0.4, -0.1)
    c.k(0.37, root=r, p=p, lf=kf(-1, r, p, W(0.4, -0.05, -0.9)), head=(3, 0))
    r, p = (20, -4, -12), (-0.05, -0.3, -0.55)
    c.k(0.40, "sharp", ev="kick", root=r, p=p, lf=kf(-1, r, p, W(1, -0.02, 0.14)), rf=(0.5, 0, -0.25),
        la=W(-0.7, -0.45, -0.5), ra=W(0.35, 0.3, 0.1), head=(-6, 0))
    r, p = (24, -5, -14), (-0.05, -0.32, -0.66)
    c.k(0.45, root=r, p=p, lf=kf(-1, r, p, W(0.97, -0.02, 0.26)), head=(-8, 0))
    r, p = (21, -4, -12), (-0.05, -0.3, -0.6)
    c.k(0.60, "stop", root=r, p=p, lf=kf(-1, r, p, W(0.99, -0.02, 0.17)))
    r, p = (2, 2, -4), (-0.05, -0.3, -0.15)
    c.k(0.78, root=r, p=p, lf=(-0.55, 0.15, 0.05), rf=(0.5, 0, -0.2), la=BAL_L, ra=GUARD_R, head=(0, 0))
    c.k(1.0, "stop", **NEUTRAL)
    return c

# ------------------------------------------------------------------ 3. whip LASH v2
# Overhead throw like a hammer: she rises tall and leans back (stretch) with the whip arm cocked behind her head and
# the free arm reaching out at the target (aim), weight on the back foot; the lead foot STEPS in, hips fire, torso
# whips over the top and crunches down (squash in posture) with a side tilt, the free arm yanks back to the hip,
# head arrives last; overshoot past, recoil bounce, long hold looking down the lane.
def whip_lash():
    c = Clip("YukiWhipLash")
    c.k(0.12, root=(4, -18, 4), p=(0, -0.15, 0.1), ra=W(0.3, 0.55, -0.5), la=W(0.55, -0.3, -0.7),
        lf=(-0.55, 0, -0.3), rf=(0.6, 0, 0.3), head=(4, 2), hip=(0.85,))
    # COCK: tall, leaning back and away, whip hand behind the head, free hand sighting the target
    c.k(0.34, root=(20, -40, 10), p=(0, 0.15, 0.4), ra=W(-0.7, 0.3, 0.65), la=W(0.95, -0.1, 0.2),
        rf=(0.65, 0, 0.55), lf=(-0.5, 0.12, -0.45), head=(-2, 4))
    c.k(0.46, root=(24, -44, 12), p=(0, 0.2, 0.46), ra=W(-0.78, 0.25, 0.58), la=W(0.97, -0.08, 0.22), head=(-3, 5))   # still loading
    # STEP + hips fire: lead foot plants far forward, hips square up before the shoulders
    c.k(0.52, root=(4, -12, 4), p=(0, -0.2, 0.0), ra=W(-0.1, 0.25, 0.97), la=W(0.5, -0.4, -0.5),
        lf=(-0.55, 0, -1.25), rf=(0.65, 0.05, 0.6), head=(-6, 4))
    # CRACK: crunched over the front leg, side tilt toward the whip side, free arm yanked back
    c.k(0.60, "sharp", ev="crack", root=(-36, 22, -14), p=(0, -0.85, -0.75), ra=W(0.9, -0.05, -0.42),
        la=W(-0.55, -0.55, -0.6), rf=(0.65, 0.15, 0.75), lf=(-0.55, 0, -1.25), head=(-18, -4))
    # overshoot + recoil bounce
    c.k(0.66, root=(-42, 28, -17), p=(0, -0.98, -0.82), ra=W(0.5, -0.45, -0.75), head=(-22, -6))
    c.k(0.76, root=(-34, 24, -12), p=(0, -0.86, -0.78), ra=W(0.62, -0.38, -0.68), head=(-17, -5))
    # long hold, looking down the lane
    c.k(0.94, "stop", root=(-36, 23, -13), p=(0, -0.9, -0.8), ra=W(0.6, -0.4, -0.7), head=(-18, -5))
    c.k(1.14, root=(-10, 6, -3), p=(0, -0.3, -0.7), ra=W(0.3, 0.3, -0.9), la=W(0.2, -0.3, -0.92),
        rf=(0.55, 0, -0.35), lf=(-0.55, 0, -1.1), head=(-2, 0))
    c.k(1.38, "stop", **NEUTRAL)
    return c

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

CLIPS = [cannon_kick, cannon_kick2, whip_lash, gravity_slam, constriction]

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
