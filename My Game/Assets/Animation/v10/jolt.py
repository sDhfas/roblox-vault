"""jolt.py clip [cut]: how fast the corners of every part move and how suddenly that changes (only what is above the water). studs/s and studs/s^2, 60 fps"""
import sys, numpy as np; import r6lib as A; from fight_core import parts, corners
def points(rows):
    P=np.array([[ [tuple(q) for q in corners(k,*parts(r)[k])] if k!="head" else [tuple(parts(r)[k][1]+parts(r)[k][0]@__import__("mathutils").Vector(c)) for c in ((-.6,0,-.6),(.6,0,-.6),(-.6,0,.6),(.6,0,.6),(-.6,1.2,-.6),(.6,1.2,-.6),(-.6,1.2,.6),(.6,1.2,.6))] if False else [tuple(q) for q in corners(k,*parts(r)[k])] for k in ("torso","head","rarm","larm","rleg","lleg")] for r in rows]); P[...,1]+=3; return P
def report(rows,name="",fps=60,top=6):
    P=points(rows); V=np.diff(P,axis=0)*fps; Ac=np.diff(V,axis=0)*fps; up=(P[...,1]>.0); N=("torso","head","rarm","larm","rleg","lleg"); print("==",name,len(rows),"frames")
    for i,n in enumerate(N):
        v=np.linalg.norm(V[:,i],axis=-1)*up[1:,i]; a=np.linalg.norm(Ac[:,i],axis=-1)*up[2:,i]; vm=v.max(1); am=a.max(1); F=[]; b=am.copy()
        for _ in range(top): f=int(b.argmax()); F.append("%d:%d"%(f+1,b[f])); b[max(0,f-6):f+7]=0
        print("%-6s fastest %5.1f @%d | sudden "%(n,vm.max(),vm.argmax()),"  ".join(F))
    return P
if __name__=="__main__":
    n,rows,info=A.load("clips/%s.blend"%sys.argv[1]); print(info["hits"]); report(rows,n+" (before)")
    import emerge10; report(emerge10.post(n,rows),n)
