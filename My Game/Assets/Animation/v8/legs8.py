# legs8.py -- "the legs are clipping within the body" (user, 2026-12-22). For every frame:
#   in   how deep the top of a leg sits inside the torso (0 = where it belongs, right under it)
#   out  how far a corner of that hidden top sticks out of the torso's front, back or side
import sys, glob, numpy as np, r6lib as A, inspect7 as I
from mathutils import Vector
def leg(r, k):
    P = I.parts(r); Rt, ct = P["torso"][:2]; M, o = P[k][:2]; T = Rt.transposed(); s = -.5 if k == "rleg" else .5; out = 0
    q = lambda x, y, z: T @ (o + M @ Vector((s + x, y, z)) - ct)
    into = max(0, q(0, 0, 0).y + 1)          # middle of its top face, seen from the torso (whose underside is at -1)
    for x in (-.5, .5):
        for z in (-.5, .5):
            t, d = q(x, 0, z), q(x, -2, z)
            if t.y > -1:
                out = max(out, abs(t.z) - .5, abs(t.x) - 1)          # the corner itself
                u = (t.y + 1) / max(1e-6, t.y - d.y); m = t.lerp(d, u); out = max(out, min(.6, abs(m.z) - .5, u * 2)) if False else out
    return into, out
def table(rows): return np.array([[*leg(r, "rleg"), *leg(r, "lleg")] for r in rows])
def report(n, rows):
    t = table(rows); i = t[:, [0, 2]].max(1); o = t[:, [1, 3]].max(1); bad = [f for f in range(len(rows)) if i[f] > .2 or o[f] > .16]; sp = []
    for f in bad:
        if sp and f - sp[-1][1] <= 2: sp[-1][1] = f
        else: sp.append([f, f])
    print("%-11s in %.2f @%d | out %.2f @%d | bad:" % (n, i.max(), i.argmax(), o.max(), o.argmax()), " ".join("%d-%d(%.2f/%.2f)" % (a, b, i[a:b+1].max(), o[a:b+1].max()) for a, b in sp) or "none"); return t
if __name__ == "__main__":
    for p in sorted(glob.glob("clips/[A-Z]*.blend")): n, rows, _ = A.load(p); report(n, rows)
