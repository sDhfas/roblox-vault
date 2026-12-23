# python look8.py module [out.jpg] [cams]: builds the clip in Blender, reads the rig back, contact sheet + speed numbers
import sys, importlib, numpy as np, cv2, math, r6lib as A, inspect7 as I
from rig_view import view
CAMS = {"3/4L": (-9.6, 4.0, -9.6), "back": (-6.5, 5.0, 11.5), "right": (13.5, 2.4, -2.0), "front": (.5, 2.0, -15), "side": (-14.5, 1.6, -1.2), "3/4": (9.6, 4.0, -9.6), "player": (3.0, 6.4, 13.5)}
def sheet(rows, poses, path, cams=("side", "player"), size=210, per=12, foe=True, look=(0, .6, -.5), arcs=None):
    out = []
    for s in range(0, len(poses), per):
        pp = poses[s:s+per]; pad = [np.full((size, size, 3), 255, np.uint8)] * (per - len(pp) if len(poses) > per else 0)
        for c in cams: out.append(np.hstack([view(rows[min(f, len(rows)-1)], CAMS[c], size, label="%s %d" % (n if c == cams[0] else c, f), foe=foe and c == "side", look=look, fov=36, arc=arcs(f) if arcs else None) for n, f in pp] + pad))
    cv2.imwrite(path, np.vstack(out), [cv2.IMWRITE_JPEG_QUALITY, 84])
def numbers(rows):
    V, T = I.measure(rows); r = {}
    for k in V: j = int(V[k].argmax()); r[k] = "%d deg/fr @%d" % (V[k][j], j)
    J = {k: np.abs(np.diff(T[k], 2, axis=0)).max(axis=1) for k in T}
    print("fastest turn:", r); print("hardest jerk:", {k: "%.2f @%d" % (J[k].max(), J[k].argmax() + 1) for k in J})
    low = min((I.sole(k, *I.parts(q)[k])[1] + 3, f, k) for f, q in enumerate(rows) for k in ("rleg", "lleg")); print("lowest foot", "%.3f @%d %s" % low)
    lo2 = min((min(v.y for v in I.corners("rarm" if k == "rarm" else k, *I.parts(q)[k])) + 3, f, k) for f, q in enumerate(rows) for k in ("rarm", "larm")); print("lowest hand", "%.3f @%d %s" % lo2)
    hd = min((I.parts(q)["head"][1].y + 3 + min(0, (I.parts(q)["head"][0] @ I.Vector((0, 1.2, 0))).y) - .6, f) for f, q in enumerate(rows)); print("lowest head", "%.2f @%d" % hd)
    P = np.array([q[3:6] for q in rows]); d = np.linalg.norm(np.diff(P, axis=0), axis=1); print("body moves max %.2f @%d; highest %.2f" % (d.max(), d.argmax() + 1, P[:, 1].max()))
    tp = max((I.leg_top(q, k), f, k) for f, q in enumerate(rows) for k in ("rleg", "lleg")); ib = [I.inside_body(q) for q in rows]; print("leg out of the body %.2f @%d %s | hand in the body %.2f @%d" % (*tp, max(ib), int(np.argmax(ib))))
if __name__ == "__main__":
    m = importlib.import_module(sys.argv[1]); t = m.make(); rows = A.rows(t.end); numbers(rows)
    if len(sys.argv) > 2: sheet(rows, m.POSES, sys.argv[2], cams=(sys.argv[3].split(",") if len(sys.argv) > 3 else ("side", "player")))
