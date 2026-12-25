# python3 runp.py kuro22 [clip ...] [-cfr,pl] [-f0-60-4]: weapon clips with the creature, checks what goes through what
import sys, os, importlib; sys.path[:0]=["/home/claude/k22","/home/claude/kuro","/home/claude/anim10"]; os.chdir("/home/claude/k22")
import r6lib as A, sword10 as W, legs8, balance8, dance8, stiff8, view as V, pull as U, clash as X, numpy as np
m=importlib.import_module(sys.argv[1]); only=[a for a in sys.argv[2:] if not a.startswith("-")]; cams=[a[2:].split(",") for a in sys.argv if a.startswith("-c")]; cams=cams[0] if cams else ["front","ql"]; fr=[a[2:].split("-") for a in sys.argv if a.startswith("-f")]
for fn in m.CLIPS:
    if only and fn.__name__ not in only: continue
    t,cuts,hits,exits,names,poses,_,kind=fn()[:8]; r,b=W.save("clips/%s.blend"%t.name,t,cuts,hits,exits,names); s=A.stats(t.act); print("=====",t.name,t.end,"frames",s["keys"],"keys, not Bezier:",s["not_bezier"])
    legs8.report(t.name,r); balance8.report(t.name,r); stiff8.report(t.name,r)
    if not kind: continue
    ev={n:f/60 for n,f in zip(names,hits)}; T=U.track(r,b,ev,kind); C=[]; mouth=[]
    for f,q in enumerate(T):
        L=U.pieces(q,kind); C.append((f,{})); worst={}
        for a,e,rad,c in L:
            near=X.deep(q["P"],X.seg(a,e,18),min(rad,.12)*.0,("rarm",))
            for k,(d,i) in near.items(): worst[k]=(max(worst.get(k,(0,0))[0],d),i)
        C[-1]=(f,worst)
    print("through him:",X.spans(C)); D=[np.linalg.norm(q["h"]-q["lips"]) for q in T]; print("fist - lips: ",{k:round(float(D[int(v*60)]),2) for k,v in ev.items()},"most %.2f"%max(D))
    if "-n" in sys.argv: continue
    P=poses if not fr else [(str(f),f) for f in range(int(fr[0][0]),int(fr[0][1])+1,int(fr[0][2]))]; dr=[]
    for c in cams:
        l=[]
        for n,f in P:
            q=T[min(f,len(T)-1)]; ex=[U.tri(*x) for x in U.pieces(q,kind)]; _,L=V.scene(r[min(f,len(r)-1)],"kuro",ex,creature=q["pet"]); l.append(V.render(L,c,230,230,"%s %d"%(n,f)))
        dr.append(l)
    V.sheet(dr,"/tmp/w/%s.jpg"%t.name,cols=10)
