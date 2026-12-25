"""clash.py: how deep a rod (list of points with a radius) is inside the parts of a body in one row. deep(P, pts, skip) -> {part: depth}"""
import numpy as np
H={"torso":(1,1,.5),"rarm":(.5,1,.5),"larm":(.5,1,.5),"rleg":(.5,1,.5),"lleg":(.5,1,.5)}
def deep(P,pts,rad=0.,skip=()):
    pts=np.asarray(pts,float); out={}
    for k,(M,c) in P.items():
        if k in skip: continue
        q=(pts-c)@M          # into the frame of the part
        if k=="head": d=np.minimum(.60-np.hypot(q[:,0],q[:,2]),.60-np.abs(q[:,1]))
        else: d=(np.array(H[k])-np.abs(q)).min(1)
        d=d+rad; m=d.max()
        if m>0: out[k]=(float(m),int(d.argmax()))
    return out
def seg(a,b,n=14): u=np.linspace(0,1,n)[:,None]; return np.asarray(a)*(1-u)+np.asarray(b)*u
def spans(L,least=.05):          # [(frame, {part: (depth, i)})] -> text
    by={}
    for f,d in L:
        for k,(m,i) in d.items():
            if m>=least: by.setdefault(k,[]).append((f,m))
    t=[]
    for k,v in by.items():
        s=[v[0]]; g=[]
        for a in v[1:]:
            if a[0]-s[-1][0]<=1: s.append(a)
            else: g.append(s); s=[a]
        g.append(s); t.append(k+" "+" ".join("%d-%d(%.2f)"%(x[0][0],x[-1][0],max(m for _,m in x)) for x in g))
    return " | ".join(t) or "none"
