# film.py -- dense film strips (every 1/30 s) with the path of the fists / feet, to judge MOTION and not just poses
import sys; from fight_core import *
CAM.update({"g": (2.4, 4.6, 11.5), "q": (-6.5, 1.8, -7.5), "r": (7.5, 1.8, -6.0), "s": (-10.5, .6, -.6), "f": (.6, 1.4, -11)})
def pts(row):
    pt = parts(row); f = {}
    for k, s in (("rarm", 1), ("larm", -1)): M, o = pt[k]; f[k] = o + M @ Vector((s * .5, -FIST, 0))
    for k in ("rleg", "lleg"): f[k] = sole(k, *pt[k])[0]
    return f
def trail(rows, f, keys, back=5):
    q = []; 
    for k in keys:
        P = [pts(rows[max(0, i)])[k] for i in range(f - back * 2, f + 1)]
        for a, b in zip(P, P[1:]):
            if (b - a).length < .02: continue
            up = Vector((0, .045, 0)); q.append(([a - up, b - up, b + up, a + up], COL[k], None))
    return q
def film(c, t0, t1, path, cams=("g", "q"), step=1/30, size=200, cols=12, trails=("rarm", "larm"), rows=None):
    rows = rows or c.bake(); ts = [t0 + i * step for i in range(int(round((t1 - t0) / step)) + 1)]; out = []
    for i in range(0, len(ts), cols):
        for cm in cams:
            line = [tile(rows[min(len(rows) - 1, int(round(t * FPS)))], CAM[cm], size, label="%.2f" % t, extra=trail(rows, min(len(rows) - 1, int(round(t * FPS))), trails)) for t in ts[i:i+cols]]
            line += [np.full((size, size, 3), 255, np.uint8)] * (cols - len(line)); out.append(np.hstack(line))
    cv2.imwrite(path, np.vstack(out), [cv2.IMWRITE_JPEG_QUALITY, 84]); return rows
