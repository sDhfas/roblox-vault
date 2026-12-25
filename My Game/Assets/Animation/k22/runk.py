# python3 runk.py kag20 [clip ...] [-cq,fr] [-n]: builds sword clips of hers, saves clips/<name>.blend, checks, contact sheet /tmp/w/<name>.jpg
import sys, os, importlib; sys.path[:0]=["/home/claude/k22","/home/claude/kuro","/home/claude/anim10"]; os.chdir("/home/claude/k22"); os.makedirs("clips",exist_ok=True)
import r6lib as A, sword10 as W, legs8, balance8, dance8, stiff8, view as V, numpy as np
W.LONG = 3.05          # (her sword is 0.54 of what it was made as: grip to tip)
m=importlib.import_module(sys.argv[1]); only=[a for a in sys.argv[2:] if not a.startswith("-")]; cams=[a[2:].split(",") for a in sys.argv if a.startswith("-c")]; cams=cams[0] if cams else ["q","fr"]; ALL=[]
for fn in m.CLIPS:
    if only and fn.__name__ not in only: continue
    r_=fn(); t,cuts,hits,exits,names,poses=r_[:6]; r,b=W.save("clips/%s.blend"%t.name,t,cuts,hits,exits,names); s=A.stats(t.act); print("=====",t.name,t.end,"frames",s["keys"],"keys, not Bezier:",s["not_bezier"])
    legs8.report(t.name,r); balance8.report(t.name,r); dance8.report(t.name,r); stiff8.report(t.name,r)
    F=[V.frames_of(x) for x in r]; T=[]
    for P,q in zip(F,b): M,h=V.blade_in_hand(P,q); T.append(h+M@np.array((0,3.0,.1)))
    T=np.array(T); v=np.linalg.norm(np.diff(T,axis=0),axis=1)*60; print("blade      tip at most %.0f studs/s @%d | lowest %.2f @%d"%(v.max(),v.argmax(),T[:,1].min(),T[:,1].argmin()))
    import clash as X
    L=[]
    for f,(P,q) in enumerate(zip(F,b)):
        if getattr(m,"DRAWN",lambda n,f:True)(t.name,f): M,h=V.blade_in_hand(P,q); L.append((f,X.deep(P,X.seg(h+M@np.array((0,.45,0)),h+M@np.array((0,3.,.1))),0.,("rarm",))))
    print("in her body",X.spans(L))
    if "-n" in sys.argv: continue
    dr=[]
    for c in cams: dr.append([V.kag(r[min(f,len(r)-1)],b[min(f,len(r)-1)],getattr(m,"DRAWN",lambda n,f:True)(t.name,f),c,230,230,"%s %d"%(n,f),trail=[T[g] for g in range(max(0,f-6),min(f,len(r)-1)+1)] if getattr(m,"DRAWN",lambda n,f:True)(t.name,f) else None) for n,f in poses])
    V.sheet(dr,"/tmp/w/%s.jpg"%t.name,cols=12); ALL+=dr
if ALL and "-all" in sys.argv: V.sheet(ALL,"/tmp/w/all.jpg",cols=12)
