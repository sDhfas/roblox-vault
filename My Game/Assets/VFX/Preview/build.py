# python3 build.py <sim.luau> <BlenderModule> out.txt : poses from the .blend clips + mock.luau + the real modules + the sim -> one file for the luau program
import sys, os, subprocess, re
HERE = os.path.dirname(os.path.abspath(__file__)); E = os.environ.get
ANIM = os.path.abspath(E("ANIM", os.path.join(HERE, "..", "anim9")))      # folder with r6lib.py, fight_core.py and clips/*.blend  (in the vault: Assets/Animation/v9)
SRC = E("SRC", "/home/claude/game/src/ReplicatedStorage/Shared") + "/"    # folder with the game's Shared modules as .lua files
LUAU = E("LUAU", "/tmp/luau/luau"); TMP = E("TMPDIR", "/tmp")             # the luau program: github.com/luau-lang/luau, releases
sys.path.insert(0, ANIM)
import r6lib as A
from fight_core import parts, Vector
import numpy as np
sim, clips_mod, out = os.path.abspath(sys.argv[1]), sys.argv[2], os.path.abspath(sys.argv[3]); mods = sys.argv[4].split(","); prefix = sys.argv[5]
os.chdir(ANIM)
CTR = {"torso": (0, 0, 0), "head": (0, .61, 0), "rarm": (.5, -.5, 0), "larm": (-.5, -.5, 0), "rleg": (-.5, -1, 0), "lleg": (.5, -1, 0)}
NAME = {"torso": "Torso", "head": "Head", "rarm": "Right Arm", "larm": "Left Arm", "rleg": "Right Leg", "lleg": "Left Leg"}
L = ["local POSES = {"]
for f in sorted(os.listdir("clips")):
    if not f.startswith(prefix) or not f.endswith(".blend"): continue
    n, rows, info = A.load("clips/" + f); L.append("[%r] = {" % n)
    for r in rows:
        q = []
        for k, (M, o) in parts(r).items():
            M = np.array(M); c = np.array(o) + M @ np.array(CTR[k]); q.append('["%s"]={%s}' % (NAME[k], ",".join("%.4g" % v for v in list(c) + list(M.reshape(-1)))))
        L.append("{" + ",".join(q) + "},")
    L.append("},")
L.append("}")
s = ("FILM = true\n" if E("FILM") else "") + open(HERE + "/mock.luau").read()      # FILM=1: every 60th of a second, for film.c
for m in mods: s += '\nmodule("%s", function(script, require)\n%s\nend)\n' % (m, open(SRC + m + ".lua").read())
first, rest = open(sim).read().split("\n", 1)      # line 1 says which class it is, then what all sims share, then its casts
s += "\n".join(L) + "\n" + first + "\n" + open(HERE + "/sim_head.luau").read() + rest
open(TMP + "/sim.luau", "w").write(s)
r = subprocess.run([LUAU, TMP + "/sim.luau"], capture_output=True, text=True); t = r.stdout
open(out, "w").write(t); head = [l for l in t.splitlines() if not l.startswith(("P ", "S "))]; print("\n".join(head[:40])); print(r.stderr[:1500])
