# balance8.py -- "make sure he is balanced and doesn't look like he is going to fall over" (user, 2026-12-22). For every frame: where his weight is
# (torso, head, arms, legs by volume) against the ground his feet cover. room > 0: that many studs inside; < 0: he would tip over. Also how fast he sways.
import math, numpy as np, r6lib as A, inspect7 as I
VOL = dict(torso=4.0, head=1.3, rarm=2.0, larm=2.0, rleg=2.0, lleg=2.0)
def hull(P):
    P = sorted(set(P)); 
    if len(P) < 3: return P
    def half(Q):
        h = []
        for p in Q:
            while len(h) > 1 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1]) - (h[-1][1]-h[-2][1])*(p[0]-h[-2][0]) <= 0: h.pop()
            h.append(p)
        return h[:-1]
    return half(P) + half(P[::-1])
def room(P, c):
    """distance of c to the edge of the polygon, negative outside"""
    H = hull(P); d = 9; inside = True
    for (ax, ay), (bx, by) in zip(H, H[1:] + H[:1]):
        l = math.hypot(bx-ax, by-ay) or 1; s = ((bx-ax)*(c[1]-ay) - (by-ay)*(c[0]-ax)) / l
        if s < 0: inside = False
        u = max(0, min(1, ((c[0]-ax)*(bx-ax)+(c[1]-ay)*(by-ay)) / l / l)); e = math.hypot(ax+u*(bx-ax)-c[0], ay+u*(by-ay)-c[1]); d = min(d, e)
    return d if inside else -d
def weight(r):
    P = I.parts(r); s = sum(VOL.values()); c = A.Vector((0, 0, 0))
    for k, v in VOL.items():
        M, o = P[k][:2]; m = A.Vector((0, 0, 0))
        if k == "head": m = A.Vector((0, .6, 0))
        elif k != "torso": q = I.corners(k, M, o); c += sum(q, A.Vector((0, 0, 0))) / len(q) * v; continue
        c += (o + M @ m) * v
    return c / s
def table(rows, high=.09):
    out = []
    for r in rows:
        P = I.parts(r); c = weight(r); F = []
        for k in ("rleg", "lleg"):
            q = sorted(I.corners(k, *P[k][:2]), key=lambda v: v.y)[:4]
            if min(v.y for v in q) + 3 < high: F += [(round(v.x, 4), round(v.z, 4)) for v in q]
        out.append((room(F, (c.x, c.z)) if len(F) > 2 else float("nan"), c.x, c.y, c.z))
    return np.array(out)
def report(n, rows, show=True):
    t = table(rows); a = t[:, 0]; bad = [f for f in range(len(a)) if not a[f] > .12]; sp = []
    for f in bad:
        if sp and f - sp[-1][1] <= 2: sp[-1][1] = f
        else: sp.append([f, f])
    v = np.linalg.norm(np.diff(t[:, [1, 3]], axis=0), axis=1) * 60
    if show: print("%-9s least room %.2f @%d | weight moves at most %.2f studs/s @%d | under .12:" % (n, np.nanmin(a), int(np.nanargmin(a)), v.max(), int(v.argmax())), " ".join("%d-%d(%.2f)" % (x, y, np.nanmin(a[x:y+1])) for x, y in sp) or "none")
    return t
