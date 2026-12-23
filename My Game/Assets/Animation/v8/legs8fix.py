# python3 legs8fix.py : builds the six clips that were made before the Flame Arrow leg fix once more with legfit.py (Bug 88).
#   reads   clips/*.blend  (the approved ones, what the game has now)         writes  legs fixed/clips/*.blend + before / after numbers + legs fixed/rows.pkl
# The body, head and arms turn exactly as before, the hits stay on their frames. Only the height of the hips and the feet's direction change.
import os, sys, types, pickle, numpy as np, warnings, r6lib as A, air8 as B, legfit as L, sukuna8, dismantle8, cleave8 as C8, getup8, legs8, dance8; warnings.filterwarnings("ignore")
OUT = "legs fixed"; yuki7 = types.ModuleType("yuki7")          # her kicking leg gets tucked a little less (1.70 long instead of 1.45: that much of it was inside her)
exec(compile(open("yuki7.py").read().replace('"dir", .10, .16, -1, 1.45, -156', '"dir", .10, .16, -1, 1.70, -156'), "yuki7.py", "exec"), yuki7.__dict__)
B.Take.HIPS = False; L.OPT.update(Lunge=dict(ends=(8, 0)), GetUp=dict(ends=(0, 10)), YukiM1=dict(fly={"R": set(range(77, 126))}))
CLIPS = [("SukunaM1", sukuna8.make, sukuna8.CUTS, sukuna8.HITS, sukuna8.EXITS, sukuna8.LIMBS), ("Dismantle", dismantle8.make, dismantle8.CUTS, dismantle8.HITS, dismantle8.EXITS, dismantle8.LIMBS),
         ("Lunge", C8.lunge, [0, 25], [9], [25], ("rarm",)), ("Cleave", C8.make, C8.CUTS, [7] + C8.CUT + [C8.TOSS], C8.EXITS, ("rarm",) * 10),
         ("GetUp", getup8.make, getup8.CUTS, getup8.HITS, getup8.EXITS, getup8.LIMBS), ("YukiM1", yuki7.make, yuki7.CUTS, yuki7.HITS, yuki7.EXITS, yuki7.LIMBS)]
def numbers(rows):
    t = legs8.table(rows); i, o = t[:, [0, 2]].max(1), t[:, [1, 3]].max(1); T, _ = dance8.look(rows); P = np.array([r[3:6] for r in rows]); j = np.linalg.norm(np.diff(P, 2, axis=0), axis=1)
    return "leg in the body %.2f @%d, corner out %.2f, frames over .25: %3d | bobs %d | sharpest move of the body %.2f" % (i.max(), i.argmax(), o.max(), int((i > .25).sum()), len(dance8.turns(T["bob"], dance8.LIMIT["bob"])), j.max())
if __name__ == "__main__":
    R = {}; os.makedirs(OUT + "/clips", exist_ok=True)
    for n, fn, cuts, hits, exits, limbs in CLIPS:
        old = A.load("clips/%s.blend" % n)[1]
        with L.on(): t = fn()
        L.feet_turn(t); new = A.rows(t.end); A.save(OUT + "/clips/%s.blend" % n, t, cuts, hits, exits, limbs); R[n] = (old, new)
        if n == "Lunge": L.OPT["Cleave"] = dict(ends=(0, 10), first=t.D[-1])          # Cleave starts where the lunge ends
        print("%-10s before" % n, numbers(old)); print("%-10s after " % "", numbers(new), "| hips at most %.2f higher" % t.D[:, 2].max(), flush=True)
    pickle.dump(R, open(OUT + "/rows.pkl", "wb"))
