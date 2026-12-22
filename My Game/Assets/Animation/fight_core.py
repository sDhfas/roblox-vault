# fight_core.py -- combat animation core v5 (2026-12-21), Blender R6 rig, Rule 14.
# New compared with r6_ik.py:
#   * PLANTED FEET: a foot stays exactly on its floor spot. The body moves over it: the leg turns about the hip and slides
#     into the torso when the hips drop (R6 "bent knees"), so crouching and turning never drags a foot.
#   * SLIDING ARMS: a straight R6 arm can't bend, so a punch is chambered by pulling the arm back along itself and thrown by
#     shooting it out. Also used for the bow draw (the string hand travels in a straight line back to the chest).
#   * hands can be placed on a POINT (hand_at), so both hands really meet on the bow / the floor / each other.
# Pose channels: root=(pitch -fwd, yaw +left, roll), p=(right, up, back) studs, rf/lf=(x, lift, z) sole centre,
#   ry/ly = foot yaw (+left), ra/la = (fwd, right, up, slide), head=(pitch +up, yaw) in the world.
import math
try: import bpy          # Blender's own mathutils (must be loaded first)
except ImportError: pass
from mathutils import Matrix, Vector, Quaternion
FPS = 60
def R(x, y, z): return Matrix.Rotation(math.radians(x), 3, 'X') @ Matrix.Rotation(math.radians(y), 3, 'Y') @ Matrix.Rotation(math.radians(z), 3, 'Z')
def eul(M): e = M.to_euler('ZYX'); return (math.degrees(e.x), math.degrees(e.y), math.degrees(e.z))
CH = ("root", "p", "rf", "lf", "ry", "ly", "ra", "la", "head", "nk", "nw", "rt", "lt", "au", "cr")
REST = dict(nk=(0, 0, 0), nw=0, rt=0, lt=0, au=0, cr=0)      # neck angles relative to the chest + their weight | twist of the arms about their own axis
# au = 1: p[1] is ignored, the hips ride as high as the legs reach (minus cr = crouch). Low comes from a WIDE stance, not from legs that
# disappear into the body: those stick out through the clothes (Sukuna's coat).
DOWN = Vector((0, -1, 0)); FIST = 1.42; OUT_MAX = .14
def wv(a): return Vector((a[1], a[2], -a[0])).normalized()
def shoulder(side, root, p): return Vector(p) + R(*root) @ Vector((side, .5, 0))
def swing(d, Rr):
    q = DOWN.rotation_difference((Rr.transposed() @ d).normalized()); return q.to_matrix()
def fist(side, root, p, arm):
    Rr = R(*root); d = wv(arm); M = swing(d, Rr)
    return shoulder(side, root, p) + Rr @ (M @ Vector((side * .5, -FIST, 0))) + d * arm[3]
def hand_at(side, root, p, tgt):
    """arm channel that puts the fist on tgt = (fwd, right, up) from the HumanoidRootPart"""
    T = Vector((tgt[1], tgt[2], -tgt[0])); Rr = R(*root); S = shoulder(side, root, p); d = (T - S).normalized(); s = 0
    for _ in range(40):
        off = Rr @ (swing(d, Rr) @ Vector((side * .5, 0, 0))); v = T - S - off; d = v.normalized(); s = v.length - FIST
    return (-d.z, d.x, d.y, round(s, 3))

def foot_at(side, root, p, d, n=2.1, fy=0):
    """rf / lf channel for a leg in the air: sole n studs from the hip in the direction d = (fwd, right, up); fy = that foot's yaw"""
    Rr = R(*root); v = wv(d); h = Vector(p) + Rr @ Vector((side, -1, 0)) + DOWN.rotation_difference(v).to_matrix() @ R(0, fy, 0) @ Vector((-side * .5, 0, 0))
    q = h + v * n; return (round(q.x, 3), round(q.y + 3, 3), round(q.z, 3))
# LIFE (v6, user: "too blocky, add some life"): flow = {"ra": (w, z), "la": (w, z), "head": (w, z), "p": (w, z)}
#   those parts are not glued to their keys: they are damped springs chasing them (w = stiffness rad/s, z = damping), so they
#   drag behind the body, swing past and settle. tight = {"ra": [(t0, t1), ...]}: there the limb is on its key exactly (a strike).
#   The hips turn first, the lean comes a hair later, the side tilt last.
TIGHT = (200.0, 1.0); LEAD = (.006, -.012, .030)      # delay of pitch, yaw (early), roll
class Clip:
    def __init__(self, name, base, loop=False, lag=(.0, .03), free=(), flow=None, tight=None):
        self.flow, self.tight = flow, tight or {}
        self.name, self.loop, self.lag, self.free = name, loop, lag, dict(free)   # lag = arms, head; free = arms that drag: {"la": .03}
        self.keys = [(0.0, {**REST, **base}, "auto" if loop else "stop")]; self.events = []
    def k(self, t, mode="auto", ev=None, **ch):
        q = dict(self.keys[-1][1]); q.update(ch); self.keys.append((t, q, mode))
        if ev: self.events.append((t, ev))
        return self
    def _sim(self, n):
        """spring states per frame for the loose channels"""
        SUB = 10; dt = 1 / (FPS * SUB); T = self.keys[-1][0]; out = {c: [] for c in self.flow}
        for c, (w0, z0) in self.flow.items():
            x = list(self.at(c, 0)); v = [0.0] * len(x)
            for f in range((n * 4 if self.loop else n) + 1):
                if f:
                    for i in range(SUB):
                        t = (f - 1) / FPS + (i + 1) * dt; g = 0
                        for a, b in self.tight.get(c, ()):
                            u = min(1, max(0, (t - (a - .035)) / .035)) * min(1, max(0, 1 - (t - b) / .05)); g = max(g, u * u * (3 - 2 * u))
                        w = w0 + (TIGHT[0] - w0) * g; z = z0 + (TIGHT[1] - z0) * g
                        e = 0 if self.loop else max(0, 1 - (T - t) / .28); w *= 1 + 2.2 * e; z = z + (1 - z) * e          # really ends in the last pose
                        tg = self.at(c, t + g * 2 / TIGHT[0])      # (looks ahead by exactly the lag of the stiff spring: on the key at the hit)
                        for j in range(len(x)): v[j] += (w * w * (tg[j] - x[j]) - 2 * z * w * v[j]) * dt; x[j] += v[j] * dt
                if not self.loop or f >= n * 3: out[c].append(tuple(x))
        return out
    def track(self):
        ts = [k[0] for k in self.keys]; md = [k[2] for k in self.keys]; n = len(ts); tr = {}
        for c in CH:
            vs = [tuple(k[1][c]) if isinstance(k[1][c], (tuple, list)) else (k[1][c],) for k in self.keys]
            tin, tout = [], []
            for i in range(n):
                L = lambda a, b: [(y - x) / (ts[b] - ts[a]) for x, y in zip(vs[a], vs[b])]
                if self.loop and i in (0, n - 1):
                    h = (ts[1] - ts[0]) + (ts[-1] - ts[-2]); m = [((b - a) + (d - e)) / h for a, b, e, d in zip(vs[0], vs[1], vs[-2], vs[-1])]
                elif i == 0: m = L(0, 1) if n > 1 else [0] * len(vs[0])
                elif i == n - 1: m = L(n - 2, n - 1)
                else:   # limited slope: never overshoots a key by itself (overshoot is authored, not accidental)
                    a, b = L(i - 1, i), L(i, i + 1); m = [0 if x * y <= 0 else 3 * x * y / (max(abs(x), abs(y)) + 2 * min(abs(x), abs(y))) * (1 if x > 0 else 1) * (1) if False else (0 if x * y <= 0 else 2 * x * y / (x + y)) for x, y in zip(a, b)]
                if md[i] == "stop": tin.append([0] * len(m)); tout.append([0] * len(m))
                elif md[i] == "sharp": tin.append([1.7 * x for x in L(i - 1, i)]); tout.append([.25 * x for x in L(i, i + 1)] if i < n - 1 else [0] * len(m))
                else: tin.append(m); tout.append(m)
            tr[c] = (vs, tin, tout)
        self._t = (ts, tr); return self
    def at(self, c, t):
        ts, tr = self._t; vs, ti, to = tr[c]; T = ts[-1]
        if self.loop: t = t % T
        if t <= 0: return vs[0]
        if t >= T: return vs[-1]
        i = 0
        while ts[i + 1] < t: i += 1
        h = ts[i + 1] - ts[i]; u = (t - ts[i]) / h; u2, u3 = u * u, u ** 3
        return tuple((2*u3-3*u2+1)*a + (u3-2*u2+u)*h*ma + (3*u2-2*u3)*b + (u3-u2)*h*mb for a, ma, b, mb in zip(vs[i], to[i], vs[i+1], ti[i+1]))
    def lead(self, t):
        """the turn of the hips a hair early, the side tilt a hair late (only clips with flow)"""
        if not self.flow: return self.at("root", t)
        T = self.keys[-1][0]; return tuple(self.at("root", (t - LEAD[i]) % T if self.loop else max(0, min(T, t - LEAD[i])))[i] for i in range(3))
    def leg(self, side, ft, fy, P, Rr, dd=None, low=0, n=80):
        """a straight leg from the hip to its spot on the floor: orientation, axis, slide"""
        piv = P + Rr @ Vector((side, -1, 0)); tgt = Vector((ft[0], -3 + max(ft[1], 0), ft[2])); Y = R(0, fy, 0)
        M = Y; dd = DOWN.copy() if dd is None else dd; lw = min(1, max(0, 1.5 - ft[1]))        # (a leg in the air does not care about its lowest corner)
        for _ in range(n):                                              # leg axis runs hip -> sole (the leg hangs .5 inside of the hip joint)
            off = M @ Vector((-side * .5, 0, 0)); d = tgt - Vector((0, min(low * lw, ft[1] + low), 0)) - piv - off; dd = (dd * .6 + d.normalized() * .4).normalized(); M = DOWN.rotation_difference(dd).to_matrix() @ Y
            low += .4 * (min((M @ Vector((x, 0, z))).y for x in (-.5, .5) for z in (-.5, .5)) - low)   # tilted sole: its lowest corner touches the floor
        return M, d, d.length - 2, dd, low
    def ride(self, sim, n):
        """hip height per frame for au = 1: the highest the planted legs allow (a lifted foot lets go gradually)"""
        out = []; st = {1: (None, 0), -1: (None, 0)}; y = self.at("p", 0)[1]
        for f in range(n + 1):
            t = f / FPS; g = lambda c: sim[c][f] if c in sim else self.at(c, t); p = g("p")
            root = self.lead(t); Rr = R(*root)
            for it in range(40 if f == 0 else 10):
                e = 9
                for side, c, cy in ((1, "rf", "ry"), (-1, "lf", "ly")):
                    ft = g(c); M, d, s, dd, low = self.leg(side, ft, g(cy)[0], Vector((p[0], y, p[2])), Rr, st[side][0], st[side][1], 8); st[side] = (dd, low)
                    e = min(e, (.04 + 4 * max(0, ft[1]) - s) / max(.4, -dd.y))
                y += .7 * max(-.4, min(.4, e))
            out.append(y)
        k = [1, 3, 5, 6, 5, 3, 1]; w = len(k) // 2
        return [sum(k[j + w] * (out[(f + j) % n] if self.loop else out[min(n, max(0, f + j))]) for j in range(-w, w + 1)) / sum(k) for f in range(n + 1)]
    def bake(self):
        self.track(); n = int(round(self.keys[-1][0] * FPS)); rows = []; prev = {}; self.over = (-9, 0, '')
        sim = self._sim(n) if self.flow else {}; hips = self.ride(sim, n) if any(k[1]["au"] for k in self.keys) else None
        for f in range(n + 1):
            t = f / FPS; g = lambda c, l=0: sim[c][f] if c in sim else self.at(c, t - l if (self.loop or t - l > 0) else 0)
            root = self.lead(t)
            p = g("p"); Rr = R(*root); RT = Rr.transposed()
            if hips: au = min(1, max(0, g("au")[0])); p = (p[0], p[1] + (hips[f] - g("cr")[0] - p[1]) * au, p[2])
            P = Vector(p); row = [*root, *p]
            hd = g("head", self.lag[1]); HM = RT @ R(hd[0], hd[1], hd[2] if len(hd) > 2 else 0); nw = min(1, max(0, g("nw")[0]))
            if nw > 0: HM = HM.to_quaternion().slerp(R(*g("nk")).to_quaternion(), nw).to_matrix()
            row += eul(HM)
            ap = []
            for side, c in ((1, "ra"), (-1, "la")):
                a = g(c, self.lag[0] + self.free.get(c, 0)); d = (RT @ wv(a)).normalized(); q0 = DOWN.rotation_difference(d)
                if c in prev:                                                   # no roll about the arm from frame to frame, spare roll let out slowly
                    pq = prev[c]; q = (pq @ DOWN).rotation_difference(d) @ pq; ax, an = (q0 @ q.inverted()).to_axis_angle(); an = (an + math.pi) % (2 * math.pi) - math.pi
                    left = (n - f) / FPS; k = 1 - math.exp(-5 / FPS); k = max(k, 1 / max(1, left * FPS + 1)) if left < .3 and not self.loop else k
                    q0 = Quaternion(ax, an * k) @ q
                prev[c] = q0.copy(); tw = g("rt" if side > 0 else "lt")[0]
                row += eul((q0 @ Quaternion((0, 1, 0), math.radians(tw))).to_matrix()); ap.append(d * a[3])
            lp = []
            for side, c, cy in ((1, "rf", "ry"), (-1, "lf", "ly")):
                M, d, s, _, _ = self.leg(side, g(c), g(cy)[0], P, Rr); self.over = max(self.over, (round(s, 2), round(t, 2), c))         # + = has to reach further, - = bends (slides up into the body)
                s = min(s, OUT_MAX); row += eul(M); lp.append(RT @ (d.normalized() * s))
            row += [*ap[0], *ap[1], *lp[0], *lp[1]]; rows.append(row)
        return rows
# row: 0-2 root | 3-5 p | 6-8 neck | 9-11 rarm | 12-14 larm | 15-17 rleg | 18-20 lleg (upright) | 21-23 rarm p | 24-26 larm p | 27-29 rleg p | 30-32 lleg p (torso axes)
BOX = {"torso": ((2, 2, 1), (0, 0, 0)), "head": ((1.2, 1.2, 1.2), (0, .5, 0)), "arm": ((1, 2, 1), (.5, -.5, 0)), "leg": ((1, 2, 1), (-.5, -1, 0))}
def parts(row):
    Rr = R(*row[0:3]); P = Vector(row[3:6]); out = {"torso": (Rr, P)}
    out["head"] = (Rr @ R(*row[6:9]), P + Rr @ Vector((0, 1, 0)))
    for k, side, a, b in (("rarm", 1, 9, 21), ("larm", -1, 12, 24)): out[k] = (Rr @ R(*row[a:a+3]), P + Rr @ (Vector((side, .5, 0)) + Vector(row[b:b+3])))
    for k, side, a, b in (("rleg", 1, 15, 27), ("lleg", -1, 18, 30)): out[k] = (R(*row[a:a+3]), P + Rr @ (Vector((side, -1, 0)) + Vector(row[b:b+3])))
    return out
def corners(k, M, o):
    side = -1 if k in ("larm", "lleg") else 1; s, c = BOX[k[1:] if k[1:] in BOX else k]; c = (c[0] * side, c[1], c[2])
    return [o + M @ Vector((c[0] + x * s[0] / 2, c[1] + y * s[1] / 2, c[2] + z * s[2] / 2)) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
def sole(k, M, o): c = corners(k, M, o); return (c[0] + c[1] + c[4] + c[5]) / 4, min(q.y for q in c)
def report(c, rows=None):
    rows = rows or c.bake(); w = {}; NM = {"root": 0, "neck": 6, "rarm": 9, "larm": 12, "rleg": 15, "lleg": 18}
    for k, i in NM.items():
        m = (0, 0)
        for f in range(1, len(rows)):
            a = math.degrees(R(*rows[f-1][i:i+3]).to_quaternion().rotation_difference(R(*rows[f][i:i+3]).to_quaternion()).angle) % 360; a = min(a, 360 - a); m = max(m, (round(a), f))
        w[k] = m[0]
    pen = min(sole(k, *parts(r)[k])[1] for r in rows for k in ("rleg", "lleg")) + 3
    sl = max(max(0, -min(0, .0)) for r in rows)
    slide = 0
    for f in range(1, len(rows)):
        t = f / FPS
        for k, ch in (("rleg", "rf"), ("lleg", "lf")):
            a, b = c.at(ch, t - 1 / FPS), c.at(ch, t); 
            if a[1] < .02 and b[1] < .02 and abs(a[0]-b[0]) + abs(a[2]-b[2]) < 1e-4:
                q0, q1 = sole(k, *parts(rows[f-1])[k])[0], sole(k, *parts(rows[f])[k])[0]; slide = max(slide, math.hypot(q1.x-q0.x, q1.z-q0.z))
    return "%-14s len %.2f  turn/frame %s  under floor %.2f  planted foot moves %.3f  longest leg %s" % (c.name, c.keys[-1][0], w, min(0, pen), slide, c.over)

# ------------------------------------------------------------ quick preview (z-buffer), one tile per time
import numpy as np, cv2
COL = {"torso": (215, 110, 60), "head": (170, 205, 245), "rarm": (70, 70, 225), "larm": (95, 200, 80), "rleg": (60, 190, 235), "lleg": (200, 110, 170)}
F6 = [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
def tile(row, cam, size=230, look=(0, -.6, -.3), label="", extra=None, fov=34, scale=1):
    cam, look = Vector(cam), Vector(look); f = (look - cam).normalized(); r = f.cross(Vector((0, 1, 0))).normalized(); u = r.cross(f); k = size / 2 / math.tan(math.radians(fov / 2))
    img = np.full((size, size, 3), (232, 226, 220), np.uint8); zb = np.full((size, size), 1e9, np.float32)
    def pr(q): v = q - cam; z = v.dot(f); return (size/2 + v.dot(r) * k / z, size/2 - v.dot(u) * k / z, z)
    polys = [([Vector((x, -3, z)) for x, z in ((i, j), (i+1, j), (i+1, j+1), (i, j+1))], (196, 190, 182) if (i + j) % 2 else (208, 202, 194), None) for i in range(-4, 4) for j in range(-6, 4)]
    for nme, (M, o) in parts(row).items():
        cs = corners(nme, M, o); ctr = sum(cs, Vector()) / 8
        for a in F6:
            q = [cs[i] for i in a]; polys.append((q, COL[nme], ctr))
        if nme == "head":
            for dx in (-.25, .25): polys.append(([o + M @ Vector((dx + a, .6 + b, -.605)) for a, b in ((-.1, -.12), (.1, -.12), (.1, .12), (-.1, .12))], (30, 30, 30), 0))
    for e in (extra or []): polys.append(e)
    L = Vector((-.45, .8, -.4)).normalized()
    for q, col, ctr in polys:
        nn = (q[1] - q[0]).cross(q[2] - q[0]); nn = nn.normalized() if nn.length > 1e-9 else L
        if isinstance(ctr, Vector) and nn.dot(q[0] - ctr) < 0: nn = -nn
        sh = 1 if not isinstance(ctr, Vector) else .55 + .45 * max(0, nn.dot(L)); v = [pr(x) for x in q]
        if min(x[2] for x in v) < .1: continue
        for tri in ((0, 1, 2), (0, 2, 3)):
            (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = [v[i] for i in tri]; xa, xb = max(0, int(min(x0, x1, x2))), min(size - 1, int(max(x0, x1, x2)) + 1); ya, yb = max(0, int(min(y0, y1, y2))), min(size - 1, int(max(y0, y1, y2)) + 1)
            D = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
            if xa > xb or ya > yb or abs(D) < 1e-6: continue
            X, Y = np.meshgrid(np.arange(xa, xb + 1) + .5, np.arange(ya, yb + 1) + .5); a = ((y1 - y2) * (X - x2) + (x2 - x1) * (Y - y2)) / D; b = ((y2 - y0) * (X - x2) + (x0 - x2) * (Y - y2)) / D; g = 1 - a - b
            z = a * z0 + b * z1 + g * z2; s = zb[ya:yb+1, xa:xb+1]; m = (a >= -1e-4) & (b >= -1e-4) & (g >= -1e-4) & (z < s - 1e-4); s[m] = z[m]; img[ya:yb+1, xa:xb+1][m] = [int(c * sh) for c in col]
    cv2.putText(img, label, (5, 15), cv2.FONT_HERSHEY_SIMPLEX, .42, (20, 20, 20), 1, cv2.LINE_AA); return img
CAM = {"q": (-6.5, 1.8, -7.5), "s": (-10.5, .6, -.6), "f": (0, 1.2, -11), "r": (6.5, 1.8, -7.5), "b": (4.5, 3, 9.5), "t": (-.1, 13, -.6)}
def sheet(c, times, path, cams=("q", "s"), size=230, extra=None, cols=10):
    rows = c.bake(); out = []
    for i in range(0, len(times), cols):
        for cm in cams:
            ts = times[i:i+cols]; line = [tile(rows[min(len(rows) - 1, int(round(t * FPS)))], CAM[cm], size, label="%s %.2f" % (cm, t), extra=extra(c, t) if extra else None) for t in ts]
            line += [np.full((size, size, 3), 255, np.uint8)] * (min(cols, len(times)) - len(line)); out.append(np.hstack(line))
    cv2.imwrite(path, np.vstack(out), [cv2.IMWRITE_JPEG_QUALITY, 85]); return rows
def trouble(c, n=6):
    rows = c.bake(); L = []
    for f in range(1, len(rows)):
        t = f / FPS
        for k, ch in (("rleg", "rf"), ("lleg", "lf")):
            a, b = c.at(ch, t - 1 / FPS), c.at(ch, t); q0, _ = sole(k, *parts(rows[f-1])[k]); q1, lo = sole(k, *parts(rows[f])[k])
            if a[1] < .02 and b[1] < .02 and abs(a[0]-b[0]) + abs(a[2]-b[2]) < 1e-4: L.append((round(math.hypot(q1.x-q0.x, q1.z-q0.z), 3), "slide", k, round(t, 2)))
            L.append((round(max(0, -3 - lo), 3), "under", k, round(t, 2)))
            m = math.degrees(R(*rows[f-1][{"rleg":15,"lleg":18}[k]:][:3]).to_quaternion().rotation_difference(R(*rows[f][{"rleg":15,"lleg":18}[k]:][:3]).to_quaternion()).angle) % 360; L.append((round(min(m, 360-m) / 100, 3), "turn%", k, round(t, 2)))
    return sorted(L, reverse=True)[:n]
