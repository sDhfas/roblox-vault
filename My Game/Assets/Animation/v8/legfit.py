# legfit.py -- "the legs are clipping within the body" (user, 2026-12-22, Bug 88), for the clips that were made before the Flame Arrow fix.
# R6 has no knees: when the body sits lower than a leg is long, the leg gets pushed up into the torso. Every frame has a push = 2 - (hip to sole).
# This moves the hips by a SMOOTH little offset (3 numbers per frame, solved together over the whole clip) so that both legs keep their length,
# as close to the approved motion as possible. In the air the offset just runs on, so a flip keeps its throw curve. Feet that stand turn with the chest.
import math, numpy as np, r6lib as A, air8 as B
from mathutils import Vector
LAND, JUMP = (.28, 18), (.22, 12)          # extra push-in allowed after a landing / before a jump: (studs, frames until it is gone)
SINK, FLOAT = .10, .03            # how far a leg may be pushed in / how far a hip may lift off a standing leg
W = dict(push=1.0, float=3.0, keep=(.30, .30, .08), air=3.0, vel=.4, acc=4.0)
TURN = 26
OPT = {}                          # clip name -> ends (frames at the start / end that stay with the approved pose, 0 = free), first (offset the clip has to start with), fly (foot -> frames in the air)
OLD = A.Take.hips
def fit(t, keys, lead=(0, 0, 0), ends=(8, 10)):
    o = OPT.get(t.name, {}); ends = o.get("ends", ends); first = np.array(o.get("first", (0, 0, 0)), float); fly = o.get("fly", {})
    OLD(t, keys, lead); N = t.end
    P = np.array([t.Pos(f) for f in range(N + 1)]); Q = [t.Rot(f) for f in range(N + 1)]
    foot = {S: np.array([t.ev("foot" + S, "location", f) for f in range(N + 1)]) for S in "RL"}; yaw = {S: [t.fc("foot" + S, "rotation_euler", 2).evaluate(f) for f in range(N + 1)] for S in "RL"}
    hip = {S: np.array([Q[f] @ Vector((.5 if S == "R" else -.5, 0, -1)) for f in range(N + 1)]) for S in "RL"}
    inair = lambda S, f: f in t.air.get(S, ()) or f in fly.get(S, ()); air = np.array([inair("R", f) and inair("L", f) for f in range(N + 1)])          # both feet off the floor
    def push(S, D):            # 2 - length of the leg, the way the rig builds it (a tilted leg stands on the edge of its sole)
        h = P + D + hip[S]; p = foot[S]; dx, dy, dz = h[:, 0] - p[:, 0], h[:, 1] - p[:, 1], h[:, 2] - p[:, 2]; w = np.array(yaw[S])
        e = np.maximum(0, 1 - p[:, 2] * 1.6) * .5 * (abs(dx * np.cos(w) + dy * np.sin(w)) + abs(dy * np.cos(w) - dx * np.sin(w))) / np.maximum(1, np.sqrt(dx * dx + dy * dy + (dz - .2) ** 2))
        return 2 - np.sqrt(dx * dx + dy * dy + (dz - e) ** 2)
    own = {S: np.array([f not in fly.get(S, ()) and (f not in t.air.get(S, ()) or foot[S][f][2] < .03) for f in range(N + 1)]) for S in "RL"}          # legs whose foot has its own place in the room
    ramp = np.array([min(1, f / ends[0] if ends[0] else 1, (N - f) / ends[1] if ends[1] else 1) for f in range(N + 1)])          # the first and last pose belong to the stance
    soft = np.zeros(N + 1); kink = np.ones(N + 1)          # a landing may still give (and the crouch before a jump may load) for a moment: that is where the weight is
    for f in range(1, N + 1):
        if air[f - 1] and not air[f]:
            for k in range(0, LAND[1] + 1):
                if f + k <= N: soft[f + k] = max(soft[f + k], LAND[0] * B.sm(1 - k / LAND[1]) if k > 4 else LAND[0]); kink[min(N, max(0, f - 1 + min(k, 2)))] = .3
        if air[f] and not air[f - 1]:
            for k in range(0, JUMP[1] + 1):
                if f - 1 - k >= 0: soft[f - 1 - k] = max(soft[f - 1 - k], JUMP[0] * B.sm(1 - k / JUMP[1]))
            kink[max(0, f - 2):f + 1] = .3
    sink = {S: SINK + soft + .9 * np.maximum(0, foot[S][:, 2]) + (1 - ramp) * .35 for S in "RL"}
    n = 3 * (N + 1); D = np.zeros((N + 1, 3)); idx = lambda f, i: 3 * f + i
    rowsS, rhs = [], []; M = []
    for f in range(1, N):
        for i in range(3): r = np.zeros(n); r[idx(f-1, i)] = 1; r[idx(f, i)] = -2; r[idx(f+1, i)] = 1; M.append(r * W["acc"] * kink[f])
    for f in range(N):
        for i in range(3): r = np.zeros(n); r[idx(f, i)] = -1; r[idx(f+1, i)] = 1; M.append(r * W["vel"])
    for f in range(N + 1):
        for i in range(3): r = np.zeros(n); r[idx(f, i)] = 1; M.append(r * (W["air"] if air[f] else W["keep"][i]))
    fix = {0: first, 1: first} if ends[0] or "first" in o else {}
    if ends[1]: fix[N - 1] = fix[N] = np.zeros(3)
    M = np.array(M); H0 = M.T @ M; c0 = np.zeros(n)
    for f, v in fix.items():
        for i in range(3): H0[idx(f, i), idx(f, i)] += 900; c0[idx(f, i)] -= 900 * v[i]
    for it in range(40):
        J, R = [], []; e = 1e-4
        for S in "RL":
            p = push(S, D); g = np.stack([(push(S, D + np.eye(3)[i] * e) - p) / e for i in range(3)], 1)
            for f in range(N + 1):
                if air[f] or not own[S][f]: continue
                a, b = p[f] - sink[S][f], -FLOAT - p[f]
                if a > 0: r = np.zeros(n); r[3*f:3*f+3] = g[f] * W["push"]; J.append(r); R.append(a * W["push"])
                elif b > 0: r = np.zeros(n); r[3*f:3*f+3] = -g[f] * W["float"]; J.append(r); R.append(b * W["float"])
        J = np.array(J) if J else np.zeros((1, n)); R = np.array(R) if R else np.zeros(1)
        d = np.linalg.solve(H0 + J.T @ J + 1e-6 * np.eye(n), -(J.T @ R + H0 @ D.reshape(-1) + c0)).reshape(-1, 3); s = min(1, .15 / max(1e-9, abs(d).max())); D = D + d * s
        if abs(d).max() < 1e-4: break
    t.D = D; new = P + D; ks = {k[0] for k in keys}
    F = sorted({f for f in range(N + 1) if f in (0, N) or f % 3 == 0 or air[f] and f % 2 == 0 or f in ks}); F = [f for i, f in enumerate(F) if f in ks or f in (0, N) or not (F[i-1] == f - 1 and F[i-1] in ks or i + 1 < len(F) and F[i+1] == f + 1 and F[i+1] in ks)]
    for i in range(3): t.put("hips", "location", i, [(f, float(new[f][i]), "auto") for f in F])
def feet_turn(t, lim=TURN, ends=(8, 10)):
    o = OPT.get(t.name, {}); ends = o.get("ends", ends); fly = o.get("fly", {}); eul = lambda f: t.ev("hips", "rotation_euler", f)[2]
    """a standing foot turns on the spot with the chest: never more than `lim` degrees away from it"""
    N = t.end; sm = B.sm
    for S in "RL":
        c = t.fc("foot" + S, "rotation_euler", 2); y = np.array([c.evaluate(f) for f in range(N + 1)]); z = [t.ev("foot" + S, "location", f)[2] for f in range(N + 1)]; add = np.zeros(N + 1); L = math.radians(lim)
        for f in range(N + 1):
            if (f in t.air.get(S, ()) or f in fly.get(S, ())) and z[f] > .03: add[f] = np.nan; continue
            d = (y[f] - eul(f) + math.pi) % (2 * math.pi) - math.pi; add[f] = (max(-L, min(L, d)) - d) * min(sm(f / ends[0]) if ends[0] else 1, sm((N - f) / ends[1]) if ends[1] else 1)
        ok = np.flatnonzero(~np.isnan(add)); add = np.interp(np.arange(N + 1), ok, add[ok]); g = np.exp(-(np.arange(-6, 7) / 2.2) ** 2 / 2); g /= g.sum(); add = np.convolve(np.pad(add, 6, mode="edge"), g, "valid")
        t.put("foot" + S, "rotation_euler", 2, [(f, float(y[f] + add[f]), "auto") for f in range(0, N + 1) if f % 2 == 0 or f == N])
HAND, CARRIED = A.Take.hand, B.Take.carried
def hand(t, S, keys):
    """a fist that was put on a point in the room goes along with the body (the arms look the same as before), unless that point is the floor"""
    out = []
    for k in keys:
        v = k[1]
        if v[0] == "at" and len(v) == 4 and v[3] > .7: d = t.D[k[0]]; v = ("at", v[1] + d[0], v[2] + d[1], v[3] + d[2])
        out.append((k[0], tuple(v[:4]) if v[0] == "at" else v, *k[2:]))
    HAND(t, S, out)
class on:            # with legfit.on(): module.make()
    def __enter__(self): self.old = B.Take.hips; B.Take.hips = A.Take.hips = fit; A.Take.hand = hand; B.Take.carried = lambda t, *a, **k: [(q[0], (*q[1], "own"), *q[2:]) for q in CARRIED(t, *a, **k)]
    def __exit__(self, *a): B.Take.hips, A.Take.hips, A.Take.hand, B.Take.carried = self.old, OLD, HAND, CARRIED
