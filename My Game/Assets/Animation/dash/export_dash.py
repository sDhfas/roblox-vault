import re,sys,math
from dash import *
src=open('/mnt/user-data/uploads/Animation/v9/export_clips.py').read(); a=src.index('def reduce'); b=src.index('def lua(clips)')
g={'math':math,'R':R}
for pat in (r'^ANG\s*=.*$|^ANG, POS.*$',r'^POS\s*=.*$'):
    m=re.search(pat,src,re.M)
    if m: exec(m.group(0),g)
g.setdefault('ANG',(0,6,9,12,15,18)); g.setdefault('POS',(3,21,24,27,30)); exec(src[a:b],g); reduce,num=g['reduce'],g['num']
OPT={"DashFront":"exit = 0.36, fadeOut = 0.22","DashBack":"exit = 0.33, fadeOut = 0.22","DashRight":"exit = 0.33, fadeOut = 0.22"}
L=["-- ReplicatedStorage/Shared/DashClips (ModuleScript, GENERATED - do not hand-edit) - 2026-12-24",
"-- The body of the dash: forward, back, to the side (left = right mirrored; forward has a mirrored twin, so two dashes in a row do not look the same).",
"-- R6 only. Vault Assets/Animation/dash: dash.py + fight_core.py -> export_dash.py. Shared.RigAnimator plays them, Controllers/DashController moves the body.",
"-- row = frame (60 fps) | root r3 p3 | neck | rarm | larm | rleg | lleg (upright) | rarm p | larm p | rleg p | lleg p (torso axes, scale 1)","local RAW = {"]
for n in CL:
    c=CL[n](); rows=c.bake(); ev=sorted(c.events); k=reduce(rows,[round(t*FPS) for t,_ in ev],deg=1.0,stud=.018,longest=9)
    L.append("\t%s = { %s, events = { %s }, frames = {"%(n,OPT[n],", ".join('{ t = %.4g, name = "%s" }'%(t,x) for t,x in ev)))
    for a in range(0,len(k),4): L.append("\t\t"+",".join("{%d,%s}"%(f,",".join(num(v,2 if (3<=i<6 or i>=21) else 1) for i,v in enumerate(rows[f]))) for f in k[a:a+4])+",")
    L.append("\t} },"); print(n,len(rows),'->',len(k),report(c,rows)[16:200])
L.append('''}
local V = Vector3.new
local MASK = { root = 1, neck = 1, rarm = 1, larm = 1, rleg = 1, lleg = 1 }
local Clips = {}
local function clip(name, c, mirror)
	local m = mirror and -1 or 1
	local keys = {}
	for _, f in c.frames do
		local function rot(i) return { f[i], f[i + 1] * m, f[i + 2] * m } end
		local function part(i, p) return { f[i], f[i + 1] * m, f[i + 2] * m, p = V(f[p] * m, f[p + 1], f[p + 2]) } end
		local rarm, larm, rleg, lleg = part(11, 23), part(14, 26), part(17, 29), part(20, 32)
		if mirror then rarm, larm, rleg, lleg = larm, rarm, lleg, rleg end
		table.insert(keys, { t = f[1] / 60, ease = "linear", pose = { root = part(2, 5), neck = rot(8), rarm = rarm, larm = larm, rleg = rleg, lleg = lleg } })
	end
	Clips[name] = { name = name, keys = keys, length = keys[#keys].t, fadeIn = 0.05, fadeOut = c.fadeOut, exit = c.exit, lockLegs = true, events = c.events, mask = MASK, baked = true, bodyScale = true, dash = true }
end
clip("Front", RAW.DashFront)
clip("Front2", RAW.DashFront, true)
clip("Back", RAW.DashBack)
clip("Right", RAW.DashRight)
clip("Left", RAW.DashRight, true)
return Clips
''')
open('DashClips.lua','w').write("\n".join(L)); print(len("\n".join(L)))
