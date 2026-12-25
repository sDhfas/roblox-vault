import sys; sys.path[:0]=["/home/claude/k22","/home/claude/kuro","/home/claude/anim10"]
import kuro22 as m, sword10 as W, view as V, numpy as np
A=np.array
fn=getattr(m,sys.argv[1]); a,b,st=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
t=fn()[0]; r,bl=W.save("clips/%s.blend"%t.name,t,*fn()[1:5]) if False else W.save("clips/%s.blend"%t.name,*(lambda q:(q[0],q[1],q[2],q[3],q[4]))(fn()))
prev=None
for f in range(a,b+1):
    P=V.frames_of(r[f]); Mt,ct=P["torso"]; Ma,h=V.fist(P); M=Ma@A(V.ROT(*bl[f])); d=Mt.T@M
    turn=0 if prev is None else np.degrees(np.arccos(np.clip((np.trace(prev.T@M)-1)/2,-1,1))); prev=M
    if (f-a)%st==0: print(f,"dir",d[:,1].round(2),"edge",(-d[:,2]).round(2),"turned %.0f deg"%turn)
