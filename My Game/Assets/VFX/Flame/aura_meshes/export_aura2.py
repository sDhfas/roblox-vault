"""Second set: the body shells of art4.py -> AuraFx6.glb and AuraFx7.glb, plus manifest_aura2.json (centre and size of every mesh, needed to place them)"""
import json,os,numpy as np
from auralib import *
import art4
from export_aura_ref import REF
OUT="/mnt/user-data/outputs/aura"; os.makedirs(OUT,exist_ok=True)
A1=("Flare","Curl","Blaze","Shade","Chunk"); B=lambda k:k.split("_")[0]
# AuraFx8 = redrawn after the first look in the game: the smoke, and the twin of Boogie Woogie
groups=[("AuraFx6",{k:v for k,v in art4.S6.items() if B(k) in A1 and B(k)!="Shade"}),("AuraFx7",{k:v for k,v in art4.S6.items() if B(k) not in A1 and k!="Twin"}),("AuraFx8",{k:v for k,v in art4.S6.items() if B(k) in ("Shade","Twin")})]
import sys
if len(sys.argv)>1: groups=[g for g in groups if g[0] in sys.argv[1:]]
man={}; tot=0
for g,S in groups:
    ms=[dict(name="REF",p=REF[0],f=REF[1],color=np.ones((8,3)))]; t=0
    for n,fn in S.items():
        p,f,c=fn().get(); ms.append(dict(name=n,p=p,f=f,color=c)); t+=len(f); man[n]=dict(c=((p.min(0)+p.max(0))/2).round(4).tolist(),s=(p.max(0)-p.min(0)).round(4).tolist(),t=len(f),g=g)
    glb("%s/%s.glb"%(OUT,g),ms); tot+=t; print(g,len(S),"meshes",t,"tris",os.path.getsize("%s/%s.glb"%(OUT,g))//1024,"KB, biggest",max((man[n]["t"],n) for n in S))
json.dump(man,open("manifest_aura2.json","w")); print(len(man),"meshes",tot,"tris")
lua="{"+",".join('%s={c={%g,%g,%g},s={%g,%g,%g}}'%((n,)+tuple(v["c"])+tuple(v["s"])) for n,v in man.items())+"}"; open("manifest2.lua","w").write(lua); print(len(lua)); print("bough tips",getattr(art4.Bough,"tips",np.zeros(0)).round(2).tolist())
