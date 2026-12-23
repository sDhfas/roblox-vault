# air8.py -- flips, spins and grabs for r6lib (2026-12-22). The body may now turn over completely:
#   * lean / turn just keep counting (one backflip = -360, the next one -720), so every curve stays smooth and can be edited
#   * limbs in the air are keyed as seen FROM THE BODY (a tucked knee stays tucked while he goes round) and written to the controls
#     every second frame; a foot that leaves or meets the ground starts / ends exactly on its floor spot
#   * the body flies on a real throw curve, turning round its centre of mass, not round the middle of the chest
import math, bpy, r6lib as A
from mathutils import Vector, Matrix, Euler
rad, deg = math.radians, math.degrees
def curve(keys):
    """smooth curve through [(frame, value or tuple)] that never swings past a key"""
    ks = sorted(keys, key=lambda k: k[0]); X = [k[0] for k in ks]; V = [k[1] if isinstance(k[1], (tuple, list)) else (k[1],) for k in ks]; one = not isinstance(ks[0][1], (tuple, list)); n, m = len(X), len(V[0]); T = [[0.0] * m for _ in X]
    for i in range(n):
        for j in range(m):
            a = (V[i][j] - V[i-1][j]) / (X[i] - X[i-1]) if i else None; b = (V[i+1][j] - V[i][j]) / (X[i+1] - X[i]) if i < n - 1 else None
            if a is None or b is None: T[i][j] = (b if a is None else a) or 0
            else: T[i][j] = 0 if a * b <= 0 else 3 * (X[i+1] - X[i-1]) / ((2 * X[i+1] - X[i] - X[i-1]) / a + (X[i+1] + X[i] - 2 * X[i-1]) / b)
    def at(f):
        if f <= X[0]: r = V[0]
        elif f >= X[-1]: r = V[-1]
        else:
            i = max(k for k in range(n - 1) if X[k] <= f); h = X[i+1] - X[i]; u = (f - X[i]) / h; a, b, c, d = 2*u**3 - 3*u*u + 1, u**3 - 2*u*u + u, 3*u*u - 2*u**3, u**3 - u*u
            r = tuple(a * p + b * h * q + c * r2 + d * h * s for p, q, r2, s in zip(V[i], T[i], V[i+1], T[i+1]))
        return r[0] if one else tuple(r)
    return at
def sm(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
class Take(A.Take):
    def __init__(self, name, end, loop=False):
        super().__init__(name, end, loop)
        for n in ("C_footR", "C_footL", "C_head"): bpy.data.objects[n].rotation_mode = 'YZX'          # a foot in the air carries the whole turn of the body
    def flight(self, f0, f1, a, b, h, com=.55, step=2):
        """hips keys for a jump: from a = (right, forward, height of the chest) to b, h studs up. com = how far the centre of mass sits under the chest"""
        out = []; F = list(range(f0, f1, step)) + [f1]; off = lambda f: self.Rot(f) @ Vector((0, 0, com)) - Vector((0, 0, com))
        A0, B0 = Vector(a) - off(f0), Vector(b) - off(f1)
        for f in F:
            u = (f - f0) / (f1 - f0); c = A0.lerp(B0, u) + Vector((0, 0, 4 * h * u * (1 - u))) + off(f); out.append((f, (c.x, c.y, ("abs", c.z)), "auto"))
        return out
    # ---- user, 2026-12-22: "the legs are looking goofy, they are like clipping within the body". R6 has no knees: when the body sits closer to one
    # foot than to the other, or simply lower than the legs are long, the leg gets pushed up into the torso and its corners come out in front.
    # So the hips always stand where BOTH legs are (almost) full length; he gets low by standing wide, not by sinking into his own legs.
    SINK = .12          # the most a leg may be pushed in on purpose (an impact)
    HIPS = True; KEEP = .03; TURN = None          # TURN = how far a foot may point away from the chest (None = as authored)
    def hips(self, keys, lead=(0, 0, 0), ends=(8, 10)):
        """as before (right, forward, crouch), then moved to where the legs fit. ends = frames at the start / end over which that fades in / out"""
        super().hips(keys, lead)
        if not self.HIPS: return
        N = self.end; foot = {S: [self.ev("foot" + S, "location", f) for f in range(N + 1)] for S in "RL"}; P = [self.Pos(f) for f in range(N + 1)]; Q = [self.Rot(f) for f in range(N + 1)]; L = A.SOLE + .03
        fly = [any(f in self.air.get(S, ()) for S in "RL") and min(foot["R"][f][2], foot["L"][f][2]) > .03 for f in range(N + 1)]
        yaw = {S: [(self.fc("foot" + S, "rotation_euler", 2).evaluate(f)) for f in range(N + 1)] for S in "RL"}
        def tall(f, x, y, S):          # height of the chest on this leg alone. A tilted leg stands on the edge of its sole (the rig lifts it by e): that counts too
            h = Q[f] @ Vector((.5 if S == "R" else -.5, 0, -1)); p = foot[S][f]; dx, dy = x + h.x - p[0], y + h.y - p[1]; w = yaw[S][f]; d2 = dx * dx + dy * dy; v = math.sqrt(max(.4, L * L - d2))
            return v + max(0, 1 - p[2] * 1.6) * .5 * (abs(dx * math.cos(w) + dy * math.sin(w)) + abs(dy * math.cos(w) - dx * math.sin(w))) / max(1, math.sqrt(d2 + v * v)) - h.z
        out = []
        for f in range(N + 1):
            if fly[f]: out.append(P[f].copy()); continue
            x, y = P[f].x, P[f].y; on = [S for S in "RL" if foot[S][f][2] < .05] or ["R", "L"]
            c = min(tall(f, x, y, S) + foot[S][f][2] for S in on) - P[f].z; c = min(self.SINK, max(-.02, c * .35))
            x0, y0 = x, y; g = lambda x, y: tall(f, x, y, "R") - tall(f, x, y, "L")
            for _ in range(8):          # both legs carry him: slide the hips along until they are about equally long, but no further than it pays (KEEP)
                v = g(x, y); e = .01; gx, gy = (g(x + e, y) - v) / e, (g(x, y + e) - v) / e; K = self.KEEP; a, b2, d = gx * gx + K, gx * gy, gy * gy + K; r, q = -(v * gx + K * (x - x0)), -(v * gy + K * (y - y0)); det = a * d - b2 * b2
                x += max(-.15, min(.15, (r * d - b2 * q) / det)); y += max(-.15, min(.15, (a * q - b2 * r) / det))
            z = min(tall(f, x, y, S) + foot[S][f][2] for S in on) - c; out.append(Vector((x, y, z)))
        W = [math.exp(-(i / 1.6) ** 2 / 2) for i in range(-5, 6)]; sm2 = []
        for f in range(N + 1):
            if fly[f]: sm2.append(out[f]); continue
            a = Vector((0, 0, 0)); w = 0
            for i, q in zip(range(-5, 6), W):
                j = min(N, max(0, f + i))
                if not any(fly[min(f, j):max(f, j) + 1]): a += out[j] * q; w += q
            v = a / w; u = min(sm(f / ends[0]) if ends[0] else 1, sm((N - f) / ends[1]) if ends[1] else 1); sm2.append(P[f].lerp(v, u))
        own = {k[0] for k in keys}; F = sorted({f for f in range(N + 1) if f in (0, N) or f % 3 == 0 or fly[f] and f % 2 == 0 or f in own}); F = [f for i, f in enumerate(F) if f in own or f in (0, N) or not (F[i-1] == f - 1 and F[i-1] in own or i + 1 < len(F) and F[i+1] == f + 1 and F[i+1] in own)]
        for i in range(3): self.put("hips", "location", i, [(f, sm2[f][i], "auto") for f in F])
        if self.TURN is not None:          # the legs turn with the chest: a leg standing crosswise under it sticks out at the corners
            for S in "RL":
                c = self.fc("foot" + S, "rotation_euler", 2); y = [c.evaluate(f) for f in range(N + 1)]; t = rad(self.TURN); K = []
                for f in range(N + 1):
                    cy = self.eul_at(f)[2]; d = (y[f] - cy + math.pi) % (2 * math.pi) - math.pi; w = min(sm(f / ends[0]) if ends[0] else 1, sm((N - f) / ends[1]) if ends[1] else 1); K.append(y[f] + (max(-t, min(t, d)) - d) * w)
                self.put("foot" + S, "rotation_euler", 2, [(f, K[f], "auto") for f in F])
    def eul_at(self, f): return self.ev("hips", "rotation_euler", f)
    def feet(self, S, ground, air=(), step=2, ease=4):
        """ground = [(frame, (right, forward, lift, yaw)[, how])], air = [(f0, f1, [(frame, (forward, right, up, length)[, ])...])] seen from the body.
           f0 / f1 must be ground keys. Rotation: on the floor only yaw, in the air the body's own turn."""
        g = {k[0]: k for k in ground}; keys = [k for k in ground if not any(a < k[0] < b for a, b, _ in air)]; s = .5 if S == "R" else -.5; rot = {k[0]: None for k in keys}
        hip = lambda f: self.Pos(f) + self.Rot(f) @ Vector((s, 0, -1))
        for a, b, body in air:
            def loc(f, k):          # floor spot -> seen from the body
                v = self.Rot(f).transposed() @ (Vector(k[1][:3]) - hip(f)); n = v.length; return (v.y / n, v.x / n, v.z / n, n)
            fn = curve([(a, loc(a, g[a]))] + [(f, v) for f, v in body] + [(b, loc(b, g[b]))]); ya, yb = g[a][1][3], g[b][1][3]
            for f in list(range(a + step, b, step)):
                v = fn(f); d = self.Rot(f) @ Vector((v[1], v[0], v[2])).normalized(); p = hip(f) + d * v[3]; p.z = max(p.z, 0); keys.append((f, (p.x, p.y, p.z, 0), "auto"))
                e = self.eul_at(f); u, w = sm((f - a) / ease), sm((b - f) / ease); t0, t1 = round(e[0] / (2 * math.pi)) * 2 * math.pi, 0
                q = [t0 + (e[0] - t0) * min(u, w), e[1] * min(u, w), e[2]]          # near the floor only the yaw counts
                q[2] = rad(ya) * (1 - u) + q[2] * u if f - a < ease else (rad(yb) * (1 - w) + q[2] * w if b - f < ease else q[2]); rot[f] = q
        keys.sort(key=lambda k: k[0]); self.track("foot" + S, "location", [(k[0], k[1][:3], *k[2:]) for k in keys]); X, Y, Z = [], [], []; turns = 0
        for k in keys:
            f = k[0]; how = k[2] if len(k) > 2 else "auto"
            if rot[f] is None: base = round(self.eul_at(f)[0] / (2 * math.pi)) * 2 * math.pi; X.append((f, base, how)); Y.append((f, 0, how)); Z.append((f, rad(k[1][3]), how))
            else: X.append((f, rot[f][0], "auto")); Y.append((f, rot[f][1], "auto")); Z.append((f, rot[f][2], "auto"))
        for i, L in enumerate((X, Y, Z)): self.put("foot" + S, "rotation_euler", i, L)
        self.air[S] = {f for a, b, _ in air for f in range(a + 1, b)}
    def carried(self, S, f0, f1, keys, step=2):
        """arm keys seen from the body: [(frame, (forward, right, up, slide)[, "room"])] -> "at" keys for hand(), one every `step` frames from f0 to f1.
           "room" = that key is given in the room (a cut has to point at the enemy whatever way up he is)"""
        K = []
        for k in keys:
            v = k[1]
            if len(k) > 2: d = self.Rot(k[0]).transposed() @ Vector((v[1], v[0], v[2])).normalized(); v = (d.y, d.x, d.z, v[3])
            else: n = Vector(v[:3]).length; v = (v[0] / n, v[1] / n, v[2] / n, v[3])
            K.append((k[0], v))
        fn = curve(K); out = []
        for f in list(range(f0, f1, step)) + [f1]:
            v = fn(f); d = self.Rot(f) @ Vector((v[1], v[0], v[2])).normalized(); p = self.shoulder(S, f) + d * (A.FIST + v[3]); out.append((f, ("at", p.x, p.y, p.z), "auto"))
        return out
    def calm(self, S, spans, step=2, short=False):
        """spans = [(f0, f1, back)]: an arm that passes straight over the head would spin round its own length: cancel that, let it out slowly until `back`.
           short = let it out the shortest way round (to the nearest full turn), so the arm does not spin back while he holds still"""
        K = []
        for f0, f1, back in spans:
            acc = 0; K.append((f0, 0)); r = self.rolls(S, f0, f1)
            for i, x in enumerate(r):
                acc -= x
                if (i + 1) % step == 0 or i == len(r) - 1: K.append((f0 + i + 1, acc))
            K.append((back, 360 * round(acc / 360) if short else 0))
        self.twist(S, sorted(K)); return K
    def head(self, keys, air=(), step=3):
        """keys = (frame, (lean, turn left, tilt right)[, how]) in the room, counted on like the chest. air = [(f0, f1, [(frame, (lean, turn, tilt))])]:
           there the head goes round with the body plus these small offsets"""
        L = [k for k in keys if not any(a < k[0] < b for a, b, _ in air)]
        for a, b, off in air:
            fn = curve(off)
            for f in range(a + step, b - 1, step):
                e, o = self.eul_at(f), fn(f); L.append((f, (-deg(e[0]) + o[0], deg(e[2]) + o[1], deg(e[1]) + o[2])))
        L.sort(key=lambda k: k[0]); self.track("head", "rotation_euler", L, conv=lambda v: (rad(-v[0]), rad(v[2]), rad(v[1])))
