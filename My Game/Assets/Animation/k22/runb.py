# python3 runb.py clip ... [-cfr,pl]: body clips of kuro22 without the creature handing anything over; dagger in the hand for dag4
import sys, os, importlib; sys.path[:0]=["/home/claude/k22","/home/claude/kuro","/home/claude/anim10"]; os.chdir("/home/claude/k22")
import r6lib as A, sword10 as W, legs8, balance8, dance8, stiff8, view as V, pull as U, clash as X, numpy as np, kuro22 as m
only=[a for a in sys.argv[1:] if not a.startswith("-")]; cams=[a[2:].split(",") for a in sys.argv if a.startswith("-c")]; cams=cams[0] if cams else ["front","q"]; dag="-d" in sys.argv; foe="-foe" in sys.argv
for fn in m.CLIPS:
    if fn.__name__ not in only: continue
    t,cuts,hits,exits,names,poses=fn()[:6]
    if t.bf: r,b=W.save("clips/%s.blend"%t.name,t,cuts,hits,exits,names)
    else: import bpy; r=A.rows(t.end); b=None; bpy.context.scene["blade"]=[]; A.save("clips/%s.blend"%t.name,t,cuts,hits,exits,names)
    s=A.stats(t.act); print("=====",t.name,t.end,"frames",s["keys"],"keys, not Bezier:",s["not_bezier"]); legs8.report(t.name,r); balance8.report(t.name,r); dance8.report(t.name,r); stiff8.report(t.name,r)
    if dag:
        C=[]; T=[]
        for f in range(len(r)):
            P=V.frames_of(r[f]); M,h=V.blade_in_hand(P,b[f]); C.append((f,X.deep(P,X.seg(h+M@np.array((0,.45,0)),h+M@np.array((0,3.1,0))),0.,("rarm",)))); T.append(h+M@np.array((0,3.1,0)))
        print("through him:",X.spans(C)); print("point at the contact: right %.2f, ahead %.2f, up %.2f"%(T[18][0],-T[18][2],T[18][1]))
    dr=[]
    for c in cams:
        l=[]
        for n,f in poses:
            f=min(f,len(r)-1); P=V.frames_of(r[f]); ex=[]
            if dag: M,h=V.blade_in_hand(P,b[f]); ex=[U.tri(h-M[:,1]*.6,h+M[:,1]*.5,.13,(150,40,56)),U.tri(h+M[:,1]*.4,h+M[:,1]*.55,.3,(60,56,66)),U.tri(h+M[:,1]*.5,h+M[:,1]*3.1,.2,(208,212,228))]
            if foe: ex+=[(V.box((2,2,1),np.eye(3),(0,3,-4.0)),(120,130,160)),(V.box((1,2,1),np.eye(3),(1.5,3,-4.0)),(110,120,150)),(V.box((1,2,1),np.eye(3),(-1.5,3,-4.0)),(110,120,150)),(V.box((1,2,1),np.eye(3),(.5,1,-4.0)),(90,100,130)),(V.box((1,2,1),np.eye(3),(-.5,1,-4.0)),(90,100,130)),(V.lathe([(0,-.61),(.42,-.61),(.60,-.48),(.60,.48),(.42,.61),(0,.61)],np.eye(3),(0,4.61,-4.0)),(170,180,205))]
            _,L=V.scene(r[f],"kuro",ex); l.append(V.render(L,c,230,230,"%s %d"%(n,f)))
        dr.append(l)
    V.sheet(dr,"/tmp/w/%s.jpg"%t.name,cols=11)
