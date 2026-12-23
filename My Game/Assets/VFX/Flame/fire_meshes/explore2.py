from firelib import *
import time,sys
def waves(seed,n,k,rate):
    rr=np.random.default_rng(seed); o=[]
    for i in range(n):
        a=rr.uniform(0,2*np.pi); o.append((math.cos(a),math.sin(a),rr.uniform(0,6.28),k*(1+.45*i),rate*(.8+.4*i)*(1 if i%2 else -1)))
    return o
def ev(W,x,z,t):
    o=0.
    for a,b,p,k,w in W: o=o+np.sin((x*a+z*b)*k+t*w+p)
    return o/math.sqrt(len(W)*.5)/1.6
def run(X=56,Y=112,Z=56,R=9.,v0=4.,vn=1.6,buoy=.34,vort=.05,cool=.02,coolp=.5,drag=.004,swirl=0.,pulse=.25,dt=.5,warm=240,n=8,every=6,seed=1,tlo=.3,thi=1.1,ks=.8,ratek=.15,k=.2,rate=.22,ym=8,it=26,sway=0.,edge=2.2):
    s=Sim(X,Y,Z)
    zz,yy,xx=np.meshgrid(np.arange(Z)+.5-Z/2,np.arange(ym)+.5,np.arange(X)+.5-X/2,indexing="ij"); r=np.sqrt(xx**2+zz**2)
    A=[waves(seed*10+i,4,k,rate) for i in range(4)]; S=waves(seed*10+7,5,ks,ratek)
    fr=[]
    for i in range(warm+n*every):
        t=i*dt; n1,n2,n3=[ev(w,xx,zz,t) for w in A[:3]]; st=ev(S,xx,zz,t); pu=1+pulse*math.sin(t*.55)+.5*pulse*math.sin(t*.93+1)
        rad=R*(1+.22*ev(A[3],xx,zz,t)); m=np.clip((rad-r)/edge,0,1)*(yy>1)*.8
        tt=tlo+(thi-tlo)*np.clip(.5+.75*st,0,1)
        s.source(m,tt,vn*n2+sway*math.sin(t*.4),np.maximum(.4,v0*pu+vn*1.3*n1),vn*n3+sway*math.cos(t*.31))
        s.step(dt,buoy=buoy,vort=vort,cool=cool,coolp=coolp,drag=drag,iters=it,swirl=swirl)
        if i>=warm and (i-warm)%every==0: fr.append(s.T())
    return np.array(fr)
ISO=(.09,.19,.32,.52,.74,.93)
def strip(a,isos=ISO,w=230,h=400,sc=3.5,yaw=.4,pitch=.1,ds=.8,smooth=.7,cols=PAL,center=None):
    ims=[]; Z,Y,X=a[0].shape
    for v in a:
        parts=[(*shell(v,iso,ds=ds,smooth=smooth),c,j<len(isos)-1) for j,(iso,c) in enumerate(zip(isos,cols))]
        ims.append(render(parts,W=w,H=h,scale=sc,yaw=yaw,pitch=pitch,center=center or (X/2,Y/2,Z/2)))
    return np.hstack(ims)
if __name__=="__main__":
    V=dict(f=dict(ks=.75,tlo=.15,v0=4,buoy=.3,cool=.018),g=dict(ks=1.1,tlo=.1,v0=5,buoy=.2,cool=.018,vort=.02),h=dict(ks=.55,tlo=.05,thi=1.25,v0=4.5,buoy=.35,cool=.02,vn=2.2,sway=.8))
    rows=[]
    for nme,kw in V.items():
        t0=time.time(); a=run(**kw); np.save("ex_%s.npy"%nme,a.astype(np.float16)); row=strip(a); cv2.putText(row,nme,(8,30),0,1,(255,255,255),2); rows.append(row); print(nme,round(time.time()-t0,1),a.max(),flush=True)
        save("explore2.jpg",np.vstack(rows))
    print("ALLDONE")
