# python3 draw.py blocks.txt out.jpg <name> cols W H fov  camx camy camz  lookx looky lookz : contact sheet of the kept moments of one cast
import sys, math, numpy as np, cv2
src, out, name, cols, W, H, fov = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), float(sys.argv[7]); cam, look = np.array(sys.argv[8:11], float), np.array(sys.argv[11:14], float)
shots, cur = [], None
for l in open(src):
    if l.startswith("S "):
        q = l.split(); cur = [] if q[1] == name else None
        if cur is not None: shots.append((" ".join(q[1:]), cur))
    elif l.startswith("P ") and cur is not None: cur.append([float(v) for v in l.split()[1:]])
f = look - cam; f /= np.linalg.norm(f); r = np.cross(f, (0, 1, 0)); r /= np.linalg.norm(r); u = np.cross(r, f); k = H / 2 / math.tan(math.radians(fov / 2))
SUN = np.array((-.45, .8, .4)); SUN /= np.linalg.norm(SUN)
FACES = [((0, 1, 3, 2), (0, 0, -1)), ((4, 6, 7, 5), (0, 0, 1)), ((0, 4, 5, 1), (0, -1, 0)), ((2, 3, 7, 6), (0, 1, 0)), ((0, 2, 6, 4), (-1, 0, 0)), ((1, 5, 7, 3), (1, 0, 0))]
CORN = np.array([(x, y, z) for z in (-.5, .5) for y in (-.5, .5) for x in (-.5, .5)])
def pr(P): v = P - cam; z = v @ f; return W / 2 + (v @ r) * k / np.maximum(z, 1e-3), H / 2 - (v @ u) * k / np.maximum(z, 1e-3), z
def clip(P):      # polygon against the near plane
    o = []; d = (P - cam) @ f - .3
    for i in range(len(P)):
        a, b, da, db = P[i], P[(i + 1) % len(P)], d[i], d[(i + 1) % len(P)]
        if da > 0: o.append(a)
        if (da > 0) != (db > 0): o.append(a + (b - a) * da / (da - db))
    return np.array(o)
def paint(img, glow, zb, P, col, alpha, neon, write):
    P = clip(P)
    if len(P) < 3: return
    x, y, z = pr(P); xa, xb, ya, yb = max(0, int(x.min())), min(W - 1, int(x.max()) + 1), max(0, int(y.min())), min(H - 1, int(y.max()) + 1)
    if xa >= xb or ya >= yb: return
    m = np.zeros((yb - ya + 1, xb - xa + 1), np.uint8); cv2.fillConvexPoly(m, np.round(np.stack([x - xa, y - ya], 1) * 16).astype(np.int32), 1, cv2.LINE_8, 4)
    n = np.cross(P[1] - P[0], P[2] - P[0]); nn = n @ f; gx = (np.arange(xa, xb + 1) + .5 - W / 2) / k; gy = -((np.arange(ya, yb + 1) + .5 - H / 2) / k)[:, None]
    den = n @ f + gx * (n @ r) + gy * (n @ u); D = n @ (P[0] - cam); iz = den / (D if abs(D) > 1e-9 else 1e-9)
    s = zb[ya:yb+1, xa:xb+1]; m = (m > 0) & (iz > s + 1e-6)
    if not m.any(): return
    if write: s[m] = iz[m]
    img[ya:yb+1, xa:xb+1][m] = img[ya:yb+1, xa:xb+1][m] * (1 - alpha) + np.array(col) * alpha
    g = glow[ya:yb+1, xa:xb+1]; g[m] = g[m] * (1 - alpha) + (np.array(col) * alpha if neon else 0)
def picture(label, L):
    img = np.zeros((H, W, 3), np.float32); img[:] = (46, 26, 20); glow = np.zeros_like(img); zb = np.zeros((H, W), np.float32)
    for i in range(-8, 8):
        for j in range(-20, 5): c = (74, 58, 62) if (i + j) % 2 else (66, 52, 56); paint(img, glow, zb, np.array([(i * 4, 0, j * 4), (i * 4 + 4, 0, j * 4), (i * 4 + 4, 0, j * 4 + 4), (i * 4, 0, j * 4 + 4)], float), c, 1, 0, True)
    q = []
    for p in L:
        M, c, s = np.array(p[3:12]).reshape(3, 3), np.array(p[:3]), np.array(p[12:15]); V = CORN * s @ M.T + c; col = np.array(p[15:18])[::-1] * 255; a, neon = 1 - p[18], p[19] > .5
        for idx, n in FACES:
            w = M @ np.array(n, float); P = V[list(idx)]
            if (cam - P[0]) @ w <= 0: continue
            sh = 1 if neon else .42 + .5 * max(0, w @ SUN); q.append((a < .97, -np.linalg.norm(P.mean(0) - cam) if a < .97 else 0, P, col * sh, a, neon))
    q.sort(key=lambda e: (e[0], e[1]))
    for t, _, P, col, a, neon in q: paint(img, glow, zb, P, col, a, neon, not t)
    small = cv2.resize(glow, (W // 4, H // 4), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(small, (0, 0), 3) * .55 + cv2.GaussianBlur(small, (0, 0), 9) * .45
    img = img + cv2.resize(b, (W, H)) * .9 + glow * .35; img = np.clip(img, 0, 255).astype(np.uint8)
    cv2.putText(img, label, (8, 20), cv2.FONT_HERSHEY_SIMPLEX, .55, (255, 255, 255), 1, cv2.LINE_AA); return img
t0 = None; ims = []
for lab, L in shots: ims.append(picture(lab, L))
rows = [np.hstack([ims[i] if i < len(ims) else np.zeros((H, W, 3), np.uint8) for i in range(a, a + cols)]) for a in range(0, len(ims), cols)]
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88]); print(len(ims), "pictures", [len(L) for _, L in shots])
