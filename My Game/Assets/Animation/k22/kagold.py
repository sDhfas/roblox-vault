import sys, os; sys.path[:0]=["/home/claude/k22","/home/claude/anim10"]; os.chdir("/home/claude/anim10")
import bpy, r6lib as A, view as V, numpy as np
names=sys.argv[2].split(","); cams=sys.argv[3].split(","); n=int(sys.argv[4]) if len(sys.argv)>4 else 9
out=[]
for nm in names:
    name,rows,info=A.load("clips/%s.blend"%nm); q=list(bpy.context.scene.get("blade",[])); BL=[q[i:i+3] for i in range(0,len(q),3)] or None
    fr=[int(round(x)) for x in np.linspace(0,len(rows)-1,n)]
    for c in cams: out.append([V.kag(rows[f],BL[f] if BL else None,True,c,210,210,"%s %d"%(nm,f)) for f in fr])
V.sheet(out,sys.argv[1],cols=n)
