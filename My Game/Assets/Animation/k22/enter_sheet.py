
import sys; sys.path[:0]=["/home/claude/k22","/home/claude/kuro","/home/claude/anim10"]
import sword10 as W, view as V, numpy as np, kag20 as K, bpy
t=K.show(); sh=dict(K.SHIFT["KagShow"]); r,b=W.rows(t[0]); poses=t[5]
if len(sys.argv)>2: a,z,s=map(int,sys.argv[2].split("-")); poses=[(str(f),f) for f in range(a,z+1,s)]
cams=sys.argv[3].split(",") if len(sys.argv)>3 else ["front","bk","near"]; dr=[]
for c in cams:
    l=[]
    for n,f in poses:
        P=V.frames_of(r[f]); M,h=V.fist(P,"larm"); hd=(P["torso"][0],h+np.array((0,-.96,0))) if f<56 else None
        l.append(V.kag(r[f],b[f],f>=86,c,250,250,"%s %d"%(n,f),head=hd,down=sh.get(f,0.)))
    dr.append(l)
V.sheet(dr,sys.argv[1],cols=11)
