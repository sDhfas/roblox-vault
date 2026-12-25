# the clips KxPullStaff and KxStowStaff as plain numbers for the rope test outside the game (rope/test.luau): where every part of him, his fist and the lips are, 60 times a second
import sys, os; sys.path[:0]=["/home/claude/k22","/home/claude/kuro","/home/claude/anim10"]; os.chdir("/home/claude/k22")
import sword10 as W, pull as U, kuro22 as m, numpy as np
out=["return {"]
for fn in m.CLIPS:
    if fn.__name__ not in("pull_staff","stow_staff"): continue
    t,cuts,hits,exits,names,poses,_,kind=fn()[:8]; r,b=W.save("/tmp/w/_%s.blend"%t.name,t,cuts,hits,exits,names); ev={n:f/60 for n,f in zip(names,hits)}; T=U.track(r,b,ev,kind)
    out.append("%s={ev={%s},f={"%(t.name,",".join("%s=%.5f"%(k,v) for k,v in ev.items())))
    for q in T:
        n=[]
        for k in("torso","head","larm","rarm","lleg","rleg"):
            M,c=q["P"][k]; n+=[*c,*np.asarray(M).reshape(-1)]          # x y z, then the nine numbers row by row (as CFrame.new takes them)
        Mt=q["P"]["torso"][0]; n+=[*q["h"],*np.asarray(q["held"]).reshape(-1),*q["lips"],*(-(Mt@q["pet"][1]))]
        out.append("{"+",".join("%.4f"%x for x in n)+"},")
    out.append("}},"); print(t.name,len(T),ev)
out.append("}")
open("/home/claude/k22/rope/clips.luau","w").write("\n".join(out)); print(os.path.getsize("/home/claude/k22/rope/clips.luau"))
