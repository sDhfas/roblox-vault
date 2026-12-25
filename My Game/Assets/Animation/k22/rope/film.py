# film.py WHICH SEED: a draw out of the real rope code, drawn with the figure
import sys, os, subprocess; sys.path[:0]=["/home/claude/k22","/home/claude/kuro","/home/claude/anim10"]; os.chdir("/home/claude/k22")
import sword10 as W, kuro22 as m, view as V, pull as U, numpy as np
A=np.array; which,seed=sys.argv[1],sys.argv[2]; frm=[int(x) for x in sys.argv[3].split("-")]; cams=sys.argv[4].split(","); rope=sys.argv[5] if len(sys.argv)>5 else "/home/claude/game/src/ReplicatedStorage/Shared/KuroRope.lua"
s="local WHICH, SEED = %r, %s\n"%(which,seed)+open("rope/film.luau").read(); open("/tmp/w/_film.luau","w").write(s)
o=subprocess.run(["rope/build.sh","/tmp/w/_film.luau",rope],capture_output=True,text=True); 
if o.stderr: print(o.stderr[:600])
N=[[float(x) for x in l.split()] for l in o.stdout.splitlines() if l.strip()]
t,cuts,hits,exits,names,poses,_,kind=m.pull_staff()[:8]; r,b=W.save("/tmp/w/_x.blend",t,cuts,hits,exits,names); red,dark=(214,26,40),(200,186,168); rows=[]
for c in cams:
    l=[]
    for f in range(*frm):
        n=min(N,key=lambda q:abs(q[0]-f/60)); x=A(n[1:]).reshape(5,3); R=r[min(f,len(r)-1)]; P=V.frames_of(R); M,h=V.fist(P); d=U.nrm(x[0]-h); ex=[U.tri(h-d*1.5,x[0],.16,red),U.tri(x[0],x[1],.06,dark),U.tri(x[1],x[2],.16,red),U.tri(x[2],x[3],.06,dark),U.tri(x[3],x[4],.16,red)]
        _,L=V.scene(R,"kuro",ex); l.append(V.render(L,c,230,230,"%d %.2f"%(f,f/60)))
    rows.append(l)
V.sheet(rows,"/tmp/w/rope_%s_%s.jpg"%(which,seed),cols=int(sys.argv[6]) if len(sys.argv)>6 else 10)
