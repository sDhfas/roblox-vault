"""Third set: Rika's ring and its chain (art5.py) -> AuraFx9.glb and manifest_aura3.json"""
import json,os,numpy as np
from auralib import *
import art5
from export_aura_ref import REF
OUT="/mnt/user-data/outputs/aura"; os.makedirs(OUT,exist_ok=True); g="AuraFx9"; man={}
ms=[dict(name="REF",p=REF[0],f=REF[1],color=np.ones((8,3)))]
for n,fn in art5.S7.items():
    p,f,c=fn().get(); ms.append(dict(name=n,p=p,f=f,color=c)); man[n]=dict(c=((p.min(0)+p.max(0))/2).round(4).tolist(),s=(p.max(0)-p.min(0)).round(4).tolist(),t=len(f),g=g)
glb("%s/%s.glb"%(OUT,g),ms); json.dump(man,open("manifest_aura3.json","w")); print(man,os.path.getsize("%s/%s.glb"%(OUT,g)))
