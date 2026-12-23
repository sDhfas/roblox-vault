# stiff8.py -- "he still looks very stiff in that animation" (user, 2026-12-23). A block body looks stiff when the chest stays upright like a post while only
# the arms work, when everything stops at the same moment, or when he freezes. For every frame: is anything still moving, and how far does the chest bend?
#   still   longest stretch (frames) in which chest, head and both fists are practically at rest
#   chest   how far it leans / tips over the whole clip (degrees), and how much of the time it is moving at all
#   stops   how often three or more parts come to rest within the same 3 frames (a robot does that, a body overlaps)
import numpy as np, math, sys, r6lib as A, inspect7 as I
def table(rows):
    P = [I.parts(r) for r in rows]; ang = lambda a, b: math.degrees(a.to_3x3().to_quaternion().rotation_difference(b.to_3x3().to_quaternion()).angle)
    n = len(rows); T = np.zeros((n, 4))
    for f in range(1, n):
        T[f, 0] = ang(P[f-1]["torso"][0], P[f]["torso"][0]) * 60; T[f, 1] = ang(P[f-1]["head"][0], P[f]["head"][0]) * 60
        for j, k in ((2, "rarm"), (3, "larm")): T[f, j] = (I.Vector(I.tip(rows[f], k)) - I.Vector(I.tip(rows[f-1], k))).length * 60
    q = lambda M, v: M @ A.Vector(v)
    lean = [math.degrees(math.asin(max(-1, min(1, q(p["torso"][0], (0, 1, 0)).z * -1)))) for p in P]; tip = [math.degrees(math.asin(max(-1, min(1, q(p["torso"][0], (0, 1, 0)).x)))) for p in P]
    return T, np.array(lean), np.array(tip)
def report(n, rows, upto=None):
    T, lean, tip = table(rows[:upto]); lim = np.array([5, 5, .4, .4]); rest = T < lim; allr = rest.all(1); best = cur = at = 0
    for f, r in enumerate(allr):
        cur = cur + 1 if r else 0
        if cur > best: best, at = cur, f - cur + 1
    stop = [np.flatnonzero(rest[1:, j] & ~rest[:-1, j]) + 1 for j in range(4)]; same = [f for f in sorted(set(np.concatenate(stop))) if sum(np.any(np.abs(s - f) <= 1) for s in stop) >= 3]
    print("%-10s still %d frames @%d | chest: forward/back %.0f..%.0f, sideways %.0f..%.0f, moving %.0f%% of the time | all stop together %d %s" % (n, best, at, lean.min(), lean.max(), tip.min(), tip.max(), 100 * (1 - rest[:, 0].mean()), len(same), same[:8])); return T, lean, tip
if __name__ == "__main__":
    import glob
    for p in sorted(glob.glob("clips/[A-Z]*.blend")): n, rows, _ = A.load(p); report(n, rows)
