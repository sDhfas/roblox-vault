from auralib import *
import art1,art2,art3
A1={**art1.S1,**art1.S2,**art2.S3,**art2.S4}
def merge(*items):
    a=Art()
    for art,t,r,s in items:
        for P,F,C in zip(art.P,art.F,art.C): q=(P*np.broadcast_to(np.asarray(s,float),(3,)))@rot(*r).T+np.asarray(t,float); a.P.append(q); a.F.append(F-F.min()+a.n); a.C.append(C); a.n+=len(P)
    return a
Z0=(0,0,0)
def flat_art(polys): 
    a=Art()
    for i,(p,c) in enumerate(polys): a.raw(sheet(p,.02*i,"xy"),c)
    return a
def circ(r,n=26,c=(0,0),e=1.): t=np.arange(n)/n*TAU; return [(c[0]+r*math.cos(x),c[1]+r*e*math.sin(x)) for x in t]
def domain():
    L=[]; 
    for r,c in ((1.,INK),(.95,(206,240,255)),(.74,INK),(.7,(20,40,70)),(.62,(96,170,226)),(.5,(16,30,56))): L.append((circ(r,e=.52,c=(0,-.45)),c))
    for x,h in ((-.82,.9),(-.42,1.35),(0,1.6),(.42,1.35),(.82,.9)): L.append(([(x-.055,-.45),(x+.055,-.45),(x+.055,-.45+h),(x-.055,-.45+h)],(230,248,255)))
    return flat_art(L)
def ratio():
    L=[([(-1.06,-.2),(1.06,-.2),(1.06,.2),(-1.06,.2)],INK)]
    for i in range(10): x=-1+.2*i; L.append(([(x+.015,-.12),(x+.185,-.12),(x+.185,.12),(x+.015,.12)],(255,206,60) if i<7 else (70,220,214)))
    L+=[([(.3,-.75),(.5,-.75),(.5,.75),(.3,.75)],INK),([(.345,-.7),(.455,-.7),(.455,.7),(.345,.7)],(255,255,255)),([(.12,.98),(.68,.98),(.4,.55)],INK),([(.2,.94),(.6,.94),(.4,.64)],(255,60,60)),([(.12,-.98),(.68,-.98),(.4,-.55)],INK),([(.2,-.94),(.6,-.94),(.4,-.64)],(255,60,60))]
    return flat_art(L)
def bolt():
    P=[(.2,1.05),(-.62,-.02),(-.12,-.02),(-.42,-1.05),(.62,.22),(.12,.22),(.62,1.05)]; c=np.mean(P,0)
    def off(k):
        q=np.array(P); X=np.roll(q,-1,0); Y=np.roll(q,1,0); A=(q[:,0]*X[:,1]-X[:,0]*q[:,1]).sum(); e1=nrm(q-Y); e2=nrm(X-q); n1=np.stack([e1[:,1],-e1[:,0]],-1); n2=np.stack([e2[:,1],-e2[:,0]],-1); n=nrm(n1+n2); return [tuple(v) for v in q+n*k*np.sign(A)/np.maximum(np.einsum("ij,ij->i",n,n1),.35)[:,None]]
    L=[(off(.17),(255,34,44)),(off(.05),(255,226,220)),(off(-.03),(10,2,12))]
    for x,y,k in ((-.78,.62,.12),(.86,-.42,.12),(-.8,-.6,.09),(.95,.75,.09)): L.append(([(x-k,y-k),(x+k,y-k),(x+k,y+k),(x-k,y+k)],(255,34,44)))
    return flat_art(L)
def hand():
    a=A1["LHandR_1"](); b=Art()
    for P,F,C in zip(a.P,a.F,a.C):
        T=P.reshape(-1,3,3); m=T.mean(1)[:,1]>-.62; T=T[m]*np.array([1.15,.92,1.]); 
        if len(T): b.raw((T.reshape(-1,3),np.arange(len(T)*3).reshape(-1,3)),C.reshape(-1,3,3)[m][:,0])
    return b
F=math.pi # front view
SPEC=dict(Construction=(lambda:merge((A1["Cyl"](),(0,0,.4),Z0,(1.,1.,.2)),(A1["Round"](),(.05,-.05,-.5),(0,0,0),1.25)),F-.5,.35),StoneFists=(A1["FistR"],F-.45,.2),HeavenlyRestriction=(lambda:merge((A1["Katana"](),Z0,(0,0,40),(2.1,1,1.6))),F,.0),Frames=(A1["Frame"],F-.3,.12),TenShadows=(A1["DogB"],F-.75,.1),
 BlackBird=(A1["Crow_1"],F-.35,.1),SimpleDomain=(domain,F*0+0.,0.),Ratio=(ratio,0.,0.),BoogieWoogie=(lambda:merge((A1["PalmL"](),(.62,0,0),(0,0,-12),1.),(A1["PalmR"](),(-.62,0,.2),(0,0,12),1.)),F,.05),BlackFlash=(bolt,0.,0.),
 EmberInsects=(A1["Insect_1"],F-.5,.15),DisasterPlants=(A1["Flower_3"],F-.2,.75),CaptivatingTide=(A1["Fish_1"],F-.95,.12),IronMountain=(A1["Crater"],F-.2,.3),IdleTransfiguration=(hand,F,.05),
 Adaptation=(A1["Wheel"],.2,1.35),Jackpot=(lambda:merge((A1["Seven"](),(-1.15,-.1,.3),(0,180,0),.9),(A1["Seven"](),(0,.1,0),(0,180,0),1.15),(A1["Seven"](),(1.15,-.1,.3),(0,180,0),.9)),F,.05),QueenOfCurses=(A1["WRing"],F-.25,.05),MalevolentShrine=(A1["Shrine"],F-.45,.08),Limitless=(lambda:merge((A1["OrbB_1"](),(.62,.5,0),Z0,.82),(A1["OrbR_1"](),(-.62,-.5,-.4),Z0,.82)),F,.0))
N=20
def pix(a,yaw,pitch,flip=False):
    K=12; im=look(a,N*K,N*K,yaw,pitch,bg=(1,254,3),fit=.98); bg=(im==np.array([1,254,3])).all(-1); out=np.zeros((N,N,4),np.uint8)
    for y in range(N):
        for x in range(N):
            c=im[y*K:y*K+K,x*K:x*K+K].reshape(-1,3); m=~bg[y*K:y*K+K,x*K:x*K+K].reshape(-1)
            if m.mean()<.42: continue
            u,n=np.unique(c[m],axis=0,return_counts=True); dark=(u.sum(1)<130); w=n*np.where(dark,.75,1.); out[y,x,:3]=u[w.argmax()]; out[y,x,3]=255
    return out
def quant(im,k=9):
    m=im[...,3]>0; c=im[m][:,:3].astype(np.float32); u=np.unique(c,axis=0); k=min(k,len(u)); _,l,ce=cv2.kmeans(c,k,None,(3,40,.5),4,cv2.KMEANS_PP_CENTERS); im=im.copy(); im[m,:3]=ce[l.ravel()].round().astype(np.uint8); return im
def rects(im):
    idx=-np.ones((N,N),int); pal=[]; 
    for y in range(N):
        for x in range(N):
            if im[y,x,3]: c=tuple(int(v) for v in im[y,x,:3]); 
            else: continue
            if c not in pal: pal.append(c)
            idx[y,x]=pal.index(c)
    used=np.zeros((N,N),bool); R=[]
    for y in range(N):
        for x in range(N):
            if used[y,x] or idx[y,x]<0: continue
            best=(0,1,1)
            w=1
            while x+w<N and idx[y,x+w]==idx[y,x] and not used[y,x+w]: w+=1
            for ww in range(w,0,-1):
                h=1
                while y+h<N and (idx[y+h,x:x+ww]==idx[y,x]).all() and not used[y+h,x:x+ww].any(): h+=1
                if ww*h>best[0]: best=(ww*h,ww,h)
            _,ww,h=best; used[y:y+h,x:x+ww]=True; R.append((x,y,ww,h,idx[y,x]))
    return pal,R
if __name__=="__main__":
    ch="0123456789abcdefghijklmnopqrstuvwxyz"; rows=[]; lua=[]; tot=0
    for n,(fn,yaw,pitch) in SPEC.items():
        im=quant(pix(fn(),yaw,pitch)); big=cv2.resize(im,(160,160),interpolation=cv2.INTER_NEAREST); bg=np.full((176,176,3),(30,24,38),np.uint8); s=big[...,3:]>0; bg[8:168,8:168]=np.where(s,big[...,:3],bg[8:168,8:168]); cv2.putText(bg,n[:20],(4,172),cv2.FONT_HERSHEY_SIMPLEX,.36,(220,220,220),1); rows.append(bg)
        pal,R=rects(im); tot+=len(R); lua.append('\t%s = { "%s", "%s" },'%(n,"".join("%02X%02X%02X"%c for c in pal),"".join(ch[v] for r in R for v in r)))
    save("out/icons.jpg",np.vstack([np.hstack(rows[i:i+10]) for i in range(0,20,10)])); open("icons.lua","w").write("\n".join(lua)); print("rects",tot,"avg",tot/20,"chars",sum(map(len,lua)))
