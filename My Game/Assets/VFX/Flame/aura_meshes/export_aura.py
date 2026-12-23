import json,os,sys,numpy as np
from auralib import *
import art1,art2,art3
OUT="/mnt/user-data/outputs/aura"; os.makedirs(OUT,exist_ok=True)
REF=(np.array([[0,0,0],[10,0,0],[10,1,0],[0,1,0],[0,0,3],[10,0,3],[10,1,3],[0,1,3]],float),np.array([[0,2,1],[0,3,2],[4,5,6],[4,6,7],[0,1,5],[0,5,4],[3,6,2],[3,7,6],[1,2,6],[1,6,5],[0,7,3],[0,4,7]]))
groups=[("AuraFx1",art1.S1),("AuraFx2",art1.S2),("AuraFx3",art2.S3),("AuraFx4",{k:v for i,(k,v) in enumerate(art2.S4.items()) if i<27}),("AuraFx5",{**{k:v for i,(k,v) in enumerate(art2.S4.items()) if i>=27},**art3.S5})]
man={}; tot=0
for g,S in groups:
    ms=[dict(name="REF",p=REF[0],f=REF[1],color=np.ones((8,3)))]; t=0
    for n,fn in S.items():
        p,f,c=fn().get(); ms.append(dict(name=n,p=p,f=f,color=c)); t+=len(f); man[n]=dict(c=((p.min(0)+p.max(0))/2).round(4).tolist(),s=(p.max(0)-p.min(0)).round(4).tolist(),t=len(f),g=g)
    glb("%s/%s.glb"%(OUT,g),ms); tot+=t; print(g,len(S),"meshes",t,"tris",os.path.getsize("%s/%s.glb"%(OUT,g))//1024,"KB, biggest",max((man[n]["t"],n) for n in S))
json.dump(man,open("manifest_aura.json","w")); print(len(man),"meshes",tot,"tris")
lua="{"+",".join('%s={c={%g,%g,%g},s={%g,%g,%g}}'%((n,)+tuple(v["c"])+tuple(v["s"])) for n,v in man.items())+"}"; open("manifest.lua","w").write(lua); print(len(lua))
