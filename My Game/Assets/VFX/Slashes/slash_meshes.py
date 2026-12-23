# slash_meshes.py -- the drawings of Sukuna's slashes (2026-12-22), after the anime clip "These cuts": a BLACK cut with a hard white rim, a torn tail
# of long spikes behind it, breaking up into slivers. Drawn solid shapes, flat colours, no textures (Rule 18, the Fuga style).
# Every drawing is one mesh. Axes as in Roblox: x across, y up, -z the way it flies. x runs from about -1 to 1.
#   Kai    1..6  a flying cut: 1 is born white-hot, 2-4 fly, 5-6 break up
#   Great  1..7  the thrown one: 1 born, 2-5 fly, 6-7 break up
#   Sword  1..3  the blade of ink he heaves over his shoulder (y = along the blade, 0 = where his upper hand is)
#   Cut    1..4  a long needle of a cut, for wounds, nets and scars
#   Sliver 1..3  what is left of a cut: short black splinters
# python slash_meshes.py [preview.png] [out.fbx]
import math, random, sys
import numpy as np
INK, WHITE, RED, ROSE, GREY = (.012, .010, .016), (1, 1, 1), (.80, .03, .08), (1, .50, .52), (.42, .42, .50)
V3 = lambda *a: np.array(a, float)
def unit(v): n = np.linalg.norm(v); return v / n if n > 1e-9 else v
class Draw:
    def __init__(self): self.v, self.f, self.c = [], [], []
    def solid(self, F, B, M, h, col, flip=False):
        """a closed strip: front edge F, back edge B, ridge M +- h (h = vectors). Ends that come to a point close by themselves"""
        n = len(F); o = len(self.v)
        for i in range(n): self.v += [F[i], M[i] + h[i], B[i], M[i] - h[i]]
        fc = []
        for i in range(n - 1):
            for k in range(4): a, b = o + 4 * i + k, o + 4 * i + (k + 1) % 4; fc += [(a, b, b + 4), (a, b + 4, a + 4)]
        for i, s in ((0, 1), (n - 1, -1)): q = [o + 4 * i + k for k in range(4)]; q = q if s > 0 else q[::-1]; fc += [(q[0], q[2], q[1]), (q[0], q[3], q[2])]
        vol = sum(np.dot(self.v[a], np.cross(self.v[b], self.v[c])) for a, b, c in fc) if n > 1 else 1          # outside must be outside whatever way round the edges were given
        c0 = np.mean(self.v[o:], axis=0); vol = sum(np.dot(self.v[a] - c0, np.cross(self.v[b] - c0, self.v[c] - c0)) for a, b, c in fc)
        if vol < 0: fc = [t[::-1] for t in fc]
        for t in fc: self.f.append(t[::-1] if flip else t); self.c.append(col)
    def ink(self, F, B, M, h, rim=.02, col=INK, edge=WHITE, long=2.2):
        """the shape in ink plus its outline: the same shape grown by `rim` and turned inside out, so only its edge is ever seen"""
        F, B, M, h = map(lambda q: [np.array(x, float) for x in q], (F, B, M, h)); self.solid(F, B, M, h, col); n = len(F); F2, B2, M2, h2 = [], [], [], []
        for i in range(n):
            w = unit(F[i] - B[i]) if np.linalg.norm(F[i] - B[i]) > 1e-6 else unit(F[min(i + 1, n - 1)] - B[min(i + 1, n - 1)] + F[max(i - 1, 0)] - B[max(i - 1, 0)]); t = unit(M[min(i + 1, n - 1)] - M[max(i - 1, 0)]); e = -1 if i == 0 else (1 if i == n - 1 else 0); s = t * rim * long * e
            F2.append(F[i] + w * rim + s); B2.append(B[i] - w * rim + s); M2.append(M[i] + s); hn = np.linalg.norm(h[i]); u = unit(h[i]) if hn > 1e-6 else unit(np.cross(t, w)); h2.append(u * (hn + rim))
        self.solid(F2, B2, M2, h2, edge, flip=True)
    def spike(self, p, d, length, w, side, rim=.016, bend=0.0, th=.35, n=5, col=INK, edge=WHITE, power=.85, back=.0):
        """a torn spike: from p along d, bending sideways, wide at the root, needle at the end"""
        d, side = unit(np.array(d, float)), unit(np.array(side, float)); side = unit(side - d * side.dot(d)); up = np.cross(d, side); F, B, M, H = [], [], [], []
        for i in range(n):
            u = i / (n - 1); c = p + d * length * (u - back) + side * bend * length * u * u; k = w / 2 * max(0, (1 - u)) ** power * (1 if back == 0 else min(1, u / .22 + .08)); F.append(c + side * k); B.append(c - side * k); M.append(c); H.append(up * k * th)
        self.ink(F, B, M, H, rim, col, edge)
    def line(self, pts, w, col=WHITE, th=.5):
        """a hair line through points, thick in the middle; no outline"""
        n = len(pts); F, B, M, H = [], [], [], []
        for i in range(n):
            t = unit(pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]); s = unit(np.cross(t, V3(0, 1, 0))); u = i / (n - 1); k = w / 2 * math.sin(math.pi * min(1, max(0, .02 + .96 * u))) ** .7; F.append(pts[i] + s * k); B.append(pts[i] - s * k); M.append(pts[i]); H.append(np.cross(s, t) * k * th)
        self.solid(F, B, M, H, col)
def crescent(d, rng, half=1.0, bow=.42, fat=.30, peak=.12, y=0.0, lean=0.0, rim=.022, col=INK, edge=WHITE, n=26, arch=0.0, bite=0.0, lo=-1, hi=1, th=.16):
    """the blade: bowed towards -z, widest a little off the middle, tips swept back. bite = how ragged its back edge is"""
    F, B, M, H = [], [], [], []; ph = [rng.uniform(0, 6.28) for _ in range(3)]
    fz = lambda x: -bow * (1 - abs(x) ** 1.9); q = lambda x: max(0.0, 1 - abs((x - peak) / (1 + (peak if x < peak else -peak))) ** 1.7) ** .85
    for i in range(n):
        u = i / (n - 1); u = .5 - .5 * math.cos(math.pi * u) if n > 12 else u; x = lo + (hi - lo) * u; w = fat * q(x) * (1 + bite * (math.sin(x * 23 + ph[0]) * .5 + math.sin(x * 41 + ph[1]) * .35)); e = 1 if lo == -1 and hi == 1 else min(1, u / .12, (1 - u) / .12); w *= max(0, e) ** .6
        yy = y + arch * (1 - x * x) + lean * x; F.append(V3(x * half, yy, fz(x))); B.append(V3(x * half * (1 - .02), yy, fz(x) + w)); M.append(V3(x * half, yy, fz(x) + w * .42)); H.append(V3(0, w * th, 0))
    d.ink(F, B, M, H, rim, col, edge); return fz, lambda x: fz(x) + fat * q(x), lambda x: y + arch * (1 - x * x) + lean * x
def tail(d, rng, fz, bz, yy, n, lmin, lmax, wmin, wmax, fan=.5, rim=.015, spread=.94, half=1.0, start=.55, big=.35):
    """the torn part: long spikes leaving the back of the blade, longest off centre, fanning up and down so it is not flat from behind"""
    xs = [(-spread + 2 * spread * (i + .5) / n + rng.uniform(-.5, .5) * 2 * spread / n) for i in range(n)]
    for i, x in enumerate(xs):
        k = max(.12, 1 - abs(x) ** 2.2); L = (lmin + (lmax - lmin) * rng.random() ** 1.6) * (.35 + .75 * k) * (1.45 if rng.random() < big else 1); w = rng.uniform(wmin, wmax) * (.5 + .6 * k); z0 = fz(x) + (bz(x) - fz(x)) * start
        d.spike(V3(x * half, yy(x), z0), (x * .24 + rng.uniform(-.10, .10), rng.uniform(-fan, fan) * (.4 + .6 * k), 1), L, w, (1, rng.uniform(-.5, .5), 0), rim, bend=rng.uniform(-.10, .10), n=5)
def mass(d, rng, fz, bz, yy, n, lmin, lmax, wmin, wmax, rim=.016, half=1.0, big=.4):
    """the torn tail as ONE black shape: broad teeth lying in the plane of the cut, rooted deep in the blade, so only their common edge is white"""
    for i in range(n):
        x = -.90 + 1.80 * (i + .5) / n + rng.uniform(-.06, .06); k = max(.10, 1 - abs(x) ** 2.0); L = (lmin + (lmax - lmin) * rng.random() ** 1.3) * (.30 + .85 * k) * (1.5 if rng.random() < big else 1); w = rng.uniform(wmin, wmax) * (.45 + .70 * k)
        d.spike(V3(x * half, yy(x) + rng.uniform(-.006, .006), fz(x) + (bz(x) - fz(x)) * .30), (x * .20 + rng.uniform(-.07, .07), rng.uniform(-.05, .05), 1), L + .12, w, (1, 0, 0), rim, bend=rng.uniform(-.07, .07), th=.16, n=6, power=1.0)
def flecks(d, rng, n, zmin, zmax, fan, rim=.012, size=(.10, .30), half=1.0, white=.3):
    for i in range(n):
        x = rng.uniform(-.9, .9); L = rng.uniform(*size); p = V3(x * half, rng.uniform(-fan, fan), rng.uniform(zmin, zmax)); col = (WHITE, WHITE) if rng.random() < white else (INK, WHITE)
        d.spike(p, (x * .25 + rng.uniform(-.1, .1), rng.uniform(-.25, .25), 1), L, L * rng.uniform(.12, .22), (1, rng.uniform(-.8, .8), 0), rim * (.6 if col[0] is WHITE else 1), n=5, col=col[0], edge=col[1], power=.8, back=.5)
def hairs(d, rng, n, bow, amp=1.0, half=1.0, w=(.010, .020)):
    for i in range(n):
        a = rng.uniform(-.98, .1); b = a + rng.uniform(.5, .95); o = rng.uniform(.05, .20) * (-1 if rng.random() < .65 else 2.6); y = rng.uniform(-.10, .10) * amp
        d.line([V3((a + (b - a) * u) * half * 1.04, y, -bow * (1 - abs(min(1, max(-1, a + (b - a) * u))) ** 1.9) + o) for u in np.linspace(0, 1, 9)], rng.uniform(*w), WHITE)
def kai(i):
    rng = random.Random(100 + i * 7); d = Draw()
    if i == 1:          # born: white-hot, short, fat
        fz, bz, yy = crescent(d, rng, bow=.40, fat=.36, col=WHITE, edge=RED, rim=.045, th=.22); tail(d, rng, fz, bz, yy, 9, .16, .42, .06, .13, .4, .018); hairs(d, rng, 2, .40)
    elif i <= 4:
        fz, bz, yy = crescent(d, rng, bow=.42, fat=(.34, .30, .36)[i - 2], peak=(.14, -.08, .22)[i - 2], bite=.10, th=.18, rim=.026); mass(d, rng, fz, bz, yy, (9, 10, 8)[i - 2], .30, 1.05, .16, .30, .022); tail(d, rng, fz, bz, yy, 6, .18, .55, .05, .10, .62, .014, start=.35); flecks(d, rng, 7, .60, 1.55, .26); hairs(d, rng, 4, .42)
    elif i == 5:        # coming apart: the blade is in three pieces
        for lo, hi in ((-1, -.38), (-.28, .30), (.42, 1)): fz, bz, yy = crescent(d, rng, bow=.42, fat=.19, lo=lo, hi=hi, n=11, bite=.12, rim=.018)
        mass(d, rng, fz, bz, yy, 6, .25, .85, .07, .14, .017); flecks(d, rng, 12, .10, 1.5, .30, size=(.12, .42)); hairs(d, rng, 2, .42)
    else:
        for lo, hi in ((-.94, -.60), (-.36, -.02), (.18, .46), (.66, .95)): crescent(d, rng, bow=.42, fat=.09, lo=lo, hi=hi, n=8, bite=.1, rim=.014)
        flecks(d, rng, 18, -.10, 1.5, .36, size=(.12, .42), white=.2)
    return d
def great(i):
    rng = random.Random(500 + i * 13); d = Draw()
    if i == 1:
        fz, bz, yy = crescent(d, rng, bow=.52, fat=.46, peak=.10, col=WHITE, edge=RED, rim=.040, th=.20, n=34); tail(d, rng, fz, bz, yy, 18, .20, .70, .06, .15, .45, .018); hairs(d, rng, 4, .52); return d
    if i <= 5:
        k = i - 2; pk = (.16, .04, .24, -.06)[k]
        fz, bz, yy = crescent(d, rng, bow=.54, fat=(.40, .44, .37, .42)[k], peak=pk, bite=.12, th=.17, n=36, rim=.020)
        # a second, thinner blade over it and one under it: seen from behind the cut has a mouth, not an edge
        for s in (-1, 1): crescent(d, rng, half=.90, bow=.40, fat=.15, peak=pk * .6, y=0, arch=s * .17, bite=.16, th=.22, n=24, rim=.015)
        crescent(d, rng, half=.80, bow=.60, fat=.030, peak=pk, n=20, col=RED, edge=RED, rim=.004, th=.9)          # the red line in the edge
        mass(d, rng, fz, bz, yy, 15, .45, 1.65, .13, .27, .017, big=.45); tail(d, rng, fz, bz, yy, 13, .20, .80, .035, .09, .70, .011, start=.3); flecks(d, rng, 16, .75, 2.5, .36, size=(.10, .42)); hairs(d, rng, 7, .54, 1.6, w=(.007, .016)); return d
    if i == 6:
        for lo, hi in ((-1, -.62), (-.52, -.10), (.02, .36), (.48, 1)): fz, bz, yy = crescent(d, rng, bow=.54, fat=.22, lo=lo, hi=hi, n=13, bite=.16, rim=.016)
        mass(d, rng, fz, bz, yy, 11, .35, 1.5, .05, .12, .013); flecks(d, rng, 26, .0, 2.5, .40, size=(.12, .54)); hairs(d, rng, 3, .54); return d
    for lo, hi in ((-.96, -.74), (-.52, -.30), (-.10, .12), (.34, .58), (.78, .97)): crescent(d, rng, bow=.54, fat=.09, lo=lo, hi=hi, n=8, bite=.1, rim=.012)
    flecks(d, rng, 34, -.2, 2.4, .5, size=(.12, .55), white=.2); return d
def sword(i):
    """drawn like a page of ink: grip, ragged guard, a slab of a blade with one torn edge and a red line down the middle"""
    rng = random.Random(900 + i * 5); d = Draw(); L = 2.35; X = V3(1, 0, 0)
    d.ink([V3(.055, y, 0) for y in (-.62, -.3, .10)], [V3(-.055, y, 0) for y in (-.62, -.3, .10)], [V3(0, y, 0) for y in (-.62, -.3, .10)], [V3(0, 0, .05)] * 3, .018, long=1)
    d.ink([V3(.10, y, 0) for y in (-.74, -.66, -.58)], [V3(-.10, y, 0) for y in (-.74, -.66, -.58)], [V3(0, y, 0) for y in (-.74, -.66, -.58)], [V3(0, 0, .07)] * 3, .018, long=1)
    for s in (-1, 1): d.spike(V3(0, .14, 0), (s, rng.uniform(.10, .30), 0), rng.uniform(.42, .54), .17, (0, 1, 0), .018, bend=.18 * s, th=.5)
    n = 24; F, B, M, H = [], [], [], []
    for k in range(n):
        u = k / (n - 1); y = .12 + L * u; w = .235 + .055 * u - .02 * math.sin(u * 9 + i); tip = min(1, (1 - u) / .15); jag = (.030 * math.sin(u * 37 + i * 2.1) + .022 * math.sin(u * 71 + i)) * (1 if u > .06 else 0)
        F.append(V3((w + jag) * tip ** .8, y - .10 * (1 - tip), 0)); B.append(V3(-(w - .02) * (.25 + .75 * tip) * (1 if u < .999 else .05), y, 0)); M.append(V3(.0, y, 0)); H.append(V3(0, 0, .055 * (.35 + .65 * tip)))
    d.ink(F, B, M, H, .024)
    for z in (-1, 1): d.solid([V3(.030, y, z * .062) for y in (.34, 1.2, 1.95)], [V3(-.030, y, z * .062) for y in (.34, 1.2, 1.95)], [V3(0, y, z * .066) for y in (.34, 1.2, 1.95)], [V3(0, 0, .008)] * 3, RED)
    for k in range(9): y = rng.uniform(.3, 2.2); d.spike(V3(.20, y, 0), (1, rng.uniform(-1.4, -.5), rng.uniform(-.3, .3)), rng.uniform(.14, .42), rng.uniform(.06, .12), (0, 1, 0), .014, bend=-.15)          # torn on the cutting side, streaming back
    for k in range(7): y = rng.uniform(.2, 2.4); d.spike(V3(rng.uniform(.35, .62), y, rng.uniform(-.1, .1)), (.5, -1, 0), rng.uniform(.10, .26), .035, (1, .4, 0), .010, back=.5, n=5)
    return d
def cut(i):
    rng = random.Random(1300 + i * 3); d = Draw(); n = 18; F, B, M, H = [], [], [], []; pk = (.62, .40, .55, .30)[i - 1]; w0 = (.060, .070, .050, .062)[i - 1]
    for k in range(n):
        u = k / (n - 1); x = -1 + 2 * u; w = w0 * (max(0, u / pk) ** .8 if u < pk else max(0, (1 - u) / (1 - pk)) ** .7) * (1 + .20 * math.sin(u * 43 + i)); b = .018 * math.sin(u * 3.1 + i); F.append(V3(x, b + w, 0)); B.append(V3(x, b - w, 0)); M.append(V3(x, b, 0)); H.append(V3(0, 0, w * .55))
    d.ink(F, B, M, H, .020)
    for k in range(rng.randint(4, 6)): x = rng.uniform(-.75, .8); s = rng.choice((-1, 1)); d.spike(V3(x, 0, 0), (-1, s * rng.uniform(.12, .30), 0), rng.uniform(.14, .40), rng.uniform(.03, .05), (0, 1, 0), .012, th=.5)
    for k in range(2): x = rng.uniform(-.7, 0); y = rng.choice((-1, 1)) * rng.uniform(.09, .15); d.solid([V3(x + a, y + .008 * m, 0) for a, m in ((0, 0), (.4, 1), (.9, 0))], [V3(x + a, y - .008 * m, 0) for a, m in ((0, 0), (.4, 1), (.9, 0))], [V3(x + a, y, 0) for a in (0, .4, .9)], [V3(0, 0, .006)] * 3, WHITE)
    return d
def sliver(i):
    rng = random.Random(1700 + i); d = Draw(); d.spike(V3(0, 0, 0), (1, 0, 0), 2.0, (.26, .20, .32)[i - 1], (0, 1, 0), .040, bend=(.06, -.09, .03)[i - 1], th=.5, n=7, power=.8, back=.5)
    return d
SETS = [("Kai", kai, 6), ("Great", great, 7), ("Sword", sword, 3), ("Cut", cut, 4), ("Sliver", sliver, 3)]
# ------------------------------------------------------------------ a quick look without Blender
def shot(d, cam, size=360, look=(0, 0, .3), fov=30, bg=(52, 40, 36), up=(0, 1, 0)):
    import cv2
    S = size * 2; V = np.array(d.v); cam, look = np.array(cam, float), np.array(look, float); f = unit(look - cam); r = unit(np.cross(f, up)); u = np.cross(r, f); P = V - cam; z = P @ f; k = S / 2 / math.tan(math.radians(fov / 2)); X = np.stack([S / 2 + P @ r * k / z, S / 2 - P @ u * k / z], 1)
    img = np.full((S, S, 3), bg, np.uint8); T = np.array(d.f); a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; N = np.cross(b - a, c - a); vis = ((cam - a) * N).sum(1) > 0; dep = z[T].max(1) * .5 + z[T].mean(1) * .5
    for t in sorted(np.nonzero(vis)[0], key=lambda t: -dep[t]): cv2.fillConvexPoly(img, np.round(X[T[t]] * 8).astype(np.int32), tuple(int(255 * min(1, q) ** (1 / 2.2)) for q in d.c[t][::-1]), cv2.LINE_AA, 3)
    return cv2.resize(img, (size, size), interpolation=cv2.INTER_AREA)
if __name__ == "__main__":
    import cv2; D = {(n, i): fn(i) for n, fn, k in SETS for i in range(1, k + 1)}; rows = []
    for n, fn, k in SETS:
        cams = {"Sword": [(0, .8, -7), (5, 1.5, 5)], "Cut": [(0, 0, 4.4)], "Sliver": [(0, 0, 4.4)]}.get(n, [(0, 4.6, 3.2), (.6, 1.5, 5.0), (3.4, 1.6, -2.6)])
        for cm in cams: rows.append(np.hstack([shot(D[(n, i)], cm, 270, look=(0, .75, 0) if n == "Sword" else (0, 0, .25) if len(cams) > 2 else (0, 0, 0)) if i <= k else np.full((270, 270, 3), 255, np.uint8) for i in range(1, 8)]))
    if len(sys.argv) > 1 and sys.argv[1] != "-": cv2.imwrite(sys.argv[1], np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])
    for q, d in D.items(): v = np.array(d.v); print(q, len(d.f), "triangles", np.round(v.min(0), 2), np.round(v.max(0), 2))
    if len(sys.argv) > 2:
        import bpy, json
        bpy.ops.wm.read_factory_settings(use_empty=True); info = {}; X = 0
        for (n, i), d in D.items():
            v = np.array(d.v); c = (v.min(0) + v.max(0)) / 2; X += 6; name = "%s_%d" % (n, i); me = bpy.data.meshes.new(name); w = v - c; me.from_pydata([(p[0], -p[2], p[1]) for p in w], [], d.f); at = me.color_attributes.new("Col", 'BYTE_COLOR', 'CORNER')
            for p in me.polygons:
                q = d.c[p.index]
                for li in p.loop_indices: at.data[li].color = (*q, 1)
                p.use_smooth = False
            me.update(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.location = (X, 0, 0); s = v.max(0) - v.min(0); info[name] = dict(C=[round(float(x), 5) for x in c], S=[round(float(x), 5) for x in s], x=X)
        for o in bpy.context.scene.objects: o.select_set(True)
        bpy.context.view_layer.objects.active = o; bpy.ops.wm.save_as_mainfile(filepath=sys.argv[2].replace(".fbx", ".blend"), compress=True)
        bpy.ops.export_scene.fbx(filepath=sys.argv[2], use_selection=True, object_types={'MESH'}, global_scale=.01, apply_unit_scale=True, bake_space_transform=True, axis_forward='-Z', axis_up='Y', mesh_smooth_type='OFF', use_tspace=False, bake_anim=False, use_triangles=True, colors_type='SRGB'); json.dump(info, open(sys.argv[2].replace(".fbx", ".json"), "w"), indent=0); print("fbx", len(info))
