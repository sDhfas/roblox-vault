import numpy as np, json, math, sys
import strand; from strand import *; from firelib import *
import a_hand,a_arrow,a_rest,a_column,a_burst,a_wcs
NE=dict(deep=(92,56,30),red=(114,60,30),ember=(131,75,34),orange=(143,88,40),amber=(150,100,60),gold=(175,114,76),cream=(225,128,100),white=(255,150,118),mag=(139,84,150),mint=(87,138,112),
 k_ink=(24,22,26),k_dark=(70,69,73),k_grey=(94,93,97),k_pale=(118,118,124),k_white=(255,255,255),k_red=(104,44,46),k_blood=(82,20,30))
def pack(m,rot=False):
    p,f,c=m.get(); q=p.copy()
    if rot: q=np.stack([p[:,2],p[:,1],-p[:,0]],-1)       # +x forward -> Roblox -z
    return q,f
def build(fn,rot=False):
    """run a generator twice: once for shape, once with calibrated colours"""
    a=fn(); p,f=pack(a,rot); old=dict(strand.C); strand.C.update(NE); b=fn(); strand.C.clear(); strand.C.update(old); c=b.get()[2]/255.
    # drop degenerate triangles, weld nothing (flat colours)
    e1=p[f[:,1]]-p[f[:,0]]; e2=p[f[:,2]]-p[f[:,0]]; ar=np.linalg.norm(np.cross(e1,e2),axis=1); f=f[ar>1e-7]; u,inv=np.unique(f,return_inverse=True); return p[u],inv.reshape(-1,3),c[u]
def simshells(vol,isos,cols,tg,ds,scale,center,smooth=.8):
    ps=[];fs=[];cs=[];o=0
    for j,(iso,c) in enumerate(zip(isos,cols)):
        p,f=shell(vol,iso,ds=ds,smooth=smooth); p,f=drop_small(p,f,24); 
        if len(f)==0: continue
        p,f=simplify(p,f,tg[j]); f=f[:,::-1] if j<len(isos)-1 else f; ps.append((p-center)*scale); fs.append(f+o); cs.append(np.tile(np.array(c)/255.,(len(p),1))); o+=len(p)
    return np.vstack(ps),np.vstack(fs),np.vstack(cs)
REF=(np.array([[0,0,0],[10,0,0],[10,1,0],[0,1,0],[0,0,3],[10,0,3],[10,1,3],[0,1,3]],float),np.array([[0,2,1],[0,3,2],[4,5,6],[4,6,7],[0,1,5],[0,5,4],[3,6,2],[3,7,6],[1,2,6],[1,6,5],[0,7,3],[0,4,7]]))
sets={}
def add(s,name,g): sets.setdefault(s,[]).append((name,*g))
N=lambda k,n:k/n
for i in range(8): add("FugaFire1","Hand_%d"%(i+1),build(lambda:a_hand.hand(i/8)))
for i in range(6): add("FugaFire1","Braid_%d"%(i+1),build(lambda:a_rest.braid(i/6)))
for i in range(8): add("FugaFire1","Ground_%d"%(i+1),build(lambda:a_rest.ground(i/8)))
for i in range(6): add("FugaFire2","Arrow_%d"%(i+1),build(lambda:a_arrow.arrow(i/6),True))
for i in range(6): add("FugaFire2","Stream_%d"%(i+1),build(lambda:a_rest.stream(i/6),True))
for i,e in enumerate((.06,.14,.23,.34,.46,.59,.73,.87)): add("FugaFire2","Burst_%d"%(i+1),build(lambda:a_burst.burst(e,77,26,.5))); add("FugaFire2","BurstB_%d"%(i+1),build(lambda:a_burst.burst(e,71,24,.1)))
for i in range(6): add("FugaFire3","Column_%d"%(i+1),build(lambda:a_column.column(i/6)))
for i in range(3): add("FugaFire3","ColumnTop_%d"%(i+1),build(lambda:a_column.coltop(i/3)))
for i in range(6): add("FugaFire3","Blaze_%d"%(i+1),build(lambda:a_column.blaze(i/6)))
W="SukunaFx1"
for i in range(3): add(W,"Wind_%d"%(i+1),build(lambda:a_wcs.windring(3+i)))
for i in range(5): add(W,"Spire_%d"%(i+1),build(lambda:a_wcs.spire(1+i)))
add(W,"Star_1",build(lambda:a_wcs.star())); add(W,"Star_2",build(lambda:a_wcs.star(.5,.2,((0,1.),(1,.8),(2,1.),(3,.8)))))
for i in range(2): add(W,"Shard_%d"%(i+1),build(lambda:a_wcs.shard(2+i))); add(W,"Blade_%d"%(i+1),build(lambda:a_wcs.blade(1+i))); add(W,"Rift_%d"%(i+1),build(lambda:a_wcs.rift(1+i)))
for i in range(3): add(W,"Slash_%d"%(i+1),build(lambda:a_wcs.slashmark(1+i)))
add(W,"Dots_1",build(lambda:a_wcs.halftone()))
sm=np.load("smoke.npy").astype(np.float32); SC=[(30,26,29),(58,52,55),(88,80,83),(126,118,120)]
for i in range(8): add(W,"Smoke_%d"%(i+1),simshells(sm[i],(.07,.2,.42,.7),SC,(1500,1100,800,500),.62,1/22.,np.array([42,1.,42])))
man={}
for s,L in sets.items():
    ms=[dict(name="REF",p=REF[0],f=REF[1],color=np.ones((8,3)))]; t=0
    for n,p,f,c in L: ms.append(dict(name=n,p=p,f=f,color=c)); t+=len(f); man[n]=dict(c=((p.min(0)+p.max(0))/2).round(4).tolist(),s=(p.max(0)-p.min(0)).round(4).tolist(),t=len(f),set=s)
    glb("/mnt/user-data/outputs/fire/%s.glb"%s,ms); print(s,len(L),"meshes",t,"tris",os.path.getsize("/mnt/user-data/outputs/fire/%s.glb"%s)//1024,"KB")
json.dump(man,open("manifest.json","w")); print({k:max(v["t"] for n,v in man.items() if n.startswith(k+"_")) for k in sorted({n.split("_")[0] for n in man})})
