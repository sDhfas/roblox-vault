# export7.py -- reads the saved .blend clips back (whatever was changed by hand counts), checks them, writes CombatClips.lua for Roblox.
# Clips without a .blend yet still come from combat_clips.py. It only writes a FILE: putting it into the game is a separate step.
import sys, os; sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))      # fight_core, combat_clips ... live one folder up
import sys, glob, os, re, json
from types import SimpleNamespace as NS
import r6lib as A, combat_clips as C, export_clips as X, inspect7 as I
from fight_core import R, FPS, math
def back(txt, name):
    """what Roblox will play: the reduced keys of the file, interpolated the way RigAnimator does it (slerp)"""
    blk = txt[txt.index("\t%s = { loop" % name):]; blk = blk[blk.index("frames = {") + 10:blk.index("\n\t} },")]; K = [[float(x) for x in m.split(",")] for m in re.findall(r"\{([^{}]+)\}", blk)]; out = []
    for a, b in zip(K, K[1:]):
        for f in range(int(a[0]), int(b[0]) + (b is K[-1])):
            u = (f - a[0]) / (b[0] - a[0]); r = [x + (y - x) * u for x, y in zip(a[1:], b[1:])]
            for i in X.ANG: q = R(*a[1+i:4+i]).to_quaternion().slerp(R(*b[1+i:4+i]).to_quaternion(), u); r[i:i+3] = A._eul(q.to_matrix())
            out.append(r)
    return out
def main(out="CombatClips_v7.lua"):
    new = {}
    for p in sorted(glob.glob("clips/[A-Z]*.blend")): n, rows, info = A.load(p); new[n] = (rows, info)
    clips = []
    for fn in C.ALL:
        c = fn()
        if c.name in new:
            rows, i = new[c.name]; clips.append((NS(name=c.name, loop=False, events=[(h / FPS, "hit%d" % (j + 1)) for j, h in enumerate(i["hits"])]), rows)); X.COMBO[c.name] = ([x / FPS for x in i["cuts"]], [x / FPS for x in i["hits"]]); X.EXITS[c.name] = tuple(x / FPS for x in i["exits"])
        else: clips.append((c, c.bake()))
    s, info = X.lua(clips); s = s.replace("export_clips.py (v6, 2026-12-21).", "export_clips.py; v7 (2026-12-22): %s from clips/*.blend -> export7.py." % ", ".join(sorted(new)))
    s = re.sub(r"(\d\.\d{4})\d+", r"\1", s); open(out, "w").write(s); print(len(s), "characters;", {n: "%d frames -> %d keys" % info[n] for n in new})
    for n, (rows, i) in new.items():
        b = back(s, n); w = max(max(I._ang(R(*x[a:a+3]).to_quaternion(), R(*y[a:a+3]).to_quaternion()) for a in X.ANG) for x, y in zip(rows, b)); d = max((I.Vector(I.tip(x, k)) - I.Vector(I.tip(y, k))).length for x, y in zip(rows, b) for k in ("rarm", "larm", "rleg", "lleg"))
        st = {"SukunaM1": C.stance_sukuna, "YukiM1": C.stance_yuki}[n]().bake()[0]; g = max(I._ang(I.parts(rows[0])[k][0].to_quaternion(), I.parts(st)[k][0].to_quaternion()) for k in I.PART.values())
        print("  %-9s Blender vs file: %.2f deg, %.3f studs at a hand or foot | first pose vs the stance in the game: %.1f deg | frames %d = %d" % (n, w, d, g, len(rows), len(b)))
    return s
if __name__ == "__main__": main()
