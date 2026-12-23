# dance8.py -- "I don't like when they look like they are doing a weird little leprechaun dance" (user, 2026-12-22, Rule 21). Counts what makes a body
# look like it is dancing: how often it turns round in height (bobbing), tilt (rocking), sideways (swaying), lean, how often the head nods, how often
# the hands swap over / under each other, how many steps. A move that only does its job turns round once or twice; a dance keeps doing it.
import numpy as np, math, r6lib as A, inspect7 as I
def turns(v, h):
    """how often a curve turns round, swings smaller than h do not count -> list of (frame, value) at the turning points"""
    out = []; lo = hi = (0, v[0]); d = 0
    for f, x in enumerate(v):
        if x > hi[1]: hi = (f, x)
        if x < lo[1]: lo = (f, x)
        if d >= 0 and hi[1] - x > h:
            if d: out.append(hi)
            d = -1; lo = (f, x)
        elif d <= 0 and x - lo[1] > h:
            if d: out.append(lo)
            d = 1; hi = (f, x)
        elif d == 0 and hi[1] - lo[1] > h: d = 1 if hi[0] > lo[0] else -1
    return out
def look(rows):
    P = [I.parts(r) for r in rows]; T = {}
    q = lambda M, v: M @ A.Vector(v)
    T["bob"] = [p["torso"][1].y for p in P]; T["sway"] = [p["torso"][1].x for p in P]
    T["rock"] = [math.degrees(math.asin(max(-1, min(1, q(p["torso"][0], (1, 0, 0)).y)))) for p in P]          # his shoulders tipping left / right
    T["lean"] = [math.degrees(math.asin(max(-1, min(1, q(p["torso"][0], (0, 0, -1)).y)))) for p in P]
    T["nod"] = [math.degrees(math.asin(max(-1, min(1, q(p["head"][0], (0, 0, -1)).y)))) for p in P]
    R = [I.tip(r, "rarm") for r in rows]; L = [I.tip(r, "larm") for r in rows]; T["swap"] = [max(-.5, min(.5, a.y - b.y)) for a, b in zip(R, L)]
    S = {k: [I.sole(k, *p[k][:2])[1] + 3 for p in P] for k in ("rleg", "lleg")}
    return T, S
LIMIT = dict(bob=.05, sway=.08, rock=3, lean=6, nod=6, swap=.8)
def report(n, rows, upto=None):
    T, S = look(rows[:upto]); s = len(rows[:upto]) / 60; out = {k: turns(T[k], h) for k, h in LIMIT.items()}
    st = {}
    for k, v in S.items():
        up = [f for f, x in enumerate(v) if x > .05]; st[k] = sum(1 for i, f in enumerate(up) if not i or f - up[i-1] > 2)
    tot = sum(len(v) for k, v in out.items()) + sum(st.values())
    print("%-10s %.1f s | " % (n, s) + "  ".join("%s %d%s" % (k, len(v), "(" + ",".join(str(f) for f, _ in v) + ")" if v else "") for k, v in out.items()) + "  steps %d+%d | %.1f a second" % (st["rleg"], st["lleg"], tot / s)); return out
if __name__ == "__main__":
    import glob
    for p in sorted(glob.glob("clips/[A-Z]*.blend")): n, rows, _ = A.load(p); report(n, rows)
