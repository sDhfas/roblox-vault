import exportk as X, kuro22 as K, re
OPT={"KxPullArc":"draw = true","KxPullDagger":"draw = true","KxPullStaff":"draw = true, staffLeft = true","KxDagger4":'lockLegs = true, weapon = "Dagger"',"KxVanish":"lockLegs = true, fadeIn = 0.19, fadeOut = 0.14"}
for n in "FBLR": OPT["KxFlash"+n]="lockLegs = true, fadeIn = 0.01"
NAMES=["KxPullArc","KxPullDagger","KxPullStaff","KxStowArc","KxStowDagger","KxStowStaff","KxDagger4","KxVanish","KxFlashF","KxFlashB","KxFlashL","KxFlashR"]
tail=X.TAIL
a=tail.index("	Clips[name] = {"); b=tail.index("\n",a)
tail=tail[:a]+'''	Clips[name] = { name = name, weapon = c.weapon, limb = c.weapon and "Right Arm" or nil, draw = c.draw, blade = blade, keys = keys, length = keys[#keys].t, fadeIn = c.fadeIn or 0.09, fadeOut = c.fadeOut or 0.25, exit = c.exit, loop = c.loop, lockLegs = c.lockLegs, events = c.events, mask = MASK, baked = true, bodyScale = true }'''+tail[b:]
i=tail.index("	local sheath -- how far"); j=tail.index("	Clips[name] = {"); tail=tail[:i]+tail[j:]
tail=tail.replace("return Clips\n",'''-- when the stroke is over his legs may walk again: the same clip without lockLegs, from that second on (Shared.KuroFX swaps them)
do
	local c = table.clone(Clips.KxDagger4)
	c.lockLegs = nil
	Clips.KxDagger4.loose = { t = 0.7, clip = c }
end
return Clips
''')
X.TAIL=tail
X.write("BlenderKuro4",["-- The Sorcerer Killer, fourth set (user, 2026-12-24 16:47): KxPull* = a weapon comes out of the creature (events grab, out; the staff in three pieces: tug1, tug2), KxStow* = he gives it back (back = the creature has the",
"-- point of it, gone = it is down; the staff in three gulps), KxDagger4 = the last dagger stroke, into the throat, KxVanish = the flash step when he has stood still for a while, KxFlash* = he comes out of his dash.",
"-- Blender R6 rig: vault Assets/Animation/k22/kuro22.py, clips/*.blend -> export_kuro.py. Shared.RigAnimator plays them, Shared.KuroFX puts the weapons where the blade tracks say."],
 [X.clip(n,OPT.get(n,""),"",blade=not n.startswith("KxVanish") and not n.startswith("KxFlash")) for n in NAMES])
p=X.OUT+"KuroMotion.lua"; s=open(p).read(); n0=len(s)
for n in("KuroVanish","PullArc","PullStaff","PullDagger"):          # the old ones out (they are in ServerStorage.Backups.EveningOrder_20261224)
    s,k=re.subn(r"(?ms)^%s=\\{.*?^(?=[A-Za-z]+=\\{|\\}\n)"%n,"",s) if False else re.subn(r"(?ms)^%s=\{.*?(?=^[A-Z][A-Za-z]+=\{|^\}\n)"%n,"",s); print(n,k)
open(p,"w").write(s); print("KuroMotion",n0,"->",len(s))
p=X.OUT+"BlenderKuro2.lua"; s=open(p).read(); s,k=re.subn(r"(?ms)^\tKxDagger4 = \{.*?^\t\}, blade = \{.*?\},\n","",s); print("old KxDagger4 out of BlenderKuro2:",k); s=s.replace("KxDagger4 = 0.56, ",""); open(p,"w").write(s)
