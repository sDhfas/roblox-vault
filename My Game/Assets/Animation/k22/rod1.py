import sys; sys.path[:0]=["/home/claude/k22","/home/claude/kuro","/home/claude/anim10"]
import kuro22 as m, sword10 as W, view as V, numpy as np
A=np.array
fn=getattr(m,sys.argv[1]); a,b=int(sys.argv[2]),int(sys.argv[3])
t,cuts,hits,exits,names,poses,_,kind=fn()[:8]; r,bl=W.save("clips/%s.blend"%t.name,t,cuts,hits,exits,names)
for f in range(a,b+1):
    P=V.frames_of(r[f]); Ma,h=V.fist(P); d=(Ma@A(V.ROT(*bl[f])))[:,1]; Mh,ch=P["head"]; Mt,ct=P["torso"]
    rear=h-d*1.5; front=h+d*.6; L=lambda p:(Mh.T@(p-ch)).round(2)
    pts=[rear+(front-rear)*k/10 for k in range(11)]; q=[L(p) for p in pts]; dist=min((np.hypot(x[0],x[2]) if abs(x[1])<.62 else 9) for x in q)
    print(f,"fist head-space",L(h),"rear",L(rear),"dir",(Mt.T@d).round(2),"nearest %.2f"%dist)
