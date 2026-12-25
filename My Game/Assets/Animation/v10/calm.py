# calm.py -- takes the last jerks out of a baked clip (rows of r6lib): arms never spin round their own length, everything is a little softened
import math, numpy as np
from mathutils import Matrix, Vector, Quaternion
from fight_core import R, eul
LIMB = {"rarm": (9, 21, 1, (.5, -.5, 0), (1, .5, 0)), "larm": (12, 24, -1, (-.5, -.5, 0), (-1, .5, 0)), "rleg": (15, 27, 1, (-.5, -1, 0), (1, -1, 0)), "lleg": (18, 30, -1, (.5, -1, 0), (-1, -1, 0))}
def split(rows):
    """rows -> world: orientation (quaternion) and middle of every part"""
    out = {k: [] for k in ("root", "head", *LIMB)}
    for r in rows:
        Rr = R(*r[0:3]); P = Vector(r[3:6]); out["root"].append((Rr.to_quaternion(), P)); out["head"].append(((Rr @ R(*r[6:9])).to_quaternion(), None))
        for k, (e, p, s, c, j) in LIMB.items():
            M = R(*r[e:e+3]); M = M if k.endswith("leg") else Rr @ M; o = P + Rr @ (Vector(j) + Vector(r[p:p+3])); out[k].append((M.to_quaternion(), o + M @ Vector(c)))
    return out
def join(w):
    rows = []
    for f in range(len(w["root"])):
        q, P = w["root"][f]; Rr = q.to_matrix(); RT = Rr.transposed(); row = [*eul(Rr), *P, *eul(RT @ w["head"][f][0].to_matrix())]; ps = []
        for k in ("rarm", "larm", "rleg", "lleg"):
            e, p, s, c, j = LIMB[k]; q, m = w[k][f]; M = q.to_matrix(); row += eul(M if k.endswith("leg") else RT @ M); ps += list(RT @ (m - M @ Vector(c) - P) - Vector(j))
        rows.append(row + ps)
    return rows
DOWN = Vector((0, -1, 0))
def unroll(w, k, a, b, back):
    """arm k: before frame a and after frame b it only swings, it does not turn round itself; between b and back it finds its own turn again"""
    L = w[k]; n = len(L); Q = [q.copy() for q, _ in L]; ax = [q @ DOWN for q in Q]; new = list(Q)
    for f in range(a - 1, -1, -1): new[f] = ax[f + 1].rotation_difference(ax[f]) @ new[f + 1]
    for f in range(b + 1, n): new[f] = ax[f - 1].rotation_difference(ax[f]) @ new[f - 1]
    if back is None: w[k] = [(q, m) for q, (_, m) in zip(new[:b + 1] + Q[b + 1:], L)]; return w          # (what comes after b is somebody else's: swing)
    phi = {}
    for f in range(b, n):          # how far it is turned from where it should be
        d = Q[f] @ new[f].inverted(); v, g = d.to_axis_angle(); g = (g + math.pi) % (2 * math.pi) - math.pi; phi[f] = g if v.dot(ax[f]) > 0 else -g
    last = phi[n - 1]
    for f in range(b, n): u = min(1, max(0, (f - b) / (back - b))); u = u * u * (3 - 2 * u); new[f] = Quaternion(ax[f], last * u) @ new[f]
    w[k] = [(q, m) for q, (_, m) in zip(new, L)]; return w
def soften(w, s=2.5, stand={}):
    """a small blur over time; the first and the last frame stay, and so does everything while it stands on the floor ({part: ((from, to), ...)}): a foot that lands may stop at once, it may not slide"""
    n = len(w["root"]); r = int(3 * s); G = [math.exp(-(i / s) ** 2 / 2) for i in range(-r, r + 1)]
    for k, L in w.items():
        out = []; edge = [0, n - 1] + [e for a, b in stand.get(k, ()) for e in (a, b)]
        for f in range(n):
            t = min(1, min(abs(f - e) for e in edge) / r); acc = Vector((0, 0, 0)); q0 = L[f][0]; qa = np.zeros(4); W = 0
            if any(a <= f <= b for a, b in stand.get(k, ())): t = 0 if k.endswith("leg") else t
            for i, g in zip(range(-r, r + 1), G):
                g = g if i == 0 else g * t; j = min(n - 1, max(0, f + i)); q, m = L[j]; q = q if q.dot(q0) >= 0 else -q; qa += np.array(q[:]) * g; W += g
                if m is not None: acc += m * g
            q = Quaternion(qa / np.linalg.norm(qa)); out.append((q, acc / W if L[f][1] is not None else None))
        w[k] = out
    return w
def swing(w, k, f0, out, f1=(246, 322), freq=5.6, damp=.42, pull=1.0):
    """from f0 on nobody moves this arm: it hangs in its shoulder, is dragged along by the body and swings out; between f1[0] and f1[1] it finds the pose he stands in. out = (sideways, ahead) where it hangs"""
    e, p, s, c, j = LIMB[k]; L = w[k]; n = len(L); C, J = Vector(c), Vector(j); S = [P + q @ J for q, P in w["root"]]; pivot = lambda f: L[f][1] - L[f][0] @ C
    d = (L[f0][0] @ DOWN).normalized(); v = ((L[f0][0] @ DOWN) - (L[f0 - 3][0] @ DOWN)) * 20; off = pivot(f0) - S[f0]; Q = L[f0][0].copy(); new = list(L[:f0 + 1]); U = Vector((out[0], -1, out[1])).normalized(); last = d.copy()
    voff = ((pivot(f0) - S[f0]) - (pivot(f0 - 3) - S[f0 - 3])) * 20
    for f in range(f0 + 1, n):
        g = lambda i: S[min(n - 1, max(0, i))]; a = (g(f + 3) - g(f) * 2 + g(f - 3)) * 400          # (studs/s^2)
        u = (U * 35 - a * pull).normalized()
        for _ in range(4):
            h = 1 / 240; acc = (u - d * d.dot(u)) * freq * freq - v * 2 * damp * freq; v += acc * h; d += v * h; d.normalize(); v -= d * v.dot(d)
            ao = -off * 140 - voff * 22; voff += ao * h; off += voff * h          # (what the hand on the floor pulled the arm out of its shoulder goes back in)
        Q = last.rotation_difference(d) @ Q; last = d.copy(); q = Q.copy(); m = S[f] + off + q @ C
        x = min(1, max(0, (f - f1[0]) / (f1[1] - f1[0]))); x = x * x * (3 - 2 * x); qa, ma = L[f]; qa = qa if qa.dot(q) >= 0 else -qa; q = q.slerp(qa, x); m = (S[f] + off).lerp(ma - qa @ C, x) + q @ C; new.append((q, m))
    w[k] = new; return w
