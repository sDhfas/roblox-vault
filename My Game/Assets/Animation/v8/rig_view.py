# rig_view.py -- fast picture of one row on the user's R6 rig (same skin and head as in Blender), for contact sheets while working.
import sys, os; sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))      # fight_core, combat_clips ... live one folder up
import math, numpy as np, cv2, rig_skin
from fight_core import parts, FIST, sole, Vector
ATL = rig_skin.atlas()[:, :, ::-1].astype(np.float32); GR = rig_skin.foe()[:, :, ::-1].astype(np.float32)
def _uv(part, f): u0, v0, u1, v1 = rig_skin.cell_uv(part, f); return (u0, 1 - v0, u1, 1 - v1)
def _box(size, ctr, part):
    X, Y, Z = (q / 2 for q in size); V = np.array([(x * X, y * Y, z * Z) for z in (1, -1) for y in (-1, 1) for x in (-1, 1)], float) + ctr      # roblox axes: z- = front. 0..3 back, 4..7 front
    Q = {"F": (5, 4, 6, 7), "B": (0, 1, 3, 2), "R": (1, 5, 7, 3), "L": (4, 0, 2, 6), "U": (2, 3, 7, 6), "D": (4, 5, 1, 0)}; T, U = [], []
    for f, q in Q.items():
        u0, v0, u1, v1 = _uv(part, f); c = ((u0, v0), (u1, v0), (u1, v1), (u0, v1))
        for t in ((0, 1, 2), (0, 2, 3)): T.append([V[q[i]] for i in t]); U.append([c[i] for i in t])
    return np.array(T), np.array(U)
def _head(n=28):
    P = [(0, 0), (.40, 0), (.55, .06), (.61, .2), (.61, 1.02), (.55, 1.16), (.40, 1.22), (0, 1.22)]; T, U = [], []; f, s = _uv("head", "F"), _uv("head", "S")
    pt = lambda a, i: np.array((P[a][0] * math.sin(2 * math.pi * i / n), P[a][1], -P[a][0] * math.cos(2 * math.pi * i / n)))
    for a in range(len(P) - 1):
        for i in range(n):
            q = [pt(a, i), pt(a + 1, i), pt(a + 1, i + 1), pt(a, i + 1)]; m = sum(q) / 4; c = f if m[2] < -.05 else s; uv = [(c[0] + (c[2] - c[0]) * (.5 - v[0] / 1.24), c[1] + (c[3] - c[1]) * min(1, max(0, v[1] / 1.22))) for v in q]
            for t in ((0, 1, 2), (0, 2, 3)):
                if np.linalg.norm(np.cross(q[t[1]] - q[t[0]], q[t[2]] - q[t[0]])) > 1e-6: T.append([q[j] for j in t]); U.append([uv[j] for j in t])
    return np.array(T), np.array(U)
GEO = {"torso": _box((2, 2, 1), (0, 0, 0), "torso"), "head": _head(), "rarm": _box((1, 2, 1), (.5, -.5, 0), "limb"), "larm": _box((1, 2, 1), (-.5, -.5, 0), "limb"), "rleg": _box((1, 2, 1), (-.5, -1, 0), "limb"), "lleg": _box((1, 2, 1), (.5, -1, 0), "limb")}
FOE = [0, 180, 0, 0, 0, -3.7] + [0] * 27
SUN = np.array((-.45, .8, -.4)); SUN = SUN / np.linalg.norm(SUN)
def _tris(row):
    T, U, SM = [], [], []
    for k, (M, o) in parts(row).items():
        t, u = GEO[k]; M = np.array(M); T.append(t @ M.T + np.array(o)); U.append(u); sm = np.full((len(t), 3), np.nan)
        if k == "head":          # round: shaded smoothly
            n = t - (0, .61, 0); n[..., 1] = np.where(np.abs(n[..., 1]) > .5, n[..., 1] * 1.1, 0); n /= np.linalg.norm(n, axis=2, keepdims=True) + 1e-9; sm = .62 + .45 * np.maximum(0, (n @ M.T) @ SUN)
        SM.append(sm)
    return np.concatenate(T), np.concatenate(U), np.concatenate(SM)
def view(row, cam, size=230, look=(0, -.5, -.8), label="", foe=False, fov=34, arc=None, flat=False, ss=2):
    """arc = [(point, is this frame a contact)], one per frame: drawn with a dot per frame, so the spacing can be read"""
    S = size * ss; cam, look = np.array(cam, float), np.array(look, float); f = look - cam; f /= np.linalg.norm(f); r = np.cross(f, (0, 1, 0)); r /= np.linalg.norm(r); u = np.cross(r, f); k = S / 2 / math.tan(math.radians(fov / 2))
    img = np.full((S, S, 3), 255 if flat else (214, 196, 176), np.float32); zb = np.zeros((S, S), np.float32)
    def pr(P): v = P - cam; z = v @ f; return S / 2 + (v @ r) * k / z, S / 2 - (v @ u) * k / z, z
    if not flat:
        for i in range(-5, 5):
            for j in range(-7, 5):
                q = np.array([(i, -3, j), (i + 1, -3, j), (i + 1, -3, j + 1), (i, -3, j + 1)], float); x, y, z = pr(q)
                if z.min() > .3: cv2.fillConvexPoly(img, np.round(np.stack([x, y], 1) * 16).astype(np.int32), (92, 84, 76) if (i + j) % 2 else (104, 96, 88), cv2.LINE_AA, 4)
        for ob in ([row] + ([FOE] if foe else [])):          # soft round shadow under the body
            pt = parts(ob); c = (pt["torso"][1] + pt["rleg"][1] + pt["lleg"][1]) / 3; q = np.array([(c.x + 1.25 * math.cos(a / 8 * math.pi), -2.995, c.z + .95 * math.sin(a / 8 * math.pi)) for a in range(16)]); x, y, z = pr(q)
            if z.min() > .3: ov = img.copy(); cv2.fillConvexPoly(ov, np.round(np.stack([x, y], 1)).astype(np.int32), (52, 47, 42), cv2.LINE_AA); img = img * .45 + ov * .55
    sets = [(row, ATL)] + ([(FOE, GR)] if foe else [])
    for rw, tex in sets:
        T, U, SM = _tris(rw); N = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); N /= np.linalg.norm(N, axis=1, keepdims=True); ctr = T.mean(1); face = ((cam - ctr) * N).sum(1)
        x, y, z = pr(T.reshape(-1, 3)); x, y, z = x.reshape(-1, 3), y.reshape(-1, 3), z.reshape(-1, 3)
        for t in range(len(T)):
            if z[t].min() < .2: continue
            n = N[t] if face[t] > 0 else -N[t]; sh = .62 + .45 * max(0, float(n @ SUN)); X, Y, Z = x[t], y[t], z[t]
            xa, xb, ya, yb = max(0, int(X.min())), min(S - 1, int(X.max()) + 1), max(0, int(Y.min())), min(S - 1, int(Y.max()) + 1); D = (Y[1] - Y[2]) * (X[0] - X[2]) + (X[2] - X[1]) * (Y[0] - Y[2])
            if xa > xb or ya > yb or abs(D) < 1e-6: continue
            gx = np.arange(xa, xb + 1, dtype=np.float32) + .5; gy = (np.arange(ya, yb + 1, dtype=np.float32) + .5)[:, None]
            a = ((Y[1] - Y[2]) * (gx - X[2]) + (X[2] - X[1]) * (gy - Y[2])) / D; b = ((Y[2] - Y[0]) * (gx - X[2]) + (X[0] - X[2]) * (gy - Y[2])) / D; g = 1 - a - b
            iz = a / Z[0] + b / Z[1] + g / Z[2]; s = zb[ya:yb+1, xa:xb+1]; m = (a >= -1e-4) & (b >= -1e-4) & (g >= -1e-4) & (iz > s + 1e-6)
            if not m.any(): continue
            s[m] = iz[m]
            if flat: img[ya:yb+1, xa:xb+1][m] = 20; continue
            if not np.isnan(SM[t, 0]): sh = (a[m] * SM[t, 0] + b[m] * SM[t, 1] + g[m] * SM[t, 2])[:, None]
            a, b, g, w = a[m] / Z[0], b[m] / Z[1], g[m] / Z[2], iz[m]; tu = (a * U[t, 0, 0] + b * U[t, 1, 0] + g * U[t, 2, 0]) / w; tv = (a * U[t, 0, 1] + b * U[t, 1, 1] + g * U[t, 2, 1]) / w
            img[ya:yb+1, xa:xb+1][m] = np.minimum(255, tex[np.clip((tv * 1024).astype(int), 0, 1023), np.clip((tu * 1024).astype(int), 0, 1023)] * sh * 1.25)
    img = cv2.resize(np.clip(img, 0, 255).astype(np.uint8), (size, size), interpolation=cv2.INTER_AREA)
    if arc:
        P = np.array([p for p, _ in arc], float); x, y, z = pr(P); q = np.round(np.stack([x, y], 1) / ss * 8).astype(np.int32)
        cv2.polylines(img, [q], False, (30, 30, 30), 3, cv2.LINE_AA, 3); cv2.polylines(img, [q], False, (60, 230, 255), 1, cv2.LINE_AA, 3)
        for (_, hit), c in zip(arc, q): cv2.circle(img, (int(c[0] / 8), int(c[1] / 8)), 4 if hit else 2, (0, 0, 235) if hit else (30, 30, 30), -1, cv2.LINE_AA)
    if label: cv2.putText(img, label, (5, 15), cv2.FONT_HERSHEY_SIMPLEX, .42, (20, 20, 20), 1, cv2.LINE_AA)
    return img
