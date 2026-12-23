# build7.py -- makes the .blend files from the key lists (only for NEW clips: afterwards the .blend is the original, edit that)
import sys, importlib, os, r6lib as A
def one(mod):
    m = importlib.import_module(mod); t = m.make(); A.save("clips/%s.blend" % t.name, t, m.CUTS, m.HITS, m.EXITS, m.LIMBS); return t.name, A.stats(t.act)
if __name__ == "__main__":
    for mod in sys.argv[1:] or ("sukuna7", "yuki7"): n, s = one(mod); print(n, s["keys"], "keys,", s["not_bezier"], "not Bezier; keyed frames per control", {k: len(v) for k, v in s["frames"].items()})
    A.build("R6 rig"); t = A.Take("NewClip", 60); import sukuna7
    t.foot("R", [(0, (.5, -.3, 0, -14)), (60, (.5, -.3, 0, -14))]); t.foot("L", [(0, (-.5, .3, 0, 0)), (60, (-.5, .3, 0, 0))]); t.chest([(0, (3, -12, 0)), (60, (3, -12, 0))]); t.hips([(0, (0, 0, .08)), (60, (0, 0, .08))])
    t.hand("R", [(0, (.3, .15, -.94, 0)), (60, (.3, .15, -.94, 0))]); t.hand("L", [(0, (.4, -.1, -.9, 0)), (60, (.4, -.1, -.9, 0))]); t.head([(0, (0, 0, 0)), (60, (0, 0, 0))]); A.save("clips/_NEW_CLIP_start_here.blend", t, [0, 60], [20], [30], ("rarm",))
