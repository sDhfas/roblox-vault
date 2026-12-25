import sys; sys.path[:0]=["/home/claude/k22","/home/claude/kuro","/home/claude/anim10"]
import kag20 as m, sword10 as W, view as V, numpy as np
A=np.array
t,cuts,hits,exits,names,poses=m.show()[:6]; r,bl=W.save("clips/%s.blend"%t.name,t,cuts,hits,exits,names)
for f in range(int(sys.argv[1]),int(sys.argv[2])+1):
    P=V.frames_of(r[f]); Ma,h=V.fist(P); M=Ma@A(V.ROT(*bl[f])); d=M[:,1]; Mh,ch=P["head"]; Mt,ct=P["torso"]
    best=9; bt=9
    for u in np.linspace(.4,2.95,40):
        q=h+d*u+M[:,2]*(.18*((u-.4)/2.55)**2); x=Mh.T@(q-ch)
        if abs(x[1])<.62: best=min(best,np.hypot(x[0],x[2]))
        y=Mt.T@(q-ct); bt=min(bt,max(abs(y[0])-1,abs(y[1])-1,abs(y[2])-.5))
    L=lambda p:(Mt.T@(p-ct)).round(2)
    print(f,"fist",L(h),"dir",(Mt.T@d).round(2),"tip",L(h+d*2.95),"to head axis %.2f"%best,"to torso %.2f"%bt)
