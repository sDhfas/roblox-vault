# python pair8.py out.jpg frames cam size [scale of the victim relative to him]: Sukuna and the body in his hand together
import sys, numpy as np, cv2, r6lib as A, rig_view as V, look8, cleave8 as C, importlib
P0 = V.parts
def parts(r):
    if not isinstance(r, tuple): return P0(r)
    row, R, p, k = r; return {n: (R @ M, p + (R @ o) * k) for n, (M, o) in P0(row).items()}
V.parts = parts
def held(rows, hv, f, k=1.0):
    import held8
    path = {q[0]: q for q in C.carry(rows)}
    if f < 7: R = A.Matrix.Rotation(np.pi, 3, 'Y'); return (hv[f], R, A.Vector((0, -3 + 3 * k, -2.62)), k)
    f2 = min(f, C.TOSS); _, h, R = path[f2]; return (hv[min(f, len(hv) - 1)], R, h - (R @ C.THROAT) * k, k)
def tri(r, k):
    T, U, S = TR0(r); return T, U, S
if __name__ == "__main__":
    import held8
    t = C.make(); rows = A.rows(t.end); h = held8.make(); hv = A.rows(h.end); F = [int(x) for x in sys.argv[2].split(",")]; k = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0; out = []; size = int(sys.argv[4])
    G0 = {n: g for n, g in V.GEO.items()}; T0 = V._tris
    def tris(r):
        if isinstance(r, tuple): V.GEO = {n: (t * r[3], u) for n, (t, u) in G0.items()}; q = T0(r); V.GEO = G0; return q
        return T0(r)
    V._tris = tris; per = len(F) if len(F) <= 6 else (len(F) + 1) // 2
    for s in range(0, len(F), per):
        for c in sys.argv[3].split(","):
            L = []
            for f in F[s:s+per]:
                V.FOE = held(rows, hv, f, k); L.append(V.view(rows[f], look8.CAMS[c], size, label="%s %d" % (c, f), foe=f <= C.TOSS, look=(0, .3, -1.2), fov=36))
            out.append(np.hstack(L + [np.full((size, size, 3), 255, np.uint8)] * (per - len(L))))
    cv2.imwrite(sys.argv[1], np.vstack(out), [cv2.IMWRITE_JPEG_QUALITY, 84])
