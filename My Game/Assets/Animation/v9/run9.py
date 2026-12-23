# python3 run9.py ryu9 [clip ...]: builds the clips in Blender, saves clips/<name>.blend, prints the checks, writes a contact sheet /tmp/w/<name>.jpg
import sys, importlib, time, r6lib as A, look8, legs8, balance8, dance8, stiff8, os
m = importlib.import_module(sys.argv[1]); only = [a for a in sys.argv[2:] if not a.startswith("-")]
for fn in m.CLIPS:
    if only and fn.__name__ not in only: continue
    t, cuts, hits, exits, names, poses = fn(); rows = A.rows(t.end); n = t.name; s = A.stats(t.act)
    A.save("clips/%s.blend" % n, t, cuts, hits, exits, names); print("=====", n, t.end, "frames", s["keys"], "keys, not Bezier:", s["not_bezier"])
    legs8.report(n, rows); balance8.report(n, rows); dance8.report(n, rows); stiff8.report(n, rows)
    if "-n" in sys.argv: look8.numbers(rows)
    look8.sheet(rows, poses, "/tmp/w/%s.jpg" % n, cams=("side", "3/4L"), size=200, per=len(poses), foe=False, look=(0, .3, -.4))
