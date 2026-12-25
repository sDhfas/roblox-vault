"""exportk.py: writes clip modules for the game from saved .blend clips. write(module file, who, script, [clip names], OPT, extra={clip: ', sheath = {...}'}, keep=[lines of clips taken over from the old file])"""
import sys, os, math, re; sys.path[:0]=["/home/claude/k22","/home/claude/kuro","/home/claude/anim10"]
import bpy, r6lib as A, export_clips as X
from fight_core import R as RR, FPS
OUT="/home/claude/game/src/ReplicatedStorage/Shared/"
TAIL='''}
local V = Vector3.new
local MASK = { root = 1, neck = 1, rarm = 1, larm = 1, rleg = 1, lleg = 1 }
local Clips = {}
for name, c in RAW do
	local keys = {}
	for _, f in c.frames do
		table.insert(keys, { t = f[1] / 60, ease = "linear", pose = {
			root = { f[2], f[3], f[4], p = V(f[5], f[6], f[7]) }, neck = { f[8], f[9], f[10] },
			rarm = { f[11], f[12], f[13], p = V(f[23], f[24], f[25]) }, larm = { f[14], f[15], f[16], p = V(f[26], f[27], f[28]) },
			rleg = { f[17], f[18], f[19], p = V(f[29], f[30], f[31]) }, lleg = { f[20], f[21], f[22], p = V(f[32], f[33], f[34]) },
		} })
	end
	local blade
	if c.blade then
		blade = {}
		for i, b in c.blade do blade[i] = { t = b[1] / 60, r = CFrame.Angles(math.rad(b[2]), math.rad(b[3]), math.rad(b[4])) } end
	end
	local sheath -- how far the sheath is pushed down along itself (Shared.CharacterBody)
	if c.sheath then
		sheath = {}
		for i, b in c.sheath do sheath[i] = { t = b[1] / 60, d = b[2] } end
	end
	Clips[name] = { name = name, blade = blade, sheath = sheath, keys = keys, length = keys[#keys].t, fadeIn = c.fadeIn or 0.09, fadeOut = c.fadeOut or 0.25, exit = c.exit, loop = c.loop, lockLegs = c.lockLegs, events = c.events, mask = MASK, baked = true, bodyScale = not c.free }
end
return Clips
'''
def clip(name,opt="",extra="",folder="/home/claude/k22/clips/",post=None,blade=True):
    n,rows,info=A.load(folder+name+".blend"); hits=info["hits"]; ev=info["limbs"]; rows=post(rows) if post else rows; q=list(bpy.context.scene.get("blade",[])); BL=[q[i:i+3] for i in range(0,len(q),3)] if blade else []
    k=X.reduce(rows,hits,deg=1.0,stud=.018,longest=9); worst=0
    for a,b in zip(k,k[1:]):
        for f in range(a,b): u=(f-a)/(b-a); worst=max(worst,max(abs(rows[a][i]+(rows[b][i]-rows[a][i])*u-rows[f][i]) for i in range(21,33)))
    e=", ".join('{ t = %.4g, name = "%s" }'%(h/FPS,x) for h,x in zip(hits,ev)); L=["\t%s = { %sevents = { %s }, frames = {"%(name,opt+", " if opt else "",e)]
    for a in range(0,len(k),4): L.append("\t\t"+",".join("{%d,%s}"%(f,",".join(X.num(v,2 if (3<=i<6 or i>=21) else 1) for i,v in enumerate(rows[f]))) for f in k[a:a+4])+",")
    if BL:
        def off(a,b,f): u=(f-a)/(b-a); x,y=RR(*BL[a]).to_quaternion(),RR(*BL[b]).to_quaternion(); return math.degrees(x.slerp(y,u).rotation_difference(RR(*BL[f]).to_quaternion()).angle)
        kb=[0]
        while kb[-1]<len(BL)-1:
            e=kb[-1]+1
            while e<min(len(BL)-1,kb[-1]+9) and e not in hits and all(off(kb[-1],e+1,f)<1.2 for f in range(kb[-1]+1,e+1)): e+=1
            kb.append(e)
        L.append("\t}, blade = {"+",".join("{%d,%s}"%(f,",".join(X.num(v,1) for v in BL[f])) for f in kb)+"}"+extra+" },")
    else: L.append("\t}"+extra+" },")
    print("%-14s %3d frames -> %2d keys, worst offset %.3f"%(name,len(rows),len(k),worst)); return "\n".join(L)
def old(module,name):
    s=open(OUT+module+".lua").read(); m=re.search(r"(?ms)^\t%s = \{.*?^\t\}.*?\},$"%name,s); return m.group(0)
def write(module,what,entries):
    s="\n".join(["-- ReplicatedStorage/Shared/%s (ModuleScript, GENERATED - do not hand-edit) - 2026-12-24 (evening)"%module]+what+["-- row = frame (60 fps) | root r3 p3 | neck | rarm | larm | rleg | lleg (upright) | rarm p | larm p | rleg p | lleg p (torso axes, scale 1)","local RAW = {"]+entries+[TAIL]); open(OUT+module+".lua","w").write(s); print(module,len(s),"bytes"); assert len(s)<199000
