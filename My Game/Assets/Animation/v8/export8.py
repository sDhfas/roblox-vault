# export8.py -- reads the saved .blend clips back and writes the two modules for Roblox:
#   CombatClips.lua  Yuki, Kamo, Reggie, all stances       SukunaClips.lua  everything Sukuna does with his body, plus the one he is holding
#   GetUpClip.lua    picking himself up off the floor (Shared.Ragdoll plays it)
# It only writes FILES. Putting them into the game is a separate step.
import glob, os, re, math, r6lib as A, combat_clips as C, export_clips as X, inspect7 as I, cleave8
from types import SimpleNamespace as NS
from export7 import back
from fight_core import R, FPS
HIS = ("SukunaM1", "Dismantle", "Lunge", "Cleave", "CleaveHeld", "Flame"); LOCK = ("Dismantle", "Lunge", "CleaveHeld"); OUT = {"Cleave": (126, .65), "Dismantle": (238, .5), "Flame": (420, .5)}   # OUT: from this frame he settles into his swaying stance, over so many seconds (settle first and hand over after = a second little move of the head, reads as a twitch)
NAMES = {"Dismantle": lambda i: "cut%d" % (i + 1), "Lunge": lambda i: "low", "Cleave": lambda i: ("grab", *("cut%d" % k for k in range(1, 9)), "toss")[i], "CleaveHeld": lambda i: "grab", "Flame": lambda i: ("clap", "release")[i]}
def tidy(s): return re.sub(r"(\d\.\d{4})\d+", r"\1", s)
GETUP = """-- ReplicatedStorage/Shared/GetUpClip (ModuleScript, GENERATED - do not hand-edit) - 2026-12-22
-- Picking himself up off the floor: hands down, one knee, stands, shakes it off. Blender R6 rig: vault Assets/Animation/v8/getup8.py,
-- clips/GetUp.blend -> export8.py. Shared.Ragdoll plays it and blends into it from however the body really lies.
-- row = frame (60 fps) | root r3 p3 | neck | rarm | larm | rleg | lleg (upright) | rarm p | larm p | rleg p | lleg p (torso axes, scale 1)
local ROWS = {
%s
}
local V = Vector3.new
local keys = {}
for _, f in ROWS do
	table.insert(keys, { t = f[1] / 60, ease = "linear", pose = {
		root = { f[2], f[3], f[4], p = V(f[5], f[6], f[7]) }, neck = { f[8], f[9], f[10] },
		rarm = { f[11], f[12], f[13], p = V(f[23], f[24], f[25]) }, larm = { f[14], f[15], f[16], p = V(f[26], f[27], f[28]) },
		rleg = { f[17], f[18], f[19], p = V(f[29], f[30], f[31]) }, lleg = { f[20], f[21], f[22], p = V(f[32], f[33], f[34]) },
	} })
end
return { keys = keys, length = keys[#keys].t, baked = true, bodyScale = true, fadeIn = 0.34, fadeOut = 0.22,
	mask = { root = 1, neck = 1, rarm = 1, larm = 1, rleg = 1, lleg = 1 } }
"""
def getup(rows):
    k = X.reduce(rows, [], 1.6, .03, 6); L = "\n".join("\t{%d,%s}," % (f, ",".join(X.num(v, 2 if (3 <= i < 6 or i >= 21) else 0) for i, v in enumerate(rows[f]))) for f in k)
    open("GetUpClip.lua", "w").write(GETUP % L); print("GetUpClip", len(k), "keys")
def main():
    new = {}
    for p in sorted(glob.glob("clips/[A-Z]*.blend")): n, rows, info = A.load(p); new[n] = (rows, info)
    getup(new.pop("GetUp")[0]); his, rest = [], []
    for n in HIS:
        rows, i = new[n]; ev = [(h / FPS, "hit%d" % (j + 1) if n == "SukunaM1" else NAMES[n](j)) for j, h in enumerate(i["hits"])]; his.append((NS(name=n, loop=False, events=ev), rows))
        if n == "SukunaM1": X.COMBO[n] = ([x / FPS for x in i["cuts"]], [x / FPS for x in i["hits"]]); X.EXITS[n] = tuple(x / FPS for x in i["exits"])
    for fn in C.ALL:
        c = fn()
        if c.name in HIS: continue
        if c.name in new: rows, i = new[c.name]; rest.append((NS(name=c.name, loop=False, events=[(h / FPS, "hit%d" % (j + 1)) for j, h in enumerate(i["hits"])]), rows)); X.COMBO[c.name] = ([x / FPS for x in i["cuts"]], [x / FPS for x in i["hits"]]); X.EXITS[c.name] = tuple(x / FPS for x in i["exits"])
        else: rest.append((c, c.bake()))
    head = "export_clips.py (v6, 2026-12-21)."; tail = "events = raw.events })"; keep = dict(X.COMBO)
    def write(clips, path, combos, title, note):
        s, info = X.lua(clips); s = s.replace("ReplicatedStorage/Shared/CombatClips", "ReplicatedStorage/Shared/" + title).replace(head, note)
        for n in keep:          # only the combos that live in this module
            if n not in combos: s = re.sub(r"\n\t%s = \{ exits = [^\n]+" % n, "", s)
        for n in LOCK: s = s.replace("\t%s = { loop = false," % n, "\t%s = { loop = false, lock = true," % n)
        for n, (f, o) in OUT.items(): s = s.replace("\t%s = { loop = false," % n, "\t%s = { loop = false, exit = %g, out = %g," % (n, f / FPS, o))
        assert s.count(tail) == 1; s = s.replace(tail, "events = raw.events, lockLegs = raw.lock%s })" % (", exit = raw.exit, fadeOut = raw.out" if title == "SukunaClips" else "")); s = tidy(s); return s, info
    s1, i1 = write(rest, None, ("YukiM1", "KamoM1", "ReggieM1"), "CombatClips", "export_clips.py; Yuki's M1 from clips/YukiM1.blend -> export8.py (v8, 2026-12-22). Sukuna's clips live in Shared.SukunaClips now.")
    s2, i2 = write(his, None, ("SukunaM1",), "SukunaClips", "export8.py (v8, 2026-12-22): clips/SukunaM1, Dismantle, Lunge, Cleave, CleaveHeld, Flame .blend.")
    # the body hanging from his fist: frame (from the grab), where his fist is, how the body is turned (his own space, scale 1). Every second frame.
    path = cleave8.carry(new["Cleave"][0]); F = [q for q in path if (q[0] - 7) % 2 == 0 or q[0] == cleave8.TOSS]; H = []
    for f, h, M in F: e = A._eul(M); H.append("{%d,%s,%s}" % (f, ",".join(X.num(v, 2) for v in h), ",".join(X.num(v, 1) for v in e)))
    hold = "-- Cleave: the one in his hand. row = frame of the Cleave clip | his fist x y z (studs at scale 1, his HumanoidRootPart) | how the body hangs, degrees\nClips.Hold = { Throat = V(0, 1.05, -.3), Fps = 60, Rows = {\n"
    for a in range(0, len(H), 6): hold += "\t" + ",".join(H[a:a+6]) + ",\n"
    hold += "} }\nreturn Clips\n"; assert s2.rstrip().endswith("return Clips"); s2 = s2.rstrip()[:-len("return Clips")] + hold
    open("CombatClips.lua", "w").write(s1); open("SukunaClips.lua", "w").write(s2); print("CombatClips", len(s1), "SukunaClips", len(s2), i2)
    for n, (rows, i) in new.items():
        s = s2 if n in HIS else s1; b = back(re.sub(r"(lock = true|out = [\d.]+|exit = [\d.]+), ", "", s), n)
        w = max(max(I._ang(R(*x[a:a+3]).to_quaternion(), R(*y[a:a+3]).to_quaternion()) for a in X.ANG) for x, y in zip(rows, b)); d = max((I.Vector(I.tip(x, k)) - I.Vector(I.tip(y, k))).length for x, y in zip(rows, b) for k in ("rarm", "larm", "rleg", "lleg"))
        print("  %-10s Blender vs file: %.2f deg, %.3f studs | frames %d = %d" % (n, w, d, len(rows), len(b)))
if __name__ == "__main__": main()
