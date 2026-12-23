# build8.py -- makes the .blend files of Sukuna's clips from the key lists. From then on the .blend is the original: open it, move the controls, run export8.py.
import sys, r6lib as A, sukuna8, dismantle8, cleave8, held8, fuga10 as fuga8, inspect7 as I
from types import SimpleNamespace as NS
def save(t, cuts, hits, exits, limbs): A.save("clips/%s.blend" % t.name, t, cuts, hits, exits, limbs); s = A.stats(t.act); print(t.name, t.end, "frames,", s["keys"], "keys,", s["not_bezier"], "not Bezier")
if __name__ == "__main__" and sys.argv[1:] == ["Flame"]:          # only this one: the other .blend files stay as they are
    t = fuga8.make(); save(t, fuga8.CUTS, fuga8.HITS, fuga8.EXITS, fuga8.LIMBS)
elif __name__ == "__main__":
    t = sukuna8.make(); r = A.rows(t.end); I.show(t.name, I.check(t.name, r, sukuna8.CUTS, sukuna8.HITS, sukuna8.LIMBS, spin=sukuna8.SPIN, keys=A.stats(t.act), exits=sukuna8.EXITS, punch=sukuna8.PUNCH)); save(t, sukuna8.CUTS, sukuna8.HITS, sukuna8.EXITS, sukuna8.LIMBS)
    t = dismantle8.make(); save(t, dismantle8.CUTS, dismantle8.HITS, dismantle8.EXITS, dismantle8.LIMBS)
    t = cleave8.lunge(); save(t, [0, 25], [9], [25], ("rarm",))
    t = cleave8.make(); save(t, cleave8.CUTS, [7] + cleave8.CUT + [cleave8.TOSS], cleave8.EXITS, ("rarm",) * 10)
    t = held8.make(); save(t, held8.CUTS, held8.HITS, held8.EXITS, held8.LIMBS)
    t = fuga8.make(); save(t, fuga8.CUTS, fuga8.HITS, fuga8.EXITS, fuga8.LIMBS)
