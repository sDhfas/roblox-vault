# poke.py -- does the upper end of a leg come out of the body? (it slides up into the hips when he crouches: that shows through
# clothes, worst on Sukuna's coat). Also: slide, and the angle between a leg and the chest. Good: top <= .2, slide >= -.55
import sys; from fight_core import *
def legs(row):
    Rr = R(*row[0:3]); P = Vector(row[3:6]); pt = parts(row); out = {}
    for k, a in (("rleg", 27), ("lleg", 30)):
        M, o = pt[k]; side = 1 if k == "rleg" else -1; top = 0
        for x in (-.5, .5):
            for z in (-.5, .5):
                l = Rr.transposed() @ (o + M @ Vector((-side * .5 + x, 0, z)) - P); top = max(top, abs(l.z) - .5, abs(l.x) - 1.0) if l.y > -1.25 else top
        ax = M @ Vector((0, -1, 0)); sl = Rr @ Vector(row[a:a+3]); s = sl.length * (1 if sl.dot(ax) >= 0 else -1)
        out[k] = (round(top, 2), round(s, 2), round(math.degrees(math.acos(max(-1, min(1, -ax.y))))), round(math.degrees(math.acos(max(-1, min(1, ax.dot(Rr @ Vector((0, -1, 0)))))))))
    return out
def table(c, step=3, rows=None):
    rows = rows or c.bake()
    for f in range(0, len(rows), step):
        L = legs(rows[f]); print("%.2f  y %.2f  " % (f / 60, rows[f][4]) + "   ".join("%s top %.2f slide %.2f lean %2d chest %2d lift %.2f" % (k[0], *L[k], c.at("rf" if k[0] == "r" else "lf", f / 60)[1]) for k in ("rleg", "lleg")))
def worst(c, rows=None):
    rows = rows or c.bake(); A = [(legs(r), f / 60) for f, r in enumerate(rows)]
    return {k: ("top", *max((a[k][0], round(t, 2)) for a, t in A), "slide", *min((a[k][1], round(t, 2)) for a, t in A)) for k in ("rleg", "lleg")}
if __name__ == "__main__":
    import combat_clips as C
    for fn in C.ALL: c = fn(); print("%-12s" % c.name, worst(c))
