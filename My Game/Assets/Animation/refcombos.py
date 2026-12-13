
# refcombos.py -- the two reference M1 videos the user sent on 2026-12-08 (session 30), copied on the Blender R6 rig.
# Video A = 4ac5f3e3-2026-12-08_20-20-48.mp4 (no glow, street map, 4 separate presses: windmill smashes + spin hook)
# Video B = 7ab5d627-2026-12-08_20-21-13.mp4 (cyan glow on the hitting limb, one flowing 4-hit chain)
# Keys sit at the VIDEO's own timestamps (frame = (t - T0) * 30, fractional), so the timing is copied 1:1.
#
# HOW LIMBS ARE AUTHORED (v2): limbs are given as WORLD directions read straight off the footage,
#   W(f, r, u):  f = toward the target/camera (character forward), r = character's right (screen-left in the
#   videos, the camera is in front), u = up.  The rig solves the local joint angles exactly (solve_limb), so a
#   bent + twisted torso never throws the arm off where the video has it. Head: H(pitch, yaw) = where the face
#   looks in world (it is counter-rotated against the torso automatically).
# Root stays in RigAnimator convention: (X- = bend forward, Y+ = turn left, Z+ = lean left, p = studs offset).
import math
import r6_anim as A
from mathutils import Vector

def W(f, r, u): return ("w", f, r, u)
def H(pitch=0, yaw=0): return ("h", pitch, yaw)
REST = {"rarm": W(0, 0, -1), "larm": W(0, 0, -1), "rleg": W(0, 0, -1), "lleg": W(0, 0, -1), "neck": H(0, 0)}
IDLE = {"root": (0, 0, 0, (0, 0, 0)), **REST}

def P(root=(0, 0, 0), p=(0, 0, 0), **limbs):
    d = {"root": (*root, p), **REST}
    d.update(limbs)
    return d

def solve_limb(world, Rroot):
    """world dir (f,r,u) -> local (X,0,Z) for a limb whose rest points down; Rroot = parent rotation (roblox)."""
    _, f, r, u = world
    w = Vector((r, u, -f)).normalized()            # roblox: x right, y up, -z forward
    d = Rroot.transposed() @ w
    Z = math.degrees(math.asin(max(-1, min(1, d.x))))
    X = math.degrees(math.atan2(-d.z, -d.y))
    return (X, 0, Z)

def solve_neck(h, Rroot):
    _, pitch, yaw = h
    M = Rroot.transposed() @ A.R(pitch, yaw, 0)
    e = M.to_euler('ZYX')
    return (math.degrees(e.x), math.degrees(e.y), math.degrees(e.z))

def resolve(pose):
    r = pose["root"]
    Rroot = A.R(*r[:3])
    out = {"root": r}
    for n in ("rarm", "larm"):
        v = pose[n]
        out[n] = solve_limb(v, Rroot) if v[0] == "w" else v
    for n in ("rleg", "lleg"):                     # legs are upright-relative (HRP space)
        v = pose[n]
        out[n] = solve_limb(v, A.R(0, 0, 0)) if v[0] == "w" else v
    v = pose["neck"]
    out["neck"] = solve_neck(v, Rroot) if v[0] == "h" else v
    return out

def mirror(pose):
    r = pose["root"]; p = r[3]
    def m(v):
        if v[0] == "w": return ("w", v[1], -v[2], v[3])
        if v[0] == "h": return ("h", v[1], -v[2])
        return (v[0], -v[1], -v[2])
    return {"root": (r[0], -r[1], -r[2], (-p[0], p[1], p[2])), "neck": m(pose["neck"]),
            "rarm": m(pose["larm"]), "larm": m(pose["rarm"]), "rleg": m(pose["lleg"]), "lleg": m(pose["rleg"])}

STANCE = dict(lleg=W(0.18, -0.08, -1), rleg=W(-0.2, 0.08, -1))         # small split stance
LUNGE_L = dict(lleg=W(0.55, -0.1, -1), rleg=W(-0.65, 0.1, -1))          # left foot forward, right leg kicked back
LUNGE_R = dict(rleg=W(0.55, 0.1, -1), lleg=W(-0.65, -0.1, -1))

# ---------------------------------------------------------------- VIDEO B: one flowing chain (cyan glow)
B_T0 = 0.80
B_KEYS = [
    (0.80, IDLE, "smooth"),
    # HIT 1: left overhand down-strike. L arm cocks up/back by the head, R arm drops forward as a guard,
    # then the body folds forward (top of head shows) and the left fist drives down-forward at the target.
    (0.88, P((-4, 12, -6), (0, -0.1, 0.05), rarm=W(0.3, 0.2, -1), larm=W(0.3, -0.8, 0.5), neck=H(0, 4), **STANCE), "smooth"),
    (0.97, P((-14, 28, -12), (0, -0.25, 0.15), rarm=W(0.8, 0.3, -0.6), larm=W(-0.4, -0.3, 1), neck=H(-4, 8), **STANCE), "in"),
    (1.02, P((-24, 8, -6), (0, -0.38, -0.1), rarm=W(0.84, 0.25, 0.5), larm=W(1, -0.25, -0.1), neck=H(-20, 2), **STANCE), "snap"),
    (1.05, P((-54, -30, 4), (0, -0.66, -0.65), rarm=W(0.84, 0.2, 0.5), larm=W(1, 0.15, -0.8), neck=H(-60, -6), **LUNGE_L), "drift"),
    (1.15, P((-57, -33, 5), (0, -0.72, -0.75), rarm=W(0.84, 0.22, 0.5), larm=W(1, 0.2, -0.9), neck=H(-62, -7), **LUNGE_L), "smooth"),
    (1.20, P((-34, -14, 5), (0, -0.5, -0.5), rarm=W(0.5, 0.75, -0.45), larm=W(0.6, -0.4, -0.8), neck=H(-30, -3), **LUNGE_L), "smooth"),
    (1.27, P((-12, 10, 6), (0, -0.3, -0.2), rarm=W(0.4, 0.75, -0.55), larm=W(0.3, -0.6, -0.7), neck=H(-6, 2), **STANCE), "smooth"),
    (1.42, P((-3, 2, 1), (0, -0.08, 0), rarm=W(0.15, 0.15, -1), larm=W(0.15, -0.15, -1)), "smooth"),
    # HIT 2: right overhand. R arm winds high over/behind the head while the body folds & turns right,
    # snaps forward (points at the target), drives down-forward, then KEEPS SWEEPING across the waist to the left.
    (1.48, P((-6, -10, 3), (0, -0.12, 0.05), rarm=W(0.5, 0.8, 0.4), larm=W(0.1, -0.2, -1), **STANCE), "smooth"),
    (1.56, P((-28, -75, 6), (0, -0.32, 0.12), rarm=W(-0.1, 0.6, 1), larm=W(0.4, 0.5, -0.8), neck=H(-24, -10), **STANCE), "smooth"),
    (1.625, P((-38, -80, 8), (0, -0.4, 0.15), rarm=W(-0.5, -0.4, 0.9), larm=W(0.4, 0.5, -0.8), neck=H(-34, -14), **STANCE), "in"),
    (1.66, P((-26, 4, 2), (0, -0.42, -0.2), rarm=W(1, 0.4, 0.2), larm=W(0.5, -0.7, -0.3), neck=H(-12, 0), **STANCE), "snap"),
    (1.69, P((-48, 36, -4), (0, -0.64, -0.7), rarm=W(1, 0.35, -0.8), larm=W(0.9, -0.3, -0.3), neck=H(-40, 8), **LUNGE_R), "out"),
    (1.72, P((-44, 46, -5), (0, -0.62, -0.74), rarm=W(0.3, -1, -0.1), larm=W(0.9, -0.15, 0.45), neck=H(-30, 9), **LUNGE_R), "out"),
    (1.75, P((-36, 58, -6), (0, -0.6, -0.78), rarm=W(0.05, -1, 0.15), larm=W(0.9, -0.15, 0.45), neck=H(-20, 10), **LUNGE_R), "drift"),
    (1.85, P((-20, 48, -5), (0, -0.5, -0.7), rarm=W(0.1, -0.95, -0.2), larm=W(0.4, -0.5, -0.4), neck=H(-10, 8), **LUNGE_R), "smooth"),
    (1.97, P((-10, -14, -5), (0, -0.3, -0.25), rarm=W(0.4, 0.3, -0.9), larm=W(0.3, -0.5, -0.8), neck=H(-4, -2), **STANCE), "smooth"),
    # HIT 3: left windmill. L arm up, swings OVER THE HEAD to the right side (body folded forward), whips down
    # to point at the target (2 video frames), lands low-forward, then rises as a backhand up across to the right.
    (2.01, P((-24, -30, -6), (0, -0.34, 0.05), rarm=W(0.6, 0.3, -0.75), larm=W(0.1, -0.6, 0.8), neck=H(-20, -6), **STANCE), "smooth"),
    (2.08, P((-45, -28, -5), (0, -0.42, 0.08), rarm=W(0.5, -0.6, -0.6), larm=W(-0.2, 0.1, 1), neck=H(-50, -6), lleg=W(0.1, -0.6, -0.8), rleg=W(-0.2, 0.1, -1)), "smooth"),
    (2.14, P((-44, -24, -4), (0, -0.45, 0.1), rarm=W(0.5, -0.6, -0.6), larm=W(-0.1, 1, 0.25), neck=H(-55, -6), lleg=W(0.1, -0.65, -0.75), rleg=W(-0.2, 0.1, -1)), "in"),
    (2.185, P((-18, 12, 0), (0, -0.45, -0.15), rarm=W(1, 0.3, 0), larm=W(1, -0.3, -0.2), neck=H(-8, 2), **STANCE), "snap"),
    (2.22, P((-44, -34, 4), (0, -0.66, -0.7), rarm=W(0.7, 0.6, 0.3), larm=W(0.9, 0.05, 0.2), neck=H(-30, -8), **LUNGE_L), "drift"),
    (2.265, P((-46, -36, 4), (0, -0.68, -0.75), rarm=W(0.7, 0.62, 0.3), larm=W(0.9, 0.08, 0.15), neck=H(-32, -8), **LUNGE_L), "out"),
    (2.34, P((-22, -46, 8), (0, -0.5, -0.65), rarm=W(-0.2, 0.5, -0.8), larm=W(0.55, 0.75, 0.6), neck=H(-10, -10), **LUNGE_L), "drift"),
    (2.44, P((-12, -40, 4), (0, -0.35, -0.3), rarm=W(0.7, 0.65, 0.2), larm=W(0.75, 0.45, -0.35), neck=H(-6, -8), **STANCE), "smooth"),
    # HIT 4 (finisher): R arm cocked up-forward-out and HELD (anticipation ~0.15 s), drops, then a horizontal
    # hook sweeps across the waist and FREEZES ~0.45 s with the torso turned 90 deg left, face still on target,
    # right leg braced out wide, left arm flung up behind.
    (2.50, P((-10, -22, 6), (0, -0.35, 0.05), rarm=W(0.6, 0.6, 0.8), larm=W(0.1, -0.3, -1), neck=H(-4, -4), **STANCE), "smooth"),
    (2.62, P((-12, -26, 8), (0, -0.4, 0.1), rarm=W(0.55, 0.65, 0.85), larm=W(0.1, -0.3, -1), neck=H(-5, -5), **STANCE), "in"),
    (2.665, P((-18, 10, 2), (0, -0.5, -0.2), rarm=W(0.8, 0.45, -0.1), larm=W(0, -0.4, -1), neck=H(-8, 2),
             lleg=W(0.1, -0.15, -1), rleg=W(0.1, 0.25, -1)), "snap"),
    (2.75, P((-10, 88, -6), (0, -0.72, -0.45), rarm=W(0.05, -1, 0.2), larm=W(-0.5, 0.6, 0.5), neck=H(-8, 10),
             lleg=W(-0.1, -0.2, -1), rleg=W(0.35, 0.45, -1)), "drift"),
    (3.20, P((-11, 91, -7), (0, -0.75, -0.5), rarm=W(0.03, -1, 0.18), larm=W(-0.52, 0.62, 0.52), neck=H(-9, 11),
             lleg=W(-0.1, -0.2, -1), rleg=W(0.36, 0.46, -1)), "smooth"),
    (3.30, P((-8, 40, 0), (0, -0.45, -0.25), rarm=W(0.4, -0.4, -0.8), larm=W(0.1, -0.3, -1), neck=H(-4, 4),
             lleg=W(0, -0.15, -1), rleg=W(0.2, 0.3, -1)), "smooth"),
    (3.47, IDLE, "smooth"),
]
B_HITS = [1.05, 1.69, 2.22, 2.75]
B_CUTS = [0.80, 1.45, 1.99, 2.46, 3.47]

# ---------------------------------------------------------------- VIDEO A: windmill smashes (4 separate presses)
A_T0 = 2.00
H1 = [   # right arm: out, up, back OVER the top (full windmill circle) with the body leaning hard away from it,
         # then smashes down-forward as the body FOLDS ~80 deg (only the hat crown shows), head going with the torso
    (2.03, IDLE, "smooth"),
    (2.07, P((-3, 8, 4), (0, -0.06, 0.03), rarm=W(0.25, 0.55, -0.8), larm=W(0.1, -0.15, -1), **STANCE), "smooth"),
    (2.10, P((-8, 22, 15), (0, -0.18, 0.1), rarm=W(0.4, 0.9, 0.1), larm=W(0.6, 0.0, -0.8), neck=H(-4, 4), **STANCE), "smooth"),
    (2.135, P((-14, 30, 32), (0, -0.27, 0.15), rarm=W(-0.1, 0.5, 0.9), larm=W(0.8, -0.1, -0.5), neck=H(-10, 8), **STANCE), "smooth"),
    (2.20, P((-35, 10, 20), (0, -0.45, 0.1), rarm=W(-0.7, 0.2, 0.7), larm=W(0.8, -0.3, -0.5), neck=H(-30, 2), **STANCE), "in"),
    (2.28, P((-78, -24, -8), (0, -0.95, -0.6), rarm=W(0.55, 0.15, -0.8), larm=W(-0.3, -0.5, -0.8), neck=H(-75, -6), **LUNGE_R), "drift"),
    (2.43, P((-82, -27, -10), (0, -1.0, -0.7), rarm=W(0.5, 0.18, -0.85), larm=W(-0.32, -0.5, -0.8), neck=H(-80, -7), **LUNGE_R), "smooth"),
    (2.55, P((-20, -6, 0), (0, -0.35, -0.25), rarm=W(0.3, 0.7, -0.6), larm=W(0.3, -0.7, -0.6), neck=H(-12, 0), **STANCE), "smooth"),
    (2.67, IDLE, "smooth"),
]
def shift(keys, dt): return [(t + dt, pose, e) for (t, pose, e) in keys]
H2 = [(t, mirror(p), e) for (t, p, e) in shift(H1, 0.737)]          # same smash with the LEFT arm (impact 3.017)
H3 = [   # windmill over the top (leaning away), then a LOW horizontal sweep across the front that folds into a
         # compact crouch: head down, arms tucked in front
    (3.53, IDLE, "smooth"),
    (3.57, P((-4, 14, 8), (0, -0.1, 0.05), rarm=W(0.5, 0.85, 0.3), larm=W(0.1, -0.2, -1), **STANCE), "smooth"),
    (3.65, P((-24, 30, 30), (0, -0.35, 0.15), rarm=W(-0.4, 0.3, 1), larm=W(0.7, 0, -0.7), neck=H(-14, 6), **STANCE), "in"),
    (3.71, P((-40, -10, 10), (0, -0.6, 0), rarm=W(0.6, 0.9, 0), larm=W(0.6, -0.6, -0.5), neck=H(-30, -2), **STANCE), "snap"),
    (3.77, P((-65, 52, -6), (0, -1.1, -0.5), rarm=W(0.5, -1, -0.25), larm=W(0.4, -0.6, -0.7), neck=H(-60, 10), **LUNGE_R), "drift"),
    (3.93, P((-72, 56, -6), (0, -1.15, -0.55), rarm=W(0.6, -0.3, -0.75), larm=W(0.6, 0.3, -0.75), neck=H(-70, 11), **LUNGE_R), "smooth"),
    (4.07, P((-12, 10, 0), (0, -0.35, -0.2), rarm=W(0.3, 0.6, -0.7), larm=W(0.3, -0.6, -0.7), neck=H(-6, 2), **STANCE), "smooth"),
    (4.17, IDLE, "smooth"),
]
H4 = [   # finisher: coil RIGHT (back half-turned to the target), unwind left into a SPINNING LEFT BACKFIST:
         # the left arm whips round and ends straight out at head height (side-on, lunged), right arm pulled back.
         # FREEZE ~0.7 s. (Side-on to the left, the left shoulder is the far one: that is why the arm reads at head height.)
    (4.35, IDLE, "smooth"),
    (4.40, P((-14, -60, 6), (0, -0.4, 0.1), rarm=W(0.2, 0.9, -0.3), larm=W(0.6, -0.7, -0.2), neck=H(-6, -20), **STANCE), "smooth"),
    (4.47, P((-24, -110, 8), (0, -0.6, 0.15), rarm=W(-0.3, 0.8, -0.5), larm=W(0.8, 0.2, -0.4), neck=H(-10, -40), **STANCE), "in"),
    (4.53, P((-30, -10, 4), (0, -0.75, -0.4), rarm=W(-0.4, 0.6, -0.6), larm=W(0.8, 0.3, -0.5), neck=H(-16, -4), **LUNGE_R), "snap"),
    (4.60, P((-12, 70, -10), (0, -0.6, -1.1), rarm=W(-0.6, 0.6, -0.5), larm=W(0.4, -0.9, 0.4), neck=H(-6, 20), **LUNGE_R), "drift"),
    (4.67, P((-10, 84, -12), (0, -0.58, -1.25), rarm=W(-0.7, 0.5, -0.5), larm=W(0.25, -1, 0.42), neck=H(-5, 70), **LUNGE_R), "lin"),
    (5.33, P((-12, 86, -12), (0, -0.62, -1.3), rarm=W(-0.72, 0.5, -0.5), larm=W(0.24, -1, 0.4), neck=H(-6, 72), **LUNGE_R), "smooth"),
    (5.47, P((-8, 30, -2), (0, -0.35, -0.7), rarm=W(0.3, 0.6, -0.7), larm=W(0.3, -0.6, -0.7), neck=H(-3, 8), **STANCE), "smooth"),
    (5.63, IDLE, "smooth"),
]
A_KEYS = H1 + H2 + H3 + H4
A_HITS = [2.28, 3.017, 3.77, 4.60]
A_CUTS = [2.03, 2.70, 3.53, 4.35, 5.63]

def build(keys, t0):
    A.clear_anim()
    for (t, pose, ease) in keys:
        A.key((t - t0) * 30, resolve(pose), ease)
    return keys

def video_b():
    build(B_KEYS, B_T0)
    return [round((c - B_T0) * 30) for c in B_CUTS], [round((h - B_T0) * 30) for h in B_HITS]

def video_a():
    build(A_KEYS, A_T0)
    return [round((c - A_T0) * 30) for c in A_CUTS], [round((h - A_T0) * 30) for h in A_HITS]


# ---------------------------------------------------------------- GAME VERSION of video A (Rule 13: M1s must flow)
# The clip returns to idle between presses. For the game the four hits are chained: each hit's recovery pose
# flows straight into the next wind-up in 0.1 s (no reset). Moves and timing inside each hit are unchanged.
def a_flow_keys():
    parts = [[k for k in H if k[1] is not IDLE] for H in (H1, H2, H3)] + [[k for k in H4 if k[1] is not IDLE or k[0] > 5]]
    out, shifts, t_end = [], [], None
    for ks in parts:
        dt = 0.0 if t_end is None else (t_end + 0.10) - ks[0][0]
        shifts.append(dt)
        out += [(t + dt, p, e) for (t, p, e) in ks]
        t_end = ks[-1][0] + dt if ks[-1][1] is not IDLE else ks[-2][0] + dt
    return out, shifts

def video_a_flow():
    keys, sh = a_flow_keys()
    t0 = keys[0][0]
    build(keys, t0)
    rec = [2.55 + sh[0], 3.287 + sh[1], 4.07 + sh[2]]          # recovery poses = clip boundaries
    cuts = [t0] + rec + [keys[-1][0]]
    hits = [h + d for h, d in zip(A_HITS, sh)]
    return [round((c - t0) * 30) for c in cuts], [round((h - t0) * 30) for h in hits]
