# fuga_orb_export.py -- writes FugaOrb.glb (Orb 8, Bolt 6, Swirl 6 drawings + the REF box) and fuga_orb.json (centre / size of every drawing). NE, pack and REF
# are the ones from export_all.py, so the colours come out the same in Neon.
import json, os, strand, fuga_orb; from strand import *; from firelib import *
src=open("export_all.py").read(); ns={}
exec("import numpy as np, json, math, sys\nimport strand; from strand import *; from firelib import *\n"+src[src.index("NE=dict"):src.index("def simshells")],ns); exec("import numpy as np\n"+src[src.index("REF=("):src.index("sets={}")],ns); build,REF=ns["build"],ns["REF"]
L=[("Orb_%d"%(i+1),*build(lambda:fuga_orb.orb(i/8))) for i in range(8)]+[("Bolt_%d"%(i+1),*build(lambda:fuga_orb.bolt(i/6),True)) for i in range(6)]+[("Swirl_%d"%(i+1),*build(lambda:fuga_orb.swirl(i/6))) for i in range(6)]
ms=[dict(name="REF",p=REF[0],f=REF[1],color=np.ones((8,3)))]; man={}
for n,p,f,c in L: ms.append(dict(name=n,p=p,f=f,color=c)); man[n]=dict(c=((p.min(0)+p.max(0))/2).round(4).tolist(),s=(p.max(0)-p.min(0)).round(4).tolist(),t=len(f))
glb("FugaOrb.glb",ms); json.dump(man,open("fuga_orb.json","w")); print(os.path.getsize("FugaOrb.glb")//1024,"KB",{k:v["t"] for k,v in man.items()})
print("local M={"+",".join('%s={%s}'%(k,",".join(map(str,v["c"]+v["s"]))) for k,v in man.items())+"}")
