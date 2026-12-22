# tune7.py -- smooths the way into a hit: moves ONLY the in-between key of the striking arm until its speed climbs steadily to the contact.
# It never touches the poses (load, contact). Prints the new key, it is then written into the key list by hand.
import sys, importlib, random, math, r6lib as A, inspect7 as I, numpy as np
from mathutils import Vector
def run(mod):
    m = importlib.import_module(mod); rec = {}; H = A.Take.hand
    def hand(self, S, keys): rec[S] = list(keys); H(self, S, keys)
    A.Take.hand = hand; t = m.make(); A.Take.hand = H; random.seed(3)
    for h, limb in zip(m.HITS, m.LIMBS):
        if "arm" not in limb: continue
        S = limb[0].upper(); K = rec[S]; i = next(j for j, k in enumerate(K) if k[0] == h); f0 = K[i-2][0]; b0 = K[i-1]
        def cost(b):
            K[i-1] = b; H(t, S, K); r = A.rows(h + 1, f0 - 1); V, T = I.measure(r); v = V[limb][1:h - f0 + 3]; tip = np.linalg.norm(np.diff(T[limb], axis=0), axis=1)[:h - f0 + 1]
            up = sum(max(0, a - c) ** 2 for a, c in zip(v[:-2], v[1:-1])); us = sum(max(0, a - c) ** 2 for a, c in zip(tip, tip[1:])) * 900
            o = Vector(b0[1][:3]).normalized(); off = math.degrees(o.angle(Vector(b[1][:3]).normalized())); lim = 26 if h in KEEP else 45      # (a hook stays a hook)
            return 30 * max(0, off - lim) ** 2 + up + us + 8 * max(0, max(v) - 45) ** 2 + 4000 * sum(max(0, I.inside_body(x) - .1) for x in r), [round(float(x)) for x in v], [round(float(x), 2) for x in tip]
        best = (cost(b0), b0); first = best[0]
        for q in (0, 1):
            c = cost((b0[0] + q, *b0[1:])); best = min(best, (c, (b0[0] + q, *b0[1:])), key=lambda z: z[0][0])
        for n in range(230):
            q = .30 * (1 - n / 260); v = best[1][1]; d = Vector(v[:3]).normalized() + Vector(random.gauss(0, q) for _ in range(3)); d.normalize(); s = min(.3, max(-.1, v[3] + random.gauss(0, q * .3)))
            b = (best[1][0] if random.random() < .7 else b0[0] + random.choice((0, 1)), (round(d[0], 2), round(d[1], 2), round(d[2], 2), round(s, 2)), *b0[2:]); c = cost(b)
            if c[0] < best[0][0]: best = (c, b)
        K[i-1] = best[1]; H(t, S, K); print("hit at %d %s: %s -> %s\n   cost %.0f -> %.0f\n   turn per frame %s\n               -> %s\n   studs per frame %s\n               -> %s" % (h, limb, b0, best[1], first[0], best[0][0], first[1], best[0][1], first[2], best[0][2]))
KEEP = {int(x) for x in sys.argv[2].split(",")} if len(sys.argv) > 2 else set()
run(sys.argv[1])
