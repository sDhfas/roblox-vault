import sys, os; sys.path[:0]=["/home/claude/k22","/home/claude/kuro","/home/claude/anim10"]; os.chdir("/home/claude/k22")
import sword10 as W, kuro22 as m, view as V, numpy as np
A=np.array
t,cuts,hits,exits,names,poses,_,kind=m.pull_staff()[:8]; r,b=W.save("/tmp/w/_x.blend",t,cuts,hits,exits,names)
P=V.frames_of(r[-1]); M,h=V.fist(P); held=M@A(V.ROT(*b[-1])); off=A((0,3,0)); rel=lambda p:(p-off)*A((1,1,-1))
print("fist",rel(h).round(2),"hand end",rel(P["rarm"][1]+M@A((0,-1,0))).round(2),"shoulder end",rel(P["rarm"][1]+M@A((0,1,0))).round(2),"rod 1 along",(held[:,1]*A((1,1,-1))).round(2))
def inside(p):
    q=M.T@(p-P["rarm"][1]); return q,min(.5-abs(q[0]),1-abs(q[1]),.5-abs(q[2]))
a=A((1.25,-.44,-1.12))+off; e=A((-.55,-.48,-1.53))+off; d=(e-a)/np.linalg.norm(e-a); a0=a-d*.125
for u in np.linspace(0,.8,9): q,x=inside(a0+d*u); print("rod 2, %.2f from its end: in the arm %.2f"%(u,x),q.round(2))
e1=h+held[:,1]*.6; print("end of rod 1",rel(e1).round(2),"start of rod 2",rel(a0).round(2))
for u in np.linspace(0,1,9): q,x=inside(e1+(a0-e1)*u); print("chain %.2f: %.2f"%(u,x),q.round(2))
