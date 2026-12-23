# python look7.py sukuna7 [out.jpg]   -> builds the clip in Blender, reads the rig back, prints the checks, draws the contact sheet
import sys, importlib, r6lib as A, inspect7 as I
def look(mod, out, **kw):
    m = importlib.import_module(mod); t = m.make(); r = A.rows(t.end); st = A.stats(t.act)
    I.show(t.name, I.check(t.name, r, m.CUTS, m.HITS, m.LIMBS, spin=getattr(m, "SPIN", ()), keys=st, exits=m.EXITS, punch=getattr(m, "PUNCH", ())))
    lim = lambda f: next((l for h, l in zip(m.HITS, m.LIMBS) if h - 8 <= f <= h + 8), None)
    if out: I.sheet(r, m.POSES, out, limb=lim, cuts=m.CUTS, hits=m.HITS, limbs=m.LIMBS, foe=True, **kw)
    return t, r
if __name__ == "__main__": look(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
