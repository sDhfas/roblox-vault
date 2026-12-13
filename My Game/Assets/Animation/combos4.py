# combos4.py -- Todo + Yuki M1 combos, v4 (2026-12-09). Authored from scratch on r6_ik.py after the training videos.
# Design (see TRAIN - Animation Lessons):
#   every hit = load (anticipation, a moving hold that keeps creeping) -> release -> 2-4 frame strike that CRASHES
#   into the target in front ('sharp') -> overshoot past it -> settle -> follow-through that IS the next hit's load.
#   Torso leads, arms 0.025 s later, head 0.05 s later. Feet are planted IK targets; the lead foot steps in on the
#   strike, the back foot gathers in the follow-through. The free arm pulls back to the hip (no raised hands).
# Todo  (heavy brawler): R hook -> L hook -> R uppercut from a dip -> heavy L straight (long coil, long hold)
# Yuki  (fast, lighter): L straight -> R body hook -> L uppercut -> spinning back kick (whole body turns, R leg)
import math
from mathutils import Vector
import r6_ik as K
import r6_anim as A

W = K.W
def Wy(yaw, f, r, u):
    """a direction given in the TORSO's yaw frame (for spins): rotate W by `yaw` degrees about up."""
    v = A.R(0, yaw, 0) @ Vector(W(f, r, u))
    return (v.x, v.y, v.z)

NEUTRAL = dict(root=(0, 0, 0), p=(0, 0, 0), rf=(0.5, 0, 0), lf=(-0.5, 0, 0),
               ra=W(0.05, 0.12, -1), la=W(0.05, -0.12, -1), head=(0, 0), hip=(0.6,))

def kick_foot(side, root, p, d):
    piv = K.hip_pivot(side, A.R(*root), p)
    f = piv + Vector(d) * K.LEG_LEN
    return (f.x, f.y + 3.0, f.z)

def under_hip(side, root, p, lift, back=0.0):
    """foot target straight under a hip (leg hangs, foot tucked `back` studs behind), `lift` above the floor."""
    piv = K.hip_pivot(side, A.R(*root), p)
    off = A.R(0, root[1], 0) @ Vector((-side * 0.5, 0.0, back))
    return (piv.x + off.x, lift, piv.z + off.z)

def spin_p(root, foot, hip_y):
    """p that puts the LEFT hip pivot straight above `foot` at height hip_y (HRP space, floor = -3)."""
    off = A.R(*root) @ Vector((-1.0, -1.0, 0.0))
    return (foot[0] - off.x, hip_y - off.y, foot[2] - off.z)

class Seq:
    """chain keys: each key copies the previous pose and overrides channels; times are relative to the hit start."""
    def __init__(self):
        self.keys = [(0.0, dict(NEUTRAL), "stop")]; self.t0 = 0.0; self.cuts = [0.0]; self.hits = []
    def hit(self):
        self.t0 = self.keys[-1][0]
        if self.keys[-1][0] > 0: self.cuts.append(self.t0)
    def k(self, dt, mode="auto", contact=False, **ch):
        pose = dict(self.keys[-1][1])
        for c, v in ch.items():
            pose[c] = v if isinstance(v, tuple) else (v,)
        t = self.t0 + dt
        self.keys.append((t, pose, mode))
        if contact: self.hits.append(t)
        return pose
    def end(self):
        self.cuts.append(self.keys[-1][0])
        return K.Track(self.keys), self.cuts, self.hits

def todo():
    s = Seq()
    # ---------------- 1. RIGHT HOOK: swings out wide, crashes into the target in front
    s.hit()
    s.k(0.06, root=(-3, -14, -2), p=(0.04, 0, 0.10), rf=(0.75, 0, 0.40), lf=(-0.6, 0.12, -0.35),
        ra=W(-0.2, 0.6, -0.8), la=W(0.6, -0.15, -0.75), head=(-3, -4))
    s.k(0.12, root=(-6, -27, -4), p=(0.06, 0, 0.20), lf=(-0.62, 0.18, -0.55),
        ra=W(-0.42, 0.72, -0.55), la=W(0.7, -0.1, -0.65), head=(-4, -8))
    s.k(0.15, root=(-7, -30, -4), p=(0.06, 0, 0.22), lf=(-0.62, 0.1, -0.75),          # moving hold: still coiling
        ra=W(-0.45, 0.74, -0.5), la=W(0.7, -0.1, -0.63), head=(-4, -9))
    s.k(0.175, root=(-10, -2, 0), p=(0.02, 0, -0.15), lf=(-0.6, 0, -0.95),             # hips lead the release
        ra=W(0.25, 0.95, -0.15), la=W(0.35, -0.3, -0.85), head=(-6, -1))
    s.k(0.20, "sharp", True, root=(-14, 33, 4), p=(-0.04, -0.06, -0.60), rf=(0.75, 0, 0.45),
        ra=W(0.97, -0.14, 0.06), la=W(-0.15, -0.4, -0.9), head=(-8, 10))              # CONTACT
    s.k(0.23, root=(-16, 41, 5), p=(-0.05, -0.08, -0.68),                              # overshoot
        ra=W(0.92, -0.36, 0.0), la=W(-0.22, -0.42, -0.88), head=(-9, 13))
    s.k(0.29, "stop", root=(-13, 35, 4), p=(-0.04, -0.05, -0.60), ra=W(0.95, -0.22, 0.0), head=(-7, 11))
    s.k(0.53, root=(-9, 30, 3), p=(-0.02, 0, -0.35), rf=(0.7, 0.1, 0.15), lf=(-0.6, 0, -0.7),
        ra=W(0.6, 0.15, -0.78), la=W(-0.35, -0.7, -0.6), head=(-5, 9))               # = LEFT HOOK LOAD
    # ---------------- 2. LEFT HOOK: already loaded, quick
    s.hit()
    s.k(0.05, root=(-8, 33, 4), p=(-0.04, 0, -0.15), rf=(0.7, 0, 0.25), lf=(-0.6, 0.12, -0.6),
        ra=W(0.6, 0.15, -0.78), la=W(-0.42, -0.74, -0.52), head=(-5, 9))
    s.k(0.075, root=(-9, 35, 4), p=(-0.04, 0, -0.13), la=W(-0.45, -0.75, -0.48))         # moving hold
    s.k(0.10, root=(-10, 2, 0), p=(-0.02, 0, -0.30), lf=(-0.6, 0, -0.85),
        la=W(0.25, -0.95, -0.15), ra=W(0.35, 0.3, -0.85), head=(-6, 1))
    s.k(0.125, "sharp", True, root=(-14, -34, -4), p=(0.04, -0.06, -0.65), lf=(-0.6, 0, -0.9), rf=(0.7, 0, 0.35),
        la=W(0.97, 0.14, 0.06), ra=W(-0.15, 0.4, -0.9), head=(-8, -10))
    s.k(0.155, root=(-16, -42, -5), p=(0.05, -0.08, -0.72), la=W(0.92, 0.36, 0.0), ra=W(-0.22, 0.42, -0.88), head=(-9, -13))
    s.k(0.21, "stop", root=(-13, -36, -4), p=(0.04, -0.05, -0.65), la=W(0.95, 0.22, 0.0), head=(-7, -11))
    s.k(0.51, root=(-14, -30, -4), p=(0.03, -0.1, -0.4), rf=(0.7, 0, 0.3), lf=(-0.6, 0, -0.7),
        ra=W(-0.3, 0.55, -0.75), la=W(0.7, -0.05, -0.55), head=(-8, -9))              # = UPPERCUT LOAD (dipping)
    # ---------------- 3. RIGHT UPPERCUT: sink, then drive up through the legs
    s.hit()
    s.k(0.08, root=(-22, -32, -6), p=(0.04, -0.35, -0.25), rf=(0.75, 0, 0.35), lf=(-0.6, 0, -0.75),
        ra=W(-0.25, 0.45, -0.85), la=W(0.75, -0.05, -0.5), head=(-12, -10))
    s.k(0.105, root=(-24, -33, -6), p=(0.04, -0.42, -0.25))                            # moving hold, deeper
    s.k(0.135, root=(-10, -5, 0), p=(0.02, -0.2, -0.40), ra=W(0.55, 0.35, -0.6), la=W(0.4, -0.25, -0.8), head=(-6, -2))
    s.k(0.165, "sharp", True, root=(6, 22, 3), p=(-0.02, 0.08, -0.55), rf=(0.75, 0.15, 0.3),
        ra=W(0.55, 0.08, 0.83), la=W(-0.15, -0.4, -0.9), head=(4, 7))
    s.k(0.195, root=(9, 27, 4), p=(-0.03, 0.12, -0.60), ra=W(0.42, 0.1, 0.9), head=(6, 9))
    s.k(0.255, "stop", root=(5, 23, 3), p=(-0.02, 0.04, -0.55), rf=(0.75, 0, 0.3), ra=W(0.52, 0.08, 0.84), head=(3, 7))
    s.k(0.53, root=(-4, 30, 2), p=(0.0, 0, -0.30), ra=W(0.55, 0.15, -0.8), la=W(-0.4, -0.55, -0.72), head=(-3, 9))  # = FINISHER LOAD
    # ---------------- 4. FINISHER: heavy LEFT straight. long readable coil, big step, long hold
    s.hit()
    s.k(0.12, root=(-8, 44, 3), p=(0.0, -0.10, 0.25), rf=(0.75, 0, 0.5), lf=(-0.6, 0.15, -0.4),
        ra=W(0.55, 0.1, -0.8), la=W(-0.55, -0.5, -0.66), head=(-4, 12))
    s.k(0.22, root=(-9, 48, 3), p=(0.0, -0.15, 0.30), lf=(-0.6, 0.22, -0.5), la=W(-0.6, -0.48, -0.64))   # moving hold
    s.k(0.26, root=(-12, 10, -1), p=(0.0, -0.12, -0.30), lf=(-0.6, 0.1, -1.0),
        ra=W(0.4, 0.35, -0.8), la=W(0.6, -0.6, -0.4), head=(-6, 3))
    s.k(0.29, "sharp", True, root=(-18, -38, -5), p=(0.05, -0.12, -1.0), lf=(-0.6, 0, -1.25), rf=(0.75, 0, 0.5),
        la=W(1, 0.1, 0.06), ra=W(-0.3, 0.45, -0.84), head=(-9, -11))
    s.k(0.33, root=(-21, -46, -6), p=(0.06, -0.15, -1.10), la=W(0.97, 0.22, 0.0), ra=W(-0.35, 0.45, -0.82), head=(-10, -14))
    s.k(0.40, "stop", root=(-18, -40, -5), p=(0.05, -0.12, -1.02), la=W(0.99, 0.14, 0.03), head=(-9, -12))
    s.k(0.67, root=(-17, -38, -5), p=(0.05, -0.11, -1.0), la=W(0.98, 0.14, 0.0))           # held impact (heavy)
    s.k(0.87, root=(-7, -15, -2), p=(0.02, -0.04, -0.5), lf=(-0.6, 0, -0.6), rf=(0.7, 0.08, 0.2),
        la=W(0.6, -0.1, -0.75), ra=W(0.4, 0.15, -0.88), head=(-3, -4))
    s.k(1.17, "stop", **{k: v for k, v in NEUTRAL.items()})
    return s.end()

def yuki():
    s = Seq()
    # ---------------- 1. LEFT STRAIGHT: chamber at the hip (not above the head), body drives it
    s.hit()
    s.k(0.06, root=(-3, 14, 1), p=(-0.02, 0, 0.10), lf=(-0.55, 0.12, -0.3), rf=(0.65, 0, 0.35),
        la=W(0.1, -0.45, -0.88), ra=W(0.6, 0.12, -0.78), head=(-2, 4))
    s.k(0.12, root=(-4, 24, 2), p=(-0.03, 0, 0.15), lf=(-0.55, 0.16, -0.5), la=W(-0.35, -0.5, -0.78),
        ra=W(0.6, 0.12, -0.75), head=(-3, 7))
    s.k(0.145, root=(-5, 26, 2), la=W(-0.4, -0.48, -0.75), lf=(-0.55, 0.1, -0.7))
    s.k(0.165, root=(-8, 0, 0), p=(0, -0.02, -0.2), la=W(0.55, -0.35, -0.5), ra=W(0.5, 0.25, -0.75), lf=(-0.55, 0, -0.85), head=(-4, 0))
    s.k(0.185, "sharp", True, root=(-12, -27, -3), p=(0.03, -0.06, -0.55), la=W(1, 0.14, 0.1),
        ra=W(-0.15, 0.38, -0.9), lf=(-0.55, 0, -0.9), rf=(0.65, 0, 0.4), head=(-6, -8))
    s.k(0.215, root=(-14, -33, -4), p=(0.04, -0.08, -0.62), la=W(0.98, 0.2, 0.07), head=(-7, -10))
    s.k(0.27, "stop", root=(-12, -28, -3), p=(0.03, -0.05, -0.56), la=W(0.99, 0.15, 0.08))
    s.k(0.48, root=(-12, -28, -4), p=(0.02, -0.1, -0.35), rf=(0.65, 0.1, 0.15), lf=(-0.55, 0, -0.65),
        la=W(0.6, -0.1, -0.78), ra=W(-0.3, 0.65, -0.7), head=(-6, -8))              # = BODY HOOK LOAD
    # ---------------- 2. RIGHT BODY HOOK: sink and coil right, rip it into the body
    s.hit()
    s.k(0.06, root=(-20, -32, -6), p=(0.04, -0.30, -0.20), rf=(0.65, 0, 0.25), lf=(-0.55, 0.12, -0.6),
        ra=W(-0.4, 0.75, -0.5), la=W(0.6, -0.1, -0.75), head=(-10, -9))
    s.k(0.085, root=(-21, -34, -6), p=(0.04, -0.33, -0.18), ra=W(-0.45, 0.75, -0.45))
    s.k(0.11, root=(-18, -2, 0), p=(0.02, -0.30, -0.35), ra=W(0.35, 0.85, -0.4), la=W(0.4, -0.25, -0.85),
        lf=(-0.55, 0, -0.8), head=(-10, -1))
    s.k(0.135, "sharp", True, root=(-18, 30, 5), p=(-0.04, -0.32, -0.62), ra=W(0.9, -0.18, -0.4),
        la=W(-0.15, -0.4, -0.9), head=(-12, 9))
    s.k(0.165, root=(-20, 37, 6), p=(-0.05, -0.34, -0.68), ra=W(0.85, -0.38, -0.38), head=(-13, 11))
    s.k(0.22, "stop", root=(-18, 32, 5), p=(-0.04, -0.30, -0.62), ra=W(0.9, -0.25, -0.38))
    s.k(0.47, root=(-20, 28, 4), p=(-0.03, -0.35, -0.40), rf=(0.65, 0, 0.3), lf=(-0.55, 0, -0.65),
        ra=W(0.55, 0.15, -0.8), la=W(-0.25, -0.45, -0.85), head=(-11, 8))             # = UPPERCUT LOAD
    # ---------------- 3. LEFT UPPERCUT (user): deepest dip, then drive up, body rises and leans back
    s.hit()
    s.k(0.06, root=(-24, 32, 6), p=(-0.04, -0.45, -0.30), la=W(-0.2, -0.35, -0.92), ra=W(0.55, 0.12, -0.8),
        lf=(-0.55, 0, -0.7), rf=(0.65, 0, 0.3), head=(-14, 9))
    s.k(0.08, root=(-25, 33, 6), p=(-0.04, -0.50, -0.30))
    s.k(0.11, root=(-8, 5, 0), p=(0, -0.25, -0.45), la=W(0.55, -0.3, -0.6), ra=W(0.4, 0.25, -0.85), head=(-6, 1))
    s.k(0.14, "sharp", True, root=(7, -22, -3), p=(0.02, 0.10, -0.58), rf=(0.65, 0.15, 0.3),
        la=W(0.55, -0.06, 0.83), ra=W(-0.15, 0.4, -0.9), head=(5, -7))
    s.k(0.17, root=(10, -27, -4), p=(0.03, 0.15, -0.62), la=W(0.42, -0.08, 0.9), head=(7, -9))
    s.k(0.23, "stop", root=(6, -23, -3), p=(0.02, 0.06, -0.58), rf=(0.65, 0, 0.3), la=W(0.52, -0.06, 0.85), head=(4, -7))
    s.k(0.47, root=(-4, -40, 0), p=(0, 0, -0.40), la=W(0.5, 0.1, -0.82), ra=W(-0.1, 0.6, -0.8),
        lf=(-0.35, 0, -0.5), rf=(0.65, 0, 0.2), head=(-2, -20))                        # = SPIN LOAD (turning right)
    # ---------------- 4. SPINNING BACK KICK: pivot on the LEFT foot, the body orbits that leg (R6's root joint is the
    # torso centre, so p is solved to keep the left hip over the planted foot), back to the target, right leg drives
    # straight back into it, then the spin continues to face front again (-360).
    s.hit()
    LF = (0.2, 0, -0.5)          # pivot foot steps across a little so the kick lands on centre line
    def spin(dt, mode, yaw, pitch, rf, arms_f, head, contact=False, hip_y=-1.05, rf_dir=None):
        root = (pitch, yaw, 0)
        p = spin_p(root, LF, hip_y)
        if rf_dir is not None: rf = kick_foot(1, root, p, rf_dir)
        elif not isinstance(rf, tuple): rf = under_hip(1, root, p, rf, 0.35)   # lifted foot tucked under its hip
        f, r, u = arms_f
        s.k(dt, mode, contact, root=root, p=p, hip=1.0, lf=LF, rf=rf,
            ra=Wy(yaw, f, r, u), la=Wy(yaw, f, -r, u), head=head)
    spin(0.07, "auto", -95, 2, 0.6, (0.55, 0.3, -0.78), (-5, -150))
    spin(0.12, "auto", -160, 20, 1.0, (0.45, 0.45, -0.77), (5, -225))
    spin(0.155, "sharp", -180, 38, None, (0.35, 0.35, -0.87), (12, -250), contact=True, hip_y=-1.15, rf_dir=W(1, 0.45, 0.22))
    spin(0.185, "auto", -183, 42, None, (0.35, 0.35, -0.87), (14, -252), hip_y=-1.18, rf_dir=W(1, 0.45, 0.27))
    spin(0.24, "stop", -181, 40, None, (0.35, 0.35, -0.87), (13, -251), hip_y=-1.16, rf_dir=W(1, 0.45, 0.24))
    spin(0.46, "auto", -180, 38, None, (0.35, 0.35, -0.87), (12, -250), hip_y=-1.15, rf_dir=W(1, 0.45, 0.22))   # held kick
    spin(0.57, "auto", -235, 12, 0.7, (0.45, 0.4, -0.8), (2, -295))
    s.k(0.70, root=(-5, -320, 0), p=(0, 0, -0.1), hip=1.0, rf=(0.5, 0, 0.1), lf=(-0.5, 0, -0.2),
        ra=Wy(-320, 0.4, 0.15, -0.9), la=Wy(-320, 0.4, -0.15, -0.9), head=(-2, -348))
    s.k(0.85, "stop", **{**NEUTRAL, "root": (0, -360, 0), "head": (0, -360), "hip": (1.0,)})
    return s.end()

COMBOS = {"AoiTodo": todo, "YukiTsukumo": yuki}


def export(path):
    """bake both combos (keys the rig as a side effect) and write {cls: {cuts, hits, frames}} with integer frames."""
    import json
    out = {}
    for cls, fn in COMBOS.items():
        track, cuts, hits = fn()
        rows = K.bake(track, cuts[-1])
        fc = [int(round(c * K.FPS)) for c in cuts]
        fh = [int(round((h + K.ARM_LAG) * K.FPS)) for h in hits]   # the fist lands ARM_LAG after the torso
        out[cls] = {"cuts": fc, "hits": fh,
                    "frames": [[round(v) if i not in (3, 4, 5) else round(v, 2) for i, v in enumerate(r)] for r in rows]}
    with open(path, "w") as f: json.dump(out, f)
    return {c: (v["cuts"], v["hits"], len(v["frames"])) for c, v in out.items()}
