# refcombos3.py -- v3 of the Todo (cyan) / Yuki (purple) M1 copies, after the user's review (2026-12-09 00:00):
#   "We need the torso/whole body to turn with the hits like they have some weight ... just my arms are moving"
#   "yukis last m1 is completely broken its returning to a weird position" / "3rd yuki m1 needs to be a uppercut"
#   "The hands are also randomly raising up for no reason"
#   "Todo ... number 1 looks more like a slap let the arm swing out and crash into the target infront of him same with
#    2 and 3. 4 of todo looks like it wants to be a punch but turns into a floruish downslam kick."
#   Rule 15: ALWAYS MAKE THE MOVEMENTS FLOW WITH OTHER BODY PARTS.
#
# What changed vs refcombos2 (the WEIGHT pass):
#   * Legs now TWIST WITH THE TORSO (hip pivot): every leg key carries a yaw = HIP * root yaw, so the hips turn with
#     the punch instead of the torso screwing round on frozen legs. Spins use HIP = 1 (the whole body turns) - this is
#     what broke Yuki's back kick (torso turned 180 while the legs stayed facing forward).
#   * The body STEPS IN: root moves forward 0.5-1 stud on contact and sinks (p.y), then settles.
#   * Counter-motion: the non-punching arm pulls back to the hip as the punch lands (no raised guard hands).
#   * Overshoot + settle after contact (follow-through), head follows the torso ~35 % (eyes stay on the target).
#   * Hooks crash INTO the target in front (fist ends forward), they do not sweep past to the side (that read as a slap).
import math
import refcombos as RC
from refcombos import W, H, IDLE, STANCE, solve_limb, solve_neck
import r6_anim as A

def F(n): return n / 60.0
HIP = 0.8            # how much the legs follow the torso yaw on normal hits
HEAD = 0.35          # how much the head follows the torso yaw (rest stays on the target)

def P(root=(0, 0, 0), p=(0, 0, 0), hip=HIP, head=HEAD, pitch=None, **limbs):
    """pose with automatic weight: legs twist with the torso, head follows partly. limbs as in refcombos (W/H)."""
    d = {"root": (*root, p), "rarm": W(0.08, 0.12, -1), "larm": W(0.08, -0.12, -1),
         "rleg": W(0.02, 0.04, -1), "lleg": W(0.02, -0.04, -1), "_hip": hip}
    yaw = root[1]
    d["neck"] = H(pitch if pitch is not None else 0.25 * min(0, root[0]), head * yaw)
    d.update(limbs)
    return d

def resolve(pose):
    r = pose["root"]
    Rroot = A.R(*r[:3])
    out = {"root": r}
    for n in ("rarm", "larm"):
        v = pose[n]
        out[n] = solve_limb(v, Rroot) if v[0] == "w" else v
    tw = pose.get("_hip", HIP) * r[1]
    Rt = A.R(0, tw, 0)
    for n in ("rleg", "lleg"):                     # legs: upright-relative, twisted with the hips
        v = pose[n]
        X, _, Z = solve_limb(v, Rt)
        M = Rt @ A.R(X, 0, Z)
        e = M.to_euler('ZYX')
        out[n] = (math.degrees(e.x), math.degrees(e.y), math.degrees(e.z))
    v = pose["neck"]
    out["neck"] = solve_neck(v, Rroot) if v[0] == "h" else v
    return out

def mirror(pose):
    m = RC.mirror(pose)
    m["_hip"] = pose.get("_hip", HIP)
    return m

def build_keys(keys, t0):
    A.clear_anim()
    for (t, pose, ease) in keys:
        A.key((t - t0) * 30, resolve(pose), ease)

LUNGE_L = dict(lleg=W(0.4, -0.08, -1), rleg=W(-0.45, 0.08, -1))     # left foot forward (right-hand power shots)
LUNGE_R = dict(rleg=W(0.4, 0.08, -1), lleg=W(-0.45, -0.08, -1))
LOW_GUARD = dict(rarm=W(0.55, 0.12, -0.7), larm=W(0.55, -0.12, -0.7))   # fists low in front, never raised

# ============================================================ AOI TODO (cyan)
def todo_hook_r(s, big=False):
    """right hook that swings OUT wide and CRASHES into the target in front (video top view 229-261).
    big = hit 4: a heavy full-body straight-hook, longer hold, NO leg flourish."""
    k = 1.3 if big else 1.0
    keys = [
        (F(s), P((-2, -8, 0), rarm=W(-0.05, 0.55, -0.8), larm=W(0.45, -0.08, -0.75), **STANCE), "snap"),
        # wind-up: weight shifts back onto the right foot, shoulders + hips turn right, arm swings out wide
        (F(s + 4), P((-3, -24 * k, -3), (0.05, -0.04, 0.15), rarm=W(-0.3, 0.92, -0.2), larm=W(0.6, -0.05, -0.6), **STANCE), "out"),
        (F(s + 11), P((-4, -32 * k, -4), (0.08, -0.08, 0.22 * k), rarm=W(-0.42, 0.88, -0.05), larm=W(0.65, 0, -0.5), **STANCE), "in"),
        # release: hips lead, the arm comes round level at shoulder height
        (F(s + 13), P((-8, -4, 0), (0.02, -0.12, 0), rarm=W(0.45, 0.85, 0.02), larm=W(0.4, -0.2, -0.8), **LUNGE_L), "lin"),
        # CONTACT: fist lands on the target in front, body stepped in + sunk, left arm snaps back to the hip
        (F(s + 15), P((-14 * k, 32 * k, 5), (-0.05, -0.22 * k, -0.6 * k), rarm=W(0.97, -0.18, 0.06), larm=W(-0.15, -0.35, -0.9), **LUNGE_L), "snap"),
        (F(s + 18), P((-16 * k, 38 * k, 6), (-0.06, -0.25 * k, -0.68 * k), rarm=W(0.95, -0.27, 0.02), larm=W(-0.2, -0.35, -0.9), **LUNGE_L), "drift"),
    ]
    if big:
        keys += [
            (F(s + 36), P((-18, 46, 7), (-0.06, -0.3, -0.85), rarm=W(0.95, -0.25, 0.0), larm=W(-0.2, -0.35, -0.9), **LUNGE_L), "smooth"),
            (F(s + 46), P((-8, 22, 2), (-0.03, -0.12, -0.5), **LOW_GUARD, **LUNGE_L), "smooth"),
            (F(s + 55), P((-3, 6, 0), (0, -0.04, -0.2), rarm=W(0.3, 0.12, -0.9), larm=W(0.3, -0.12, -0.9), **STANCE), "smooth"),
            (F(s + 63), IDLE, "smooth"),
        ]
    else:
        keys += [
            (F(s + 22), P((-13, 33, 4), (-0.04, -0.2, -0.6), rarm=W(0.9, -0.2, -0.05), larm=W(-0.1, -0.3, -0.9), **LUNGE_L), "smooth"),
            (F(s + 27), P((-7, 16, 2), (-0.02, -0.1, -0.42), **LOW_GUARD, **LUNGE_L), "out"),
            (F(s + 32), P((-5, 10, 1), (-0.01, -0.07, -0.35), rarm=W(0.5, 0.12, -0.75), larm=W(0.5, -0.12, -0.75), **STANCE), "smooth"),
        ]
    return keys

def todo_wide_l(s):
    """hit 3: the LEFT arm swings far out to the side, then the whole body whips round and it crashes into the
    target in front, with a hard lean to the right (front view 2046-2054)."""
    return [
        (F(s), P((-2, 8, 0), larm=W(-0.05, -0.55, -0.8), rarm=W(0.45, 0.08, -0.75), **STANCE), "snap"),
        (F(s + 6), P((-3, 28, 3), (-0.05, -0.04, 0.15), larm=W(-0.25, -0.95, -0.05), rarm=W(0.6, 0.05, -0.6), **STANCE), "out"),
        (F(s + 13), P((-4, 38, 4), (-0.08, -0.08, 0.22), larm=W(-0.4, -0.9, 0.05), rarm=W(0.65, 0, -0.5), **STANCE), "in"),
        (F(s + 15), P((-10, 0, -2), (-0.02, -0.14, 0), larm=W(0.5, -0.85, 0.02), rarm=W(0.4, 0.2, -0.8), **LUNGE_R), "lin"),
        (F(s + 17), P((-18, -42, -10), (0.08, -0.3, -0.75), larm=W(0.96, 0.2, 0.0), rarm=W(-0.15, 0.35, -0.9), **LUNGE_R), "snap"),
        (F(s + 20), P((-20, -48, -12), (0.1, -0.33, -0.82), larm=W(0.94, 0.28, -0.05), rarm=W(-0.2, 0.35, -0.9), **LUNGE_R), "drift"),
        (F(s + 24), P((-16, -40, -9), (0.08, -0.28, -0.75), larm=W(0.88, 0.2, -0.12), rarm=W(-0.1, 0.3, -0.9), **LUNGE_R), "smooth"),
        (F(s + 29), P((-7, -18, -3), (0.03, -0.12, -0.5), **LOW_GUARD, **LUNGE_R), "out"),
        (F(s + 34), P((-5, -10, -1), (0.01, -0.07, -0.4), rarm=W(0.5, 0.12, -0.75), larm=W(0.5, -0.12, -0.75), **STANCE), "smooth"),
    ]

def todo_hits():
    h1 = todo_hook_r(229)
    h2 = [(t + F(35), mirror(p), e) for (t, p, e) in todo_hook_r(229)]
    h3 = todo_wide_l(300)
    h4 = todo_hook_r(336, big=True)
    return [h1, h2, h3, h4], [F(244), F(279), F(317), F(351)]

# ============================================================ YUKI TSUKUMO (purple)
def yuki_hits():
    h1 = [  # LEFT straight: hips + shoulders load left, left fist chambers at the hip, then the whole body drives it
        (F(71), P((-2, 6, 0), larm=W(0.25, -0.35, -0.85), rarm=W(0.45, 0.08, -0.75), **STANCE), "snap"),
        (F(75), P((-3, 30, -2), (-0.05, -0.05, 0.15), larm=W(-0.45, -0.55, -0.65), rarm=W(0.7, 0.12, -0.4), **STANCE), "out"),
        (F(80), P((-4, 38, -3), (-0.07, -0.08, 0.2), larm=W(-0.55, -0.5, -0.6), rarm=W(0.72, 0.1, -0.35), **STANCE), "in"),
        (F(82), P((-7, 6, 0), (0, -0.12, -0.1), larm=W(0.45, -0.4, -0.35), rarm=W(0.5, 0.2, -0.6), **LUNGE_R), "lin"),
        (F(84), P((-13, -30, -3), (0.05, -0.18, -0.55), larm=W(1, 0.15, 0.05), rarm=W(-0.15, 0.35, -0.9), **LUNGE_R), "snap"),
        (F(88), P((-15, -35, -4), (0.06, -0.2, -0.62), larm=W(0.98, 0.2, 0.02), rarm=W(-0.2, 0.35, -0.9), **LUNGE_R), "drift"),
        (F(93), P((-11, -26, -2), (0.04, -0.15, -0.55), larm=W(0.9, 0.12, -0.1), rarm=W(-0.05, 0.3, -0.9), **LUNGE_R), "smooth"),
        (F(97), P((-6, -12, -1), (0.02, -0.08, -0.4), **LOW_GUARD, **LUNGE_R), "out"),
        (F(101), P((-4, -6, 0), (0.01, -0.05, -0.32), rarm=W(0.5, 0.12, -0.75), larm=W(0.5, -0.12, -0.75), **STANCE), "smooth"),
    ]
    h2 = [  # RIGHT low hook: sinks and coils right, then rips the right fist round into the target's body
        (F(121), P((-3, -6, 0), rarm=W(0.0, 0.5, -0.85), larm=W(0.45, -0.08, -0.75), **STANCE), "snap"),
        (F(125), P((-18, -28, -5), (0.05, -0.3, 0.1), rarm=W(-0.4, 0.65, -0.65), larm=W(0.6, -0.1, -0.55), **STANCE), "out"),
        (F(129), P((-26, -36, -7), (0.07, -0.42, 0.12), rarm=W(-0.45, 0.65, -0.6), larm=W(0.62, -0.08, -0.5), **STANCE), "in"),
        (F(131), P((-20, -8, 0), (0.02, -0.38, -0.1), rarm=W(0.4, 0.82, -0.4), larm=W(0.4, -0.2, -0.8), **LUNGE_L), "lin"),
        (F(134), P((-16, 30, 6), (-0.05, -0.3, -0.6), rarm=W(0.95, -0.15, -0.2), larm=W(-0.15, -0.35, -0.9), **LUNGE_L), "snap"),
        (F(138), P((-17, 36, 7), (-0.06, -0.3, -0.66), rarm=W(0.93, -0.25, -0.22), larm=W(-0.2, -0.35, -0.9), **LUNGE_L), "drift"),
        (F(143), P((-12, 26, 4), (-0.04, -0.22, -0.58), rarm=W(0.85, -0.15, -0.3), larm=W(-0.05, -0.3, -0.9), **LUNGE_L), "smooth"),
        (F(148), P((-6, 12, 1), (-0.02, -0.1, -0.42), **LOW_GUARD, **LUNGE_L), "out"),
        (F(152), P((-4, 6, 0), (-0.01, -0.06, -0.34), rarm=W(0.5, 0.12, -0.75), larm=W(0.5, -0.12, -0.75), **STANCE), "smooth"),
    ]
    h3 = [  # LEFT UPPERCUT (user): dips and coils left, drops the left fist low, then drives up through the legs,
            # body rising and leaning back, fist finishing up in front at the target's chin
        (F(181), P((-3, 6, 0), larm=W(0.2, -0.3, -0.9), rarm=W(0.45, 0.08, -0.75), **STANCE), "snap"),
        (F(184), P((-16, 22, -5), (-0.04, -0.35, 0.1), larm=W(-0.25, -0.4, -0.88), rarm=W(0.6, 0.12, -0.55), **STANCE), "out"),
        (F(189), P((-22, 28, -7), (-0.05, -0.48, 0.12), larm=W(-0.3, -0.35, -0.88), rarm=W(0.62, 0.1, -0.5), **STANCE), "in"),
        (F(191), P((-12, 8, -2), (0, -0.35, -0.15), larm=W(0.55, -0.15, -0.8), rarm=W(0.4, 0.2, -0.8), **LUNGE_R), "lin"),
        (F(195), P((6, -24, 4), (0.04, 0.08, -0.5), larm=W(0.55, 0.12, 0.83), rarm=W(-0.15, 0.35, -0.9), pitch=10, **LUNGE_R), "snap"),
        (F(199), P((9, -28, 5), (0.05, 0.12, -0.55), larm=W(0.45, 0.15, 0.88), rarm=W(-0.2, 0.35, -0.9), pitch=12, **LUNGE_R), "drift"),
        (F(203), P((3, -20, 3), (0.03, 0.02, -0.5), larm=W(0.6, 0.1, 0.4), rarm=W(-0.05, 0.3, -0.9), pitch=5, **LUNGE_R), "smooth"),
        (F(207), P((-4, -10, 0), (0.01, -0.06, -0.38), **LOW_GUARD, **LUNGE_R), "out"),
        (F(211), P((-3, -5, 0), (0, -0.04, -0.3), rarm=W(0.5, 0.12, -0.75), larm=W(0.5, -0.12, -0.75), **STANCE), "smooth"),
    ]
    # FINISHER: spinning back kick. The WHOLE body turns (hip=1: legs turn with the torso), back to the target,
    # torso tips away, right leg drives straight back into the target, hold, then she keeps turning to face front.
    SP = dict(hip=1.0, head=1.0)
    h4 = [
        (F(241), P((-2, 0, 0), rleg=W(0.25, 0.08, -0.95), lleg=W(0, -0.05, -1), **LOW_GUARD, **SP), "snap"),
        (F(245), P((0, -20, 0), (0, 0.05, 0), rleg=W(0.55, 0.15, -0.75), lleg=W(-0.05, -0.05, -1), rarm=W(0.2, 0.6, -0.7), larm=W(0.45, -0.3, -0.75), **SP), "out"),
        (F(249), P((-4, -95, 0), (0, 0.15, -0.05), rleg=W(0.1, 0.55, -0.82), lleg=W(0, -0.05, -1), rarm=W(-0.3, 0.6, -0.7), larm=W(0.3, -0.6, -0.7), **SP), "lin"),
        (F(252), P((-12, -150, 0), (0, 0.15, -0.15), rleg=W(-0.25, 0.4, -0.88), lleg=W(0, -0.05, -1), rarm=W(-0.55, 0.45, -0.7), larm=W(0.55, -0.45, -0.7), **SP), "lin"),
        (F(255), P((-28, -175, 0), (0, 0.05, -0.25), rleg=W(0.3, 0.05, -0.95), lleg=W(-0.05, 0, -1), rarm=W(-0.45, 0.6, -0.65), larm=W(-0.45, -0.6, -0.65), **SP), "in"),
        (F(259), P((-52, -180, 0), (0, -0.2, -0.35), rleg=W(1, 0.05, 0.3), lleg=W(-0.12, 0, -1), rarm=W(-0.4, 0.62, -0.68), larm=W(-0.4, -0.62, -0.68), **SP), "snap"),
        (F(266), P((-56, -180, 0), (0, -0.24, -0.4), rleg=W(1, 0.05, 0.26), lleg=W(-0.12, 0, -1), rarm=W(-0.38, 0.62, -0.7), larm=W(-0.38, -0.62, -0.7), **SP), "smooth"),
        (F(290), P((-54, -181, 0), (0, -0.22, -0.38), rleg=W(0.96, 0.05, 0.22), lleg=W(-0.12, 0, -1), rarm=W(-0.38, 0.6, -0.7), larm=W(-0.38, -0.6, -0.7), **SP), "smooth"),
        # recover: kick leg comes down under her while the body keeps turning the same way to face the target
        (F(295), P((-30, -215, 0), (0, -0.12, -0.3), rleg=W(0.35, 0.08, -0.93), lleg=W(-0.05, 0, -1), rarm=W(-0.1, 0.45, -0.88), larm=W(-0.1, -0.45, -0.88), **SP), "smooth"),
        (F(300), P((-12, -290, 0), (0, -0.05, -0.2), rleg=W(0.05, 0.06, -1), lleg=W(0, -0.05, -1), rarm=W(0.25, 0.2, -0.93), larm=W(0.25, -0.2, -0.93), **SP), "smooth"),
        (F(305), P((-3, -345, 0), (0, 0, -0.08), rarm=W(0.2, 0.12, -0.97), larm=W(0.2, -0.12, -0.97), **SP), "smooth"),
        (F(309), P((0, -360, 0), **SP), "smooth"),
    ]
    return [h1, h2, h3, h4], [F(84), F(134), F(195), F(259)]

def chain(hits, hit_t, gap=F(3)):
    out, cuts, hts, t_end = [], [], [], None
    for ks, ht in zip(hits, hit_t):
        dt = 0.0 if t_end is None else (t_end + gap) - ks[0][0]
        cuts.append(ks[0][0] + dt - (0 if t_end is None else gap))
        if t_end is not None:
            # Rule 13/15: the body does not jump back to the spot it started from - the next hit's snap keeps most
            # of the step-in the previous hit ended with (the root then flows from there)
            prev_p = out[-1][1]["root"][3]
            t0_, p0, e0 = ks[0]
            p0 = dict(p0); r = p0["root"]
            p0["root"] = (r[0], r[1], r[2], tuple(0.75 * a + 0.25 * b for a, b in zip(prev_p, r[3])))
            ks = [(t0_, p0, e0)] + ks[1:]
        out += [(t + dt, p, e) for (t, p, e) in ks]
        hts.append(ht + dt)
        t_end = ks[-1][0] + dt
    cuts.append(t_end)
    return out, cuts, hts

def build(name):
    hits, ht = (todo_hits() if name == "AoiTodo" else yuki_hits())
    first = hits[0][0][0]
    hits[0] = [(first - F(3), IDLE, "lin")] + hits[0]
    keys, cuts, hts = chain(hits, ht)
    t0 = keys[0][0]
    build_keys(keys, t0)
    fr = lambda t: round((t - t0) * 30)
    return [fr(c) for c in cuts], [fr(h) for h in hts], t0, keys

def bake(name, path):
    import json
    cuts, hits, t0, keys = build(name)
    frames = []
    for f in range(0, cuts[-1] + 1):
        s = A.sample(f)
        row = [round(v, 1) for v in s["root"][:3]] + [round(v, 3) for v in s["root"][3:6]]
        for n in ("neck", "rarm", "larm", "rleg", "lleg"):
            row += [round(v, 1) for v in s[n]]
        frames.append(row)
    data = {"cuts": cuts, "hits": hits, "frames": frames}
    with open(path, "w") as fh: json.dump(data, fh)
    return data
