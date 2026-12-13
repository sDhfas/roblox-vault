# refcombos2.py -- second pair of reference videos (2026-12-08 23:33 / 23:34), copied on the Blender R6 rig.
#   c1 = 2026-12-08_23-33-09.mp4 : CYAN trail  -> Aoi Todo   (4 hooks, filmed from top / behind / side / front)
#   c2 = 2026-12-08_23-34-22.mp4 : PURPLE trail -> Yuki Tsukumo (4 punches with Garuda out, front / side / back / top)
# Keys are written at the VIDEO's own 60 fps frame numbers (F = video frame), so timing is copied 1:1.
# Limb directions are WORLD directions read off the footage: W(f, r, u), f = forward (toward the target),
# r = character's right, u = up. Root = (X- bend forward, Y+ turn left, Z+ lean left, p = studs).
# Full frame-by-frame notes: REF - Video M1 Copies 2 (Todo cyan, Yuki purple).md
import refcombos as RC
from refcombos import W, H, P, IDLE, STANCE, mirror
import r6_anim as A

def F(n): return n / 60.0              # video frame -> seconds

ARMS_DN = dict(rarm=W(0.05, 0.12, -1), larm=W(0.05, -0.12, -1))

# ============================================================ AOI TODO (cyan) -- top view c1 frames 226-399
# Every hit: snap the hitting arm out (1 frame), twist the torso AWAY and pull the arm back-out at shoulder height
# (wind-up ~0.2 s), whip it across the front in 2-4 frames (arc trail), hold the follow-through, then a guard
# (one forearm across the chest, the other low in front) until the next press.
TODO_GUARD = dict(rarm=W(0.7, 0.35, 0.25), larm=W(0.8, 0.05, -0.5))   # top view 252-261: both fists low in front, right forearm raised
T_LEGS_R = dict(rleg=W(-0.45, 0.35, -1), lleg=W(0.3, -0.12, -1))       # right foot pushed back-out (front view 1928)

def todo_hook_r(s, big=False):
    """right hook starting at video frame s (hit 1 = 229, hit 4 = 336). big = finisher (deeper lean, long hold)."""
    k = 1.25 if big else 1.0
    out = [
        (F(s), P((0, -10, 0), rarm=W(-0.1, 0.45, -1), larm=W(0.1, -0.1, -1), neck=H(0, 0), **STANCE), "snap"),
        (F(s + 4), P((-2, -30, -4), rarm=W(-0.55, 0.8, 0.0), larm=W(0.35, -0.15, -0.9), neck=H(0, 0), **STANCE), "out"),
        (F(s + 11), P((-3, -38 * k, -5), (0, -0.05, 0.1), rarm=W(-0.7, 0.7, 0.15), larm=W(0.45, -0.25, -0.8), neck=H(0, 0), **STANCE), "in"),
        (F(s + 13), P((-6, -12, -2), (0, -0.1, -0.1), rarm=W(0.4, 1, 0.05), larm=W(0.5, -0.2, -0.8), neck=H(-2, 0), **STANCE), "lin"),
        (F(s + 15), P((-10 * k, 45, 4 * k), (0, -0.15, -0.3 * k), rarm=W(0.6, -0.8, 0.05), larm=W(0.5, 0.1, -0.85), neck=H(-4, 0), **T_LEGS_R), "snap"),
        (F(s + 18), P((-12 * k, 70, 6 * k), (0, -0.2 * k, -0.38 * k), rarm=W(0.15, -1, 0.02), larm=W(0.5, 0.2, -0.85), neck=H(-5, 0), **T_LEGS_R), "drift"),
    ]
    if big:   # finisher: follow-through held ~0.45 s (front view 2092-2142), then a slow recovery
        out += [
            (F(s + 46), P((-15, 74, 9), (0, -0.28, -0.5), rarm=W(0.12, -1, 0.0), larm=W(0.5, 0.25, -0.8), neck=H(-5, 0), **T_LEGS_R), "smooth"),
            (F(s + 52), P((-6, 40, 2), (0, -0.1, -0.2), **TODO_GUARD, neck=H(-3, 0), **STANCE), "smooth"),
            (F(s + 58), P((-2, 14, 0), rarm=W(0.4, -0.1, -0.85), larm=W(0.4, 0.1, -0.85), neck=H(0, 0), **STANCE), "smooth"),
            (F(s + 63), IDLE, "smooth"),
        ]
    else:
        out += [
            (F(s + 21), P((-12, 72, 6), (0, -0.2, -0.38), rarm=W(0.12, -1, 0.0), larm=W(0.5, 0.2, -0.85), neck=H(-5, 0), **T_LEGS_R), "smooth"),
            (F(s + 24), P((-6, 40, 2), (0, -0.1, -0.2), **TODO_GUARD, neck=H(-4, 0), **STANCE), "out"),
            (F(s + 32), P((-5, 36, 2), (0, -0.1, -0.18), rarm=W(0.68, 0.33, 0.22), larm=W(0.8, 0.05, -0.52), neck=H(-3, 0), **STANCE), "smooth"),
        ]
    return out

def todo_wide_l(s):
    """hit 3 (video frame 300): left arm snaps out to the side, held level, then a big body-spinning sweep across
    the front with a hard lean to the right (front view 2046-2054)."""
    return [
        (F(s), P((0, 8, 0), larm=W(-0.05, -0.45, -1), rarm=W(0.1, 0.1, -1), neck=H(0, 0), **STANCE), "snap"),
        (F(s + 6), P((0, -12, 2), larm=W(0.1, -1, 0.05), rarm=W(0.3, 0.2, -0.9), neck=H(0, 0), **STANCE), "out"),
        (F(s + 13), P((-2, -18, 3), larm=W(-0.1, -1, 0.15), rarm=W(0.35, 0.25, -0.85), neck=H(0, 0), **STANCE), "in"),
        (F(s + 15), P((-15, -60, -14), (0, -0.3, -0.4), larm=W(0.85, 0.6, -0.1), rarm=W(-0.3, 0.5, -0.8), neck=H(-8, 0), rleg=W(-0.3, 0.55, -1), lleg=W(0.3, -0.1, -1)), "snap"),
        (F(s + 18), P((-22, -80, -22), (0, -0.42, -0.55), larm=W(0.9, 0.35, -0.45), rarm=W(-0.35, 0.55, -0.75), neck=H(-14, 0), rleg=W(-0.3, 0.6, -1), lleg=W(0.35, -0.1, -1)), "drift"),
        (F(s + 22), P((-20, -78, -20), (0, -0.4, -0.52), larm=W(0.75, 0.6, -0.25), rarm=W(-0.3, 0.5, -0.8), neck=H(-12, 0), rleg=W(-0.3, 0.6, -1), lleg=W(0.35, -0.1, -1)), "smooth"),
        (F(s + 26), P((-6, -40, -2), (0, -0.12, -0.2), rarm=W(0.8, -0.05, -0.5), larm=W(0.7, -0.35, 0.25), neck=H(-4, 0), **STANCE), "out"),
        (F(s + 34), P((-5, -36, -2), (0, -0.1, -0.18), rarm=W(0.8, -0.05, -0.52), larm=W(0.68, -0.33, 0.22), neck=H(-3, 0), **STANCE), "smooth"),
    ]

def todo_hits():
    h1 = todo_hook_r(229)
    h2 = [(t + F(35), mirror(p), e) for (t, p, e) in todo_hook_r(229)]       # hit 2 = mirror, video frame 264
    h3 = todo_wide_l(300)
    h4 = todo_hook_r(336, big=True)
    return [h1, h2, h3, h4], [F(244), F(279), F(316), F(351)]

# ============================================================ YUKI TSUKUMO (purple) -- front view c2 frames 70-303
def yuki_hits():
    h1 = [  # LEFT overhand straight: torso winds LEFT, left fist cocks up behind the head, both fists drive at the target
        (F(71), P((0, 0, 0), larm=W(0, -0.35, -1), rarm=W(0.05, 0.12, -1), neck=H(0, 0)), "snap"),
        (F(73), P((-2, 35, -4), larm=W(-0.6, -0.6, -0.4), rarm=W(0.6, 0.2, -0.7), neck=H(-4, 0), **STANCE), "out"),
        (F(77), P((-6, 55, -6), (0, -0.05, 0.1), larm=W(-0.5, -0.6, 0.6), rarm=W(0.7, -0.1, -0.6), neck=H(-8, 0), **STANCE), "smooth"),
        (F(80), P((-6, 50, -5), (0, -0.05, 0.1), larm=W(-0.3, -0.5, 0.8), rarm=W(0.7, 0.1, -0.5), neck=H(-8, 0), **STANCE), "in"),
        (F(82), P((-4, 5, 0), (0, -0.08, -0.15), larm=W(0.6, -0.5, 0.5), rarm=W(0.8, 0.4, 0.1), neck=H(-6, 0), **STANCE), "lin"),
        (F(84), P((-6, -20, 2), (0, -0.12, -0.4), larm=W(1, 0.15, 0.12), rarm=W(0.9, -0.1, 0.25), neck=H(-6, 0), lleg=W(0.4, -0.1, -1), rleg=W(-0.4, 0.1, -1)), "snap"),
        (F(91), P((-5, -18, 2), (0, -0.12, -0.42), larm=W(1, 0.15, 0.08), rarm=W(0.9, -0.08, 0.2), neck=H(-6, 0), lleg=W(0.4, -0.1, -1), rleg=W(-0.4, 0.1, -1)), "smooth"),
        (F(95), P((-3, -10, 0), (0, -0.06, -0.25), larm=W(0.8, -0.2, -0.5), rarm=W(0.8, 0.3, -0.5), neck=H(-3, 0), **STANCE), "smooth"),
        (F(99), P((-2, -4, 0), (0, -0.03, -0.1), larm=W(0.5, -0.2, -0.85), rarm=W(0.5, 0.2, -0.85), neck=H(0, 0), **STANCE), "smooth"),
    ]
    h2 = [  # RIGHT low hook: drops into a deep twisting crouch, then rips the right fist up and across
        (F(121), P((0, -5, 0), rarm=W(0, 0.4, -1), larm=W(0.1, -0.1, -1), neck=H(0, 0)), "snap"),
        (F(124), P((-25, -30, -15), (0, -0.3, 0), rarm=W(-0.4, 0.5, -0.8), larm=W(0.5, -0.3, -0.7), neck=H(-15, 0), **STANCE), "out"),
        (F(128), P((-50, -45, -30), (0, -0.6, 0.05), rarm=W(-0.5, 0.4, -0.8), larm=W(0.6, -0.6, -0.3), neck=H(-30, 0), rleg=W(-0.3, 0.2, -1), lleg=W(0.4, -0.2, -1)), "smooth"),
        (F(131), P((-30, -20, -10), (0, -0.4, -0.15), rarm=W(0.5, 0.5, -0.7), larm=W(0.6, -0.5, 0.2), neck=H(-18, 0), rleg=W(-0.3, 0.2, -1), lleg=W(0.4, -0.2, -1)), "in"),
        (F(134), P((-15, 25, 8), (0, -0.2, -0.4), rarm=W(0.95, -0.15, -0.3), larm=W(0.6, -0.1, 0.6), neck=H(-8, 0), rleg=W(0.35, 0.1, -1), lleg=W(-0.35, -0.1, -1)), "snap"),
        (F(138), P((-10, 45, 10), (0, -0.15, -0.45), rarm=W(0.6, -0.75, -0.1), larm=W(0.6, -0.35, 0.55), neck=H(-6, 0), rleg=W(0.35, 0.1, -1), lleg=W(-0.35, -0.1, -1)), "drift"),
        (F(142), P((-8, 48, 8), (0, -0.13, -0.42), rarm=W(0.55, -0.8, -0.15), larm=W(0.55, -0.35, 0.45), neck=H(-5, 0), rleg=W(0.35, 0.1, -1), lleg=W(-0.35, -0.1, -1)), "smooth"),
        (F(148), P((-4, 20, 2), (0, -0.05, -0.2), rarm=W(0.4, 0.3, -0.85), larm=W(0.4, -0.3, -0.85), neck=H(-2, 0), **STANCE), "smooth"),
    ]
    h3 = [  # LEFT low punch: folds forward and twists, then unwinds and drives the left fist low at the target
        (F(181), P((0, 5, 0), larm=W(0.4, -0.2, -0.9), rarm=W(0.05, 0.12, -1), neck=H(0, 0)), "snap"),
        (F(184), P((-25, 30, 5), (0, -0.2, 0), larm=W(0.6, -0.2, -0.8), rarm=W(-0.3, 0.4, -0.9), neck=H(-20, 0), **STANCE), "out"),
        (F(188), P((-45, 40, 8), (0, -0.4, 0.05), larm=W(-0.2, -0.3, -0.95), rarm=W(-0.5, 0.3, -0.8), neck=H(-35, 0), rleg=W(0.4, 0.15, -1), lleg=W(-0.3, -0.15, -1)), "smooth"),
        (F(191), P((-25, 15, 2), (0, -0.3, -0.15), larm=W(0.2, -0.3, -0.95), rarm=W(0.5, 0.3, -0.8), neck=H(-20, 0), rleg=W(0.4, 0.15, -1), lleg=W(-0.3, -0.15, -1)), "in"),
        (F(195), P((-10, -25, -4), (0, -0.25, -0.45), larm=W(0.85, 0.15, -0.55), rarm=W(0.85, 0.0, 0.3), neck=H(-8, 0), lleg=W(0.5, -0.1, -1), rleg=W(-0.55, 0.1, -1)), "snap"),
        (F(200), P((-10, -28, -4), (0, -0.25, -0.47), larm=W(0.85, 0.12, -0.5), rarm=W(0.83, 0.0, 0.28), neck=H(-8, 0), lleg=W(0.5, -0.1, -1), rleg=W(-0.55, 0.1, -1)), "smooth"),
        (F(204), P((-4, -10, 0), (0, -0.1, -0.2), larm=W(0.4, -0.2, -0.9), rarm=W(0.5, 0.3, -0.8), neck=H(-3, 0), **STANCE), "smooth"),
    ]
    h4 = [  # FINISHER (user: "yukis is a spinning back kick"): right leg chambers, hop-spin to the right until her
            # BACK faces the target, torso tips away and the right leg drives straight back into the target, long hold,
            # then she finishes the turn and stands
        (F(241), P((0, 0, 0), rleg=W(0.3, 0.1, -1), lleg=W(0, -0.05, -1), **ARMS_DN, neck=H(0, 0)), "snap"),
        (F(245), P((4, -10, 0), (0, 0.1, 0), rleg=W(0.75, 0.1, -0.55), lleg=W(-0.1, -0.05, -1), rarm=W(0.1, 1, 0.05), larm=W(0.1, -1, 0.05), neck=H(0, 0)), "out"),
        (F(249), P((0, -90, 0), (0, 0.3, 0), rleg=W(0.1, 0.5, -0.8), lleg=W(0, -0.05, -1), rarm=W(-0.3, 0.9, 0.1), larm=W(0.3, -0.9, 0.1), neck=H(0, -60)), "lin"),
        (F(252), P((-10, -150, 0), (0, 0.3, -0.1), rleg=W(-0.3, 0.4, -0.85), lleg=W(0, -0.05, -1), rarm=W(-0.6, 0.7, -0.1), larm=W(0.6, -0.7, -0.1), neck=H(-5, -120)), "lin"),
        (F(255), P((-30, -175, 0), (0, 0.15, -0.2), rleg=W(0.35, 0.05, -0.9), lleg=W(-0.05, 0, -1), rarm=W(-0.5, 0.7, -0.5), larm=W(-0.5, -0.7, -0.5), neck=H(-20, -160)), "in"),
        (F(259), P((-55, -180, 0), (0, -0.25, -0.3), rleg=W(1, 0.05, 0.35), lleg=W(-0.15, 0, -1), rarm=W(-0.45, 0.65, -0.6), larm=W(-0.45, -0.65, -0.6), neck=H(-45, -175)), "snap"),
        (F(266), P((-60, -180, 0), (0, -0.28, -0.35), rleg=W(1, 0.05, 0.3), lleg=W(-0.15, 0, -1), rarm=W(-0.4, 0.65, -0.65), larm=W(-0.4, -0.65, -0.65), neck=H(-50, -178)), "smooth"),
        (F(293), P((-57, -182, 0), (0, -0.26, -0.33), rleg=W(0.95, 0.05, 0.25), lleg=W(-0.15, 0, -1), rarm=W(-0.4, 0.62, -0.68), larm=W(-0.4, -0.62, -0.68), neck=H(-48, -180)), "smooth"),
        (F(297), P((-20, -270, 0), (0, -0.05, -0.1), rleg=W(0.1, 0.1, -1), lleg=W(0, -0.05, -1), rarm=W(0.2, 0.4, -0.9), larm=W(0.2, -0.4, -0.9), neck=H(-10, -300)), "smooth"),
        (F(301), P((-4, -350, 0), rarm=W(0.3, 0.2, -0.95), larm=W(0.3, -0.2, -0.95), neck=H(0, -360), **STANCE), "smooth"),
        (F(305), P((0, -360, 0), neck=H(0, -360)), "smooth"),
    ]
    return [h1, h2, h3, h4], [F(84), F(134), F(195), F(259)]

# ============================================================ chaining for the game (Rule 13)
def chain(hits, hit_t, gap=F(3)):
    """Put the hits back to back: each hit's first (snap) key lands `gap` after the previous hit's last key,
    so a recovery pose flows straight into the next wind-up. Returns keys, cut times, hit times."""
    out, cuts, hts, t_end = [], [], [], None
    for ks, ht in zip(hits, hit_t):
        dt = 0.0 if t_end is None else (t_end + gap) - ks[0][0]
        cuts.append(ks[0][0] + dt - (0 if t_end is None else gap))
        out += [(t + dt, p, e) for (t, p, e) in ks]
        hts.append(ht + dt)
        t_end = ks[-1][0] + dt
    cuts.append(t_end)
    return out, cuts, hts

def build(name):
    hits, ht = (todo_hits() if name == "AoiTodo" else yuki_hits())
    first = hits[0][0][0]
    hits[0] = [(first - F(3), IDLE, "lin")] + hits[0]        # start from idle, snap in 3 video frames
    keys, cuts, hts = chain(hits, ht)
    t0 = keys[0][0]
    RC.build(keys, t0)
    fr = lambda t: round((t - t0) * 30)
    return [fr(c) for c in cuts], [fr(h) for h in hts], t0, keys


def bake(name, path):
    """sample the built clip at 30 fps -> json {cuts, hits, frames: [[root x,y,z,px,py,pz, neck, rarm, larm, rleg, lleg]]}"""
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
