# mai_anims.py -- Mai Zenin + Kamo reload clips (Blender R6 rig, Rule 14), 2026-12-09.
# Same pose language as combos4/5 (r6_ik): root (pitch, yaw, roll), p, IK feet rf/lf, arm world dirs, head.
# Two-handed guns are welded to the TORSO in Roblox (GUN_MOUNT below), and the arms are AIMED at that gun's grips
# (aim_at), so hands and gun stay together whatever the torso does. The revolver is welded to the right hand.
# Events: "fire" (muzzle flash / shot), "spawn" (gun appears), "drop" (gun leaves the hands), "spin" (chamber spin).
import math, json
from mathutils import Vector
import r6_ik as K
import r6_anim as A
from combos4 import W, NEUTRAL

# torso-space mounts (studs) of each gun's GRIP origin; must match MaiGun.MOUNTS in Roblox
GUN_MOUNT = {
    "AR": (0.45, 0.05, -1.45),
    "Sniper": (0.45, 0.0, -1.6),
    "Rocket": (1.05, 0.72, -0.55),
}
FRONT_GRIP = {          # where the left hand goes, relative to the grip origin (Roblox axes: -Z forward)
    "AR": (0.0, 0.38, -1.15),
    "Sniper": (0.0, 0.1, -1.35),
    "Rocket": (0.0, 0.1, -1.5),
}

def torso_point(root, p, local):
    return Vector(p) + A.R(*root) @ Vector(local)

def aim_at(side, root, p, world_pt):
    """world direction for an arm so its hand reaches toward world_pt (from the arm's swing origin)."""
    o = Vector(p) + A.R(*root) @ Vector((side * 1.5, 0.5, 0.0))
    d = (world_pt - o)
    return d.normalized().to_tuple()

def gun_arms(gun, root, p, lift=0.0):
    g = Vector(GUN_MOUNT[gun]) + Vector((0, lift, 0))
    grip = torso_point(root, p, g)
    front = torso_point(root, p, g + Vector(FRONT_GRIP[gun]))
    return aim_at(1, root, p, grip), aim_at(-1, root, p, front)

class Clip:
    def __init__(self, name, loop=False):
        self.name, self.loop = name, loop
        self.keys = [(0.0, dict(NEUTRAL), "stop")]
        self.events = []
    def k(self, t, mode="auto", ev=None, **ch):
        pose = dict(self.keys[-1][1])
        for c, v in ch.items():
            pose[c] = v if isinstance(v, tuple) else (v,)
        self.keys.append((t, pose, mode))
        if ev: self.events.append((t, ev))
        return pose
    def start(self, **ch):           # overwrite the t=0 pose
        pose = dict(NEUTRAL); pose.update({c: (v if isinstance(v, tuple) else (v,)) for c, v in ch.items()})
        self.keys[0] = (0.0, pose, "stop")
        return pose
    def bake(self):
        track = K.Track(self.keys)
        length = self.keys[-1][0]
        rows = K.bake(track, length, key_rig=False)
        return {"length": round(length, 4), "loop": self.loop,
                "events": [[round(t, 4), n] for t, n in self.events],
                "frames": [[round(v) if i not in (3, 4, 5) else round(v, 2) for i, v in enumerate(r)] for r in rows]}

# ------------------------------------------------------------------ revolver (one hand, Mai's side-on stance)
STANCE = dict(root=(-2, -28, 0), p=(0.0, -0.08, 0.0), rf=(0.55, 0, 0.35), lf=(-0.6, 0, -0.3), hip=(0.7,))
AIM_R = W(1, 0.0, 0.03)                 # right arm straight at the target (gun along the arm)
REST_L = W(0.15, -0.25, -0.95)

def shot():
    c = Clip("MaiShot")
    c.start(**STANCE, ra=W(0.55, 0.15, -0.8), la=REST_L, head=(0, -4))
    c.k(0.06, "sharp", ev="fire", ra=AIM_R, root=(-3, -30, 0), head=(-1, -2))
    c.k(0.1, ra=W(0.86, 0.0, 0.5), root=(5, -26, 2), p=(0.0, -0.06, 0.18), head=(4, -6))   # RECOIL: muzzle flips up
    c.k(0.2, ra=W(0.99, 0.0, 0.1), root=(-1, -29, 0), p=(0.0, -0.08, 0.04), head=(0, -3))
    c.k(0.34, "stop", ra=AIM_R, root=(-2, -28, 0), p=(0, -0.08, 0), head=(0, -2))
    return c

def rejuvenation():
    c = Clip("Rejuvenation")
    c.start(**STANCE, ra=AIM_R, la=REST_L)
    # gun comes in to the chest, flicked sideways (cylinder out), left palm spins it, flick closed, back on aim
    c.k(0.12, ra=W(0.55, -0.55, 0.15), la=W(0.65, 0.45, 0.05), root=(4, -12, 0), head=(14, 8))
    c.k(0.2, ev="spin", ra=W(0.5, -0.6, 0.2), la=W(0.7, 0.55, 0.15), root=(5, -10, -3), head=(16, 10))
    c.k(0.34, la=W(0.6, 0.6, -0.05))
    c.k(0.42, "sharp", ra=W(0.75, -0.2, 0.45), la=W(0.3, -0.2, -0.9), root=(-2, -22, 2), head=(4, 0))   # flick closed
    c.k(0.6, "stop", ra=AIM_R, root=STANCE["root"], head=(0, -2))
    return c

# ------------------------------------------------------------------ assault rifle
AR_ROOT = (-3, -14, 0); AR_P = (0.0, -0.18, 0.0)
def ar_pose(root=AR_ROOT, p=AR_P, lift=0.0):
    ra, la = gun_arms("AR", root, p, lift)
    return dict(root=root, p=p, ra=ra, la=la, rf=(0.6, 0, 0.45), lf=(-0.55, 0, -0.45), head=(4, -4), hip=(0.75,))

def ar_summon():
    c = Clip("ARSummon")
    c.start(ra=W(0.1, 0.15, -1), la=W(0.1, -0.15, -1))
    # hands cup together in front (construction), the rifle forms, then it's shouldered
    c.k(0.12, root=(4, 0, 0), p=(0, -0.05, 0.05), ra=W(0.8, -0.45, -0.25), la=W(0.8, 0.45, -0.25), head=(14, 0))
    c.k(0.2, ev="spawn", ra=W(0.85, -0.42, -0.2), la=W(0.85, 0.42, -0.2), head=(16, 0))
    c.k(0.36, **ar_pose(lift=-0.15))
    c.k(0.5, "stop", **ar_pose())
    return c

def ar_hold():
    c = Clip("ARHold", loop=True)
    base = ar_pose()
    c.start(**base)
    c.k(0.6, **ar_pose(p=(0.0, -0.2, 0.01)))
    c.k(1.2, **base)
    return c

def ar_fire():
    # 0.1 s loop = 10 rounds a second: kick on the shot frame, recover before the next
    c = Clip("ARFire", loop=True)
    base = ar_pose()
    c.start(**base)
    kick = ar_pose(root=(3, -13, 1), p=(0.0, -0.17, 0.12), lift=0.08)
    c.k(0.033, "sharp", ev="fire", **kick)
    c.k(0.1, **base)
    return c

def ar_drop():
    c = Clip("ARDrop")
    c.start(**ar_pose())
    # lower the empty rifle, swing it out to the right and let go
    c.k(0.18, root=(6, -4, 0), p=(0, -0.1, 0.05), ra=W(0.55, 0.45, -0.7), la=W(0.65, 0.25, -0.7), head=(16, 20))
    c.k(0.3, "sharp", ev="drop", ra=W(0.2, 0.95, -0.25), la=W(0.2, -0.2, -0.95), root=(0, 10, -3), head=(10, 30))
    c.k(0.5, ra=W(0.15, 0.3, -0.95), root=(-1, 2, 0), head=(4, 8))
    c.k(0.7, "stop", **{**NEUTRAL})
    return c

# ------------------------------------------------------------------ heavy sniper: kneel, aim, BOOM, stand, drop
KNEEL_ROOT = (-6, -18, 0); KNEEL_P = (0.05, -1.05, 0.15)
def kneel(root=KNEEL_ROOT, p=KNEEL_P, lift=0.0):
    ra, la = gun_arms("Sniper", root, p, lift)
    # right knee down: right foot far behind (the leg lies along the floor), left foot planted ahead
    return dict(root=root, p=p, ra=ra, la=la, rf=(0.55, 0, 1.6), lf=(-0.6, 0, -1.2), head=(8, -8), hip=(0.8,))

def sniper():
    c = Clip("SniperShot")
    c.start(ra=W(0.1, 0.15, -1), la=W(0.1, -0.15, -1))
    c.k(0.14, ev="spawn", root=(4, -6, 0), p=(0, -0.2, 0.05), ra=W(0.8, -0.3, -0.5), la=W(0.8, 0.3, -0.5), head=(14, 0),
        rf=(0.55, 0.15, 0.5), lf=(-0.55, 0, -0.3))
    c.k(0.45, **kneel(p=(0.05, -0.85, 0.1), lift=0.1))                                   # dropping into the kneel
    c.k(0.62, **kneel())
    c.k(0.95, **kneel(p=(0.05, -1.08, 0.16)))                                            # settle, steady breath
    c.k(1.0, "sharp", ev="fire", **kneel(root=(-7, -18, 0), p=(0.05, -1.08, 0.12)))
    c.k(1.07, **kneel(root=(10, -14, 3), p=(0.05, -0.98, 0.55), lift=0.22))              # HUGE recoil: shoved back
    c.k(1.3, **kneel(root=(-2, -17, 1), p=(0.05, -1.02, 0.35), lift=0.05))
    c.k(1.45, "stop", **kneel(p=(0.05, -1.04, 0.3)))
    up = dict(root=(2, -6, 0), p=(0, -0.15, 0.1), rf=(0.55, 0, 0.4), lf=(-0.55, 0, -0.35), head=(6, 0))
    c.k(1.8, ra=W(0.45, 0.4, -0.75), la=W(0.5, 0.1, -0.85), **up)                        # stands, rifle lowered
    c.k(1.92, "sharp", ev="drop", ra=W(0.15, 0.6, -0.8), la=W(0.1, -0.2, -0.97), root=(0, 6, -2), head=(10, 18))
    c.k(2.25, "stop", **{**NEUTRAL})
    return c

# ------------------------------------------------------------------ rocket launcher off the right shoulder
def shoulder(root=(-4, -12, 0), p=(0.0, -0.22, 0.0), lift=0.0, feet=None):
    ra, la = gun_arms("Rocket", root, p, lift)
    d = dict(root=root, p=p, ra=ra, la=la, rf=(0.6, 0, 0.55), lf=(-0.55, 0, -0.5), head=(2, -10), hip=(0.75,))
    if feet: d.update(feet)
    return d

def rocket():
    c = Clip("RocketFire")
    c.start(ra=W(0.1, 0.15, -1), la=W(0.1, -0.15, -1))
    c.k(0.14, ev="spawn", root=(3, -4, 0), p=(0, -0.1, 0.05), ra=W(0.6, 0.15, 0.5), la=W(0.75, 0.4, 0.2), head=(6, 0))
    c.k(0.38, **shoulder(lift=0.15))                                                       # heaved up onto the shoulder
    c.k(0.55, **shoulder())
    c.k(0.72, **shoulder(root=(-5, -12, 0), p=(0.0, -0.25, -0.03)))                       # brace
    c.k(0.75, "sharp", ev="fire", **shoulder(root=(-5, -12, 0), p=(0.0, -0.25, -0.03)))
    c.k(0.84, **shoulder(root=(9, -8, 2), p=(0.0, -0.2, 0.6), lift=0.18,                   # back-blast shove
                         feet={"rf": (0.6, 0, 0.9), "lf": (-0.55, 0.15, -0.2)}))
    c.k(1.05, "stop", **shoulder(root=(1, -11, 0), p=(0.0, -0.22, 0.45), feet={"rf": (0.6, 0, 0.9), "lf": (-0.55, 0, -0.1)}))
    c.k(1.25, ra=W(0.4, 0.6, -0.65), la=W(0.5, 0.1, -0.85), root=(2, 4, 0), p=(0, -0.1, 0.3), head=(8, 16),
        rf=(0.55, 0, 0.5), lf=(-0.55, 0, -0.1))
    c.k(1.34, "sharp", ev="drop", ra=W(0.1, 0.8, -0.6), la=W(0.1, -0.2, -0.97), root=(0, 10, -2), head=(10, 24))
    c.k(1.65, "stop", **{**NEUTRAL})
    return c

# ------------------------------------------------------------------ Noritoshi Kamo: blood reload (5 s lock after hit 4)
def kamo_reload():
    # bow lowered in the left hand; right hand to the blood pack on the right hip, squeeze, draw the blood up into
    # the bow (twice), then a ready flourish. 2.4 s, then he holds idle until the 5 s lock ends.
    c = Clip("KamoReload")
    c.start(ra=W(0.1, 0.15, -1), la=W(0.35, -0.2, -0.9))
    def pack(t, ev=None):
        return c.k(t, ev=ev, root=(6, 14, 0), p=(0, -0.15, 0.05), ra=W(-0.25, 0.25, -0.93), la=W(0.45, 0.05, -0.85), head=(26, 16),
                   rf=(0.55, 0, 0.2), lf=(-0.55, 0, -0.25))
    def draw(t, ev=None):
        return c.k(t, ev=ev, root=(-2, -8, 0), p=(0, -0.08, 0), ra=W(0.65, -0.45, 0.25), la=W(0.75, 0.15, -0.35), head=(8, -6))
    pack(0.25)
    c.k(0.4, root=(8, 16, 0), head=(28, 16))                                     # squeeze
    draw(0.7, "draw")
    c.k(0.85, ra=W(0.6, -0.5, 0.3))
    pack(1.15)
    c.k(1.3, root=(8, 16, 0))
    draw(1.6, "draw")
    c.k(1.95, "sharp", ra=W(0.35, 0.35, -0.85), la=W(0.85, -0.25, -0.2), root=(-4, -20, -2), head=(0, -14))   # snap ready
    c.k(2.4, "stop", **{**NEUTRAL, "la": W(0.45, -0.2, -0.85)})
    return c

CLIPS = [shot, rejuvenation, ar_summon, ar_hold, ar_fire, ar_drop, sniper, rocket, kamo_reload]

def export(path):
    out = {}
    for fn in CLIPS:
        c = fn()
        out[c.name] = c.bake()
    with open(path, "w") as f: json.dump(out, f)
    return {n: (v["length"], v["events"], len(v["frames"])) for n, v in out.items()}

def preview(name):
    for fn in CLIPS:
        c = fn()
        if c.name == name:
            track = K.Track(c.keys)
            K.bake(track, c.keys[-1][0], key_rig=True)
            return c.keys[-1][0], c.events
