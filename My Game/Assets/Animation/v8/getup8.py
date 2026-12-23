# GET UP (2026-12-22): pushes himself off the floor, one knee, stands, shakes it off. The game blends from however the body happens to lie into frame 0.
import air8 as B, r6lib as A
END = 44; CUTS = [0, END]; HITS = [14]; LIMBS = ("rarm",); EXITS = (END,)
def make():
    A.build("GetUp"); t = B.Take("GetUp", END)
    t.chest([(0, (66, 10, 6), "hold"), (8, (58, 6, 5)), (18, (34, -14, -4)), (28, (8, -10, -3)), (36, (-3, 2, 1)), (END, (0, 0, 0))])
    gR = [(0, (.62, -1.55, 0, -18), "hold"), (9, (.62, -1.55, 0, -18), "load"), (16, (.60, -.70, .22, -14)), (22, (.56, -.42, 0, -14), "hold"), (33, (.56, -.42, 0, -14), "load"), (38, (.52, -.16, .10, -4)), (43, (.50, 0, 0, 0), "hold"), (END, (.50, 0, 0, 0))]
    gL = [(0, (-.60, -1.25, 0, 12), "hold"), (2, (-.60, -1.25, 0, 12), "load"), (9, (-.56, .10, .26, 8)), (14, (-.56, .62, 0, 8), "hold"), (26, (-.56, .62, 0, 8), "load"), (32, (-.52, .20, .12, 2)), (37, (-.50, 0, 0, 0), "hold"), (END, (-.50, 0, 0, 0))]
    t.feet("R", gR); t.feet("L", gL)
    H = [(0, (.05, .25, ("abs", 1.72)), "hold"), (8, (.0, .20, ("abs", 1.95))), (18, (-.04, .06, .34)), (28, (.02, .06, .10)), (36, (.0, .02, .03)), (END, (0, 0, .02))]
    t.hips(H); t.feet("L", gL); t.feet("R", gR)
    t.hand("R", [(0, ("at", 1.10, 1.70, .52), "hold"), (10, ("at", 1.08, 1.62, .50), "hold"), (17, (.62, .22, -.74, .02)), (26, (.30, .26, -.92, .0)), (35, (-.06, .16, -.98, 0)), (END, (0, .09, -1, 0))])
    t.hand("L", [(0, ("at", -1.02, 1.86, .52), "hold"), (13, ("at", -1.0, 1.60, .56), "hold"), (20, (.74, -.10, -.66, -.10)), (28, (.40, -.20, -.89, 0)), (37, (-.04, -.14, -.99, 0)), (END, (0, -.09, -1, 0))])
    t.head([(0, (44, 4, 8)), (10, (30, 2, 4)), (18, (14, -14, -8)), (24, (10, 10, 7)), (30, (0, -4, -3)), (END, (0, 0, 0))])
    t.mark(knee=14); return t
POSES = [("a", f) for f in (0, 5, 10, 15, 20, 26, 32, 38, 44)]
if __name__ == "__main__":
    import export_clips as X, re
    from types import SimpleNamespace as NS
    t = make(); rows = A.rows(t.end); A.save("clips/GetUp.blend", t, CUTS, HITS, EXITS, LIMBS); k = X.reduce(rows, [], 1.6, .03, 6)
    out = "\n".join("\t{%d,%s}," % (f, ",".join(X.num(v, 2 if (3 <= i < 6 or i >= 21) else 0) for i, v in enumerate(rows[f]))) for f in k); open("getup_rows.txt", "w").write(out); print(len(k), "keys", len(out)); print(out)
