# chain9.py -- does each hit start in the pose the one before has when the next click comes? Angle / distance per part, and how fast the body itself moves
import math, numpy as np, r6lib as A, inspect7 as I
CHAINS = {"Ryu": (("RyuM1", 28), ("RyuM2", 28), ("RyuM3", 30), ("RyuHeadbutt", 0)), "Kashimo": (("KashimoM1", 27), ("KashimoM2", 26), ("KashimoM3", 29), ("KashimoKick", 0)), "Choso": (("ChosoM1", 27), ("ChosoM2", 27), ("ChosoM3", 29), ("ChosoM4", 0)), "Mecha": (("MechaM1", 29), ("MechaM2", 29), ("MechaM3", 32), ("MechaM4", 0))}
for who, c in CHAINS.items():
    R = {n: A.load("clips/%s.blend" % n)[1] for n, _ in c}
    for (a, f), (b, _) in zip(c, c[1:]):
        P, Q = I.parts(R[a][f]), I.parts(R[b][0]); out = []
        for k in ("torso", "head", "rarm", "larm", "rleg", "lleg"):
            M, o = P[k][:2]; N, q = Q[k][:2]; T = M.transposed() @ N; out.append("%s %.0f/%.2f" % (k, math.degrees(math.acos(max(-1, min(1, (T[0][0] + T[1][1] + T[2][2] - 1) / 2)))), (o - q).length))
        print("%s@%d -> %s: %s" % (a, f, b, " ".join(out)))
    for n in R: p = np.array([r[3:6] for r in R[n]]); d = np.linalg.norm(np.diff(p, axis=0), axis=1); j = np.linalg.norm(np.diff(p, 2, axis=0), axis=1); print("   %-12s fastest %.2f @%d, sharpest %.2f @%d" % (n, d.max(), d.argmax() + 1, j.max(), j.argmax() + 1))
