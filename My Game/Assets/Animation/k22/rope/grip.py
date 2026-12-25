import sys, os; sys.path[:0]=["/home/claude/k22","/home/claude/kuro","/home/claude/anim10"]; os.chdir("/home/claude/k22")
import sword10 as W, kuro22 as m, view as V, numpy as np
A=np.array; REAR={"Arc":1.21,"Dagger":.69}
for fn in (m.pull_arc,m.stow_arc,m.pull_dagger,m.stow_dagger):
    t,cuts,hits,exits,names,poses,_,kind=fn()[:8]; r,b=W.save("/tmp/w/_x.blend",t,cuts,hits,exits,names); ev={n:f/60 for n,f in zip(names,hits)}; print(t.name,ev,len(r)); L=[]
    for f in range(len(r)):
        P=V.frames_of(r[f]); M,h=V.fist(P); d=(M@A(V.ROT(*b[f])))[:,1]; q=M.T@(-d); ang=np.degrees(np.arccos(np.clip(q[1],-1,1))); deep=0
        for k in np.linspace(.5,REAR[kind],10):
            p=M.T@(h-d*k-P["rarm"][1])
            if p[1]>-.35: deep=max(deep,min(.5-abs(p[0]),1-abs(p[1]),.5-abs(p[2])))
        if deep>.04: L.append("%.2f: %.0f deg (%.2f %.2f %.2f) %.2f"%(f/60,ang,*q,deep))
    print("  "+"\n  ".join(L[::4]))
