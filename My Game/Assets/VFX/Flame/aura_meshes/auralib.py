"""Toolkit for the aura meshes: solid forms (SDF, lathe, prism, tube), cel bands baked per face, ink outlines as inverted hulls.
Objects face -z (Roblox forward), y up. Colours are given as they should LOOK in the game; neon() turns them into the input."""
import numpy as np, math, json, os, cv2
from scipy.spatial import ConvexHull
from skimage.measure import marching_cubes
from firelib import glb, normals, simplify, render, save
from strand import frames, nrm, TAU
D=[0,6,10,16,24,58,96,136,170,206,240,250,255]; V=[12,30,34,46,56,70,82,94,104,118,128,150,210]
def neon(c): return np.interp(np.asarray(c,float),D,V)
INK=(14,10,20); WHITE=(255,255,255)
def lerp(a,b,t): return tuple(np.asarray(a,float)*(1-t)+np.asarray(b,float)*t)
def R(c,hi=.5,sh=(20,10,40),a=.68,b=.36,top=WHITE): return [lerp(c,sh,a),lerp(c,sh,b),tuple(c),lerp(c,top,hi)]
def rot(x=0,y=0,z=0):
    x,y,z=np.radians([x,y,z]); cx,sx,cy,sy,cz,sz=np.cos(x),np.sin(x),np.cos(y),np.sin(y),np.cos(z),np.sin(z)
    return np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])@np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
def tf(g,t=(0,0,0),r=(0,0,0),s=1.):
    p,f=g; s=np.broadcast_to(np.asarray(s,float),(3,)); q=(p*s)@rot(*r).T+np.asarray(t,float); return q,(f[:,::-1] if np.prod(s)<0 else f)
def orient(p,f):
    c=p.mean(0); a,b,d=p[f[:,0]]-c,p[f[:,1]]-c,p[f[:,2]]-c
    return (p,f[:,::-1].copy()) if np.einsum("ij,ij->",a,np.cross(b,d))<0 else (p,f)
def cat(*gs):
    P=[];F=[];n=0
    for p,f in gs: P.append(p); F.append(f+n); n+=len(p)
    return np.vstack(P),np.vstack(F)
def box(w,h,d,c=(0,0,0)):
    p=np.array([[x,y,z] for x in (-1,1) for y in (-1,1) for z in (-1,1)],float)*np.array([w,h,d])/2+np.array(c); return hull_of(p)
def hull_of(p):
    h=ConvexHull(p); f=h.simplices.copy(); c=p[h.vertices].mean(0)
    for i,t in enumerate(f):
        a,b,d=p[t]
        if np.cross(b-a,d-a).dot(a-c)<0: f[i]=t[::-1]
    u,inv=np.unique(f,return_inverse=True); return p[u],inv.reshape(-1,3)
def earclip(P):
    P=np.asarray(P,float); n=len(P); X=np.roll(P,-1,0); A=(P[:,0]*X[:,1]-X[:,0]*P[:,1]).sum(); idx=list(range(n)) if A>0 else list(range(n))[::-1]; T=[]
    cr=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    while len(idx)>3:
        m=len(idx); best=None
        for k in range(m):
            a,b,c=idx[k-1],idx[k],idx[(k+1)%m]
            if cr(P[a],P[b],P[c])<=1e-12: continue
            if any(j not in (a,b,c) and cr(P[a],P[b],P[j])>=-1e-12 and cr(P[b],P[c],P[j])>=-1e-12 and cr(P[c],P[a],P[j])>=-1e-12 for j in idx): continue
            best=k; break
        k=best if best is not None else 0; T.append((idx[k-1],idx[k],idx[(k+1)%m])); idx.pop(k)
    T.append(tuple(idx)); return np.array(T)
def prism(poly,d,z=0.):
    """2D outline (x,y) extruded along z"""
    P=np.asarray(poly,float); n=len(P); X=np.roll(P,-1,0); P=P if (P[:,0]*X[:,1]-X[:,0]*P[:,1]).sum()>0 else P[::-1]; T=earclip(P); p=np.vstack([np.column_stack([P,np.full(n,z+d/2)]),np.column_stack([P,np.full(n,z-d/2)])])
    i=np.arange(n); j=(i+1)%n; side=np.vstack([np.stack([i,i+n,j+n],-1),np.stack([i,j+n,j],-1)]); return orient(p,np.vstack([T,T[:,::-1]+n,side]))
def sheet(poly,y=0.,plane="xz"):
    """flat, seen from both sides"""
    P=np.asarray(poly,float); T=earclip(P); n=len(P)
    p=np.column_stack([P[:,0],np.full(n,y),P[:,1]]) if plane=="xz" else np.column_stack([P[:,0],P[:,1],np.full(n,y)]); return p,np.vstack([T,T[:,::-1]])
def annulus(r0,r1,n=48,y=0.,a0=0.,a1=TAU,plane="xz"):
    full=abs(a1-a0-TAU)<1e-6; k=n+1; a=np.linspace(a0,a1,k); r0=np.broadcast_to(r0,(k,)); r1=np.broadcast_to(r1,(k,)); c,s=np.cos(a),np.sin(a)
    q=np.empty((2*k,2)); q[0::2]=np.stack([r0*c,r0*s],-1); q[1::2]=np.stack([r1*c,r1*s],-1); i=np.arange(n)*2; f=np.vstack([np.stack([i,i+1,i+3],-1),np.stack([i,i+3,i+2],-1)])
    p=np.column_stack([q[:,0],np.full(2*k,y),q[:,1]]) if plane=="xz" else np.column_stack([q[:,0],q[:,1],np.full(2*k,y)]); return p,np.vstack([f,f[:,::-1]])
def lathe(prof,n=16):
    prof=np.asarray(prof,float); m=len(prof); a=np.arange(n)/n*TAU; p=np.stack([np.outer(prof[:,0],np.cos(a)),np.repeat(prof[:,1:2],n,1),np.outer(prof[:,0],np.sin(a))],-1).reshape(-1,3)
    I=np.arange(n*m).reshape(m,n); A=I[:-1];B=I[1:];A2=np.roll(A,-1,1);B2=np.roll(B,-1,1); f=np.vstack([np.stack([A,B,B2],-1).reshape(-1,3),np.stack([A,B2,A2],-1).reshape(-1,3)])
    e1=p[f[:,1]]-p[f[:,0]]; e2=p[f[:,2]]-p[f[:,0]]; f=f[np.linalg.norm(np.cross(e1,e2),axis=1)>1e-9]; key=np.round(p,6); u,inv=np.unique(key,axis=0,return_inverse=True); return orient(u,inv.ravel()[f])
def tube(P,r,n=6,closed=False,up=None,flat=1.):
    P=np.asarray(P,float); m=len(P); r=np.broadcast_to(np.asarray(r,float),(m,))
    if closed or up is not None:
        T=nrm(np.roll(P,-1,0)-np.roll(P,1,0)) if closed else nrm(np.gradient(P,axis=0)); u=np.asarray(up if up is not None else (0,1,0),float); N=nrm(u-T*(T@u)[:,None]); B=np.cross(T,N)
    else: T,N,B=frames(P,(1,0,.01))
    a=np.arange(n)/n*TAU; q=P[:,None]+(r[:,None]*np.cos(a))[...,None]*N[:,None]+(r[:,None]*np.sin(a)*flat)[...,None]*B[:,None]; p=q.reshape(-1,3); I=np.arange(m*n).reshape(m,n)
    A=I if closed else I[:-1]; Bn=np.roll(I,-1,0) if closed else I[1:]; A2=np.roll(A,-1,1);B2=np.roll(Bn,-1,1); f=[np.stack([A,Bn,B2],-1).reshape(-1,3),np.stack([A,B2,A2],-1).reshape(-1,3)]
    if not closed:
        p=np.vstack([p,P[0],P[-1]]); k=np.arange(n);k2=(k+1)%n; f+=[np.stack([np.full(n,m*n),k,k2],-1),np.stack([np.full(n,m*n+1),(m-1)*n+k2,(m-1)*n+k],-1)]
    f=np.vstack(f)
    if closed: # outward test against the centreline
        t=p[f[0]]; c=P[0]; 
        if np.cross(t[1]-t[0],t[2]-t[0]).dot(t.mean(0)-(P[0]+P[1])/2)<0: f=f[:,::-1]
        return p,f.copy()
    t=p[f[:2*n*(m-1)]]; mid=np.repeat((P[:-1]+P[1:])/2,n,0); mid=np.vstack([mid,mid]); s=np.einsum("ij,ij->i",np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),t.mean(1)-mid).sum(); return (p,f[:,::-1].copy()) if s<0 else (p,f)
def ring(Rr,r,n=36,m=6,axis="y"):
    a=np.arange(n)/n*TAU; z=np.zeros(n); P=dict(y=np.stack([np.cos(a),z,np.sin(a)],-1),z=np.stack([np.cos(a),np.sin(a),z],-1),x=np.stack([z,np.cos(a),np.sin(a)],-1))[axis]*Rr; return tube(P,r,m,True,dict(y=(0,1,0),z=(0,0,1),x=(1,0,0))[axis])
def ball(r=1.,n=12,c=(0,0,0),s=(1,1,1)):
    a=np.linspace(-np.pi/2,np.pi/2,max(5,n//2+1)); g=lathe(np.stack([np.cos(a)*r,np.sin(a)*r],-1),n); return tf(g,c,(0,0,0),s)
def cone(r,h,n=8,c=(0,0,0),r3=(0,0,0)): return tf(lathe([(0,0),(r,0),(0,h)],n),c,r3)
def ribbon(P,wdir,w,both=True):
    P=np.asarray(P,float); n=len(P); wd=np.broadcast_to(wdir,P.shape); w=np.broadcast_to(w,(n,)); p=np.empty((2*n,3)); p[0::2]=P-wd*w[:,None]; p[1::2]=P+wd*w[:,None]; i=np.arange(n-1)*2
    f=np.concatenate([np.stack([i,i+1,i+3],-1),np.stack([i,i+3,i+2],-1)]); return p,(np.vstack([f,f[:,::-1]]) if both else f)
def lens(n,w,e=.8,peak=.5):
    x=np.linspace(0,1,n); q=np.where(x<peak,x/peak,(1-x)/(1-peak)); return np.clip(np.sin(q*np.pi/2),0,1)**e*w+w*.01
# ---- distance fields
def _r(P,c,Q): q=P-np.asarray(c,float); return q if Q is None else q@Q
def sph(P,c,r): return np.linalg.norm(P-np.asarray(c,float),axis=-1)-r
def ell(P,c,r,Q=None):
    q=_r(P,c,Q); r=np.asarray(r,float); a=np.linalg.norm(q/r,axis=-1); b=np.linalg.norm(q/(r*r),axis=-1); return a*(a-1)/np.maximum(b,1e-6)
def cap(P,a,b,ra,rb=None):
    a,b=np.asarray(a,float),np.asarray(b,float); ab=b-a; t=np.clip(((P-a)@ab)/max(ab@ab,1e-9),0,1); r=ra+((ra if rb is None else rb)-ra)*t; return np.linalg.norm(P-a-t[...,None]*ab,axis=-1)-r
def bx(P,c,h,r=0.,Q=None):
    q=np.abs(_r(P,c,Q))-(np.asarray(h,float)-r); return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def U(*a): return np.minimum.reduce(a)
def SU(k,*a):
    d=a[0]
    for b in a[1:]: h=np.clip(.5+.5*(b-d)/k,0,1); d=b*(1-h)+d*h-k*h*(1-h)
    return d
def cut(a,*b):
    for x in b: a=np.maximum(a,-x)
    return a
def sdf(fn,lo,hi,h=.035,target=1200):
    lo,hi=np.asarray(lo,float),np.asarray(hi,float); n=np.ceil((hi-lo)/h).astype(int)+1; ax=[lo[i]+np.arange(n[i])*h for i in range(3)]
    P=np.stack(np.meshgrid(*ax,indexing="ij"),-1).reshape(-1,3); v=fn(P).reshape(n); v[0]=v[-1]=9; v[:,0]=v[:,-1]=9; v[:,:,0]=v[:,:,-1]=9
    p,f,_,_=marching_cubes(v,0.,allow_degenerate=False); p,f=orient(p*h+lo,f.astype(np.int32)); K=40.; p,f=simplify((p*K).astype(np.float32),f.astype(np.int32),target); return p.astype(float)/K,f.astype(int)
class Art:
    def __init__(s): s.P=[];s.F=[];s.C=[];s.n=0
    def raw(s,g,c):
        p,f=g; c=np.asarray(c,float); c=np.tile(c,(len(f),1)) if c.ndim==1 else c
        s.P.append(p[f].reshape(-1,3)); s.F.append(np.arange(len(f)*3).reshape(-1,3)+s.n); s.C.append(np.repeat(c,3,0)); s.n+=len(f)*3; return s
    def solid(s,g,ramp,ink=INK,w=.03,paint=None,L=(-.45,.75,-.5),cuts=(-.3,.3,.8)):
        p,f=g; n=nrm(np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]])); k=np.digitize(n@nrm(np.array(L,float)),cuts); c=np.asarray(ramp,float)[k]
        if paint is not None: c=paint(p[f].mean(1),n,k,c.copy())
        s.raw((p,f),c)
        if ink is not None and w>0: s.raw((p+vn(p,f)*w,f[:,::-1]),ink)
        return s
    def get(s,neonize=True):
        p,f,c=np.vstack(s.P),np.vstack(s.F),np.vstack(s.C); key=np.round(np.hstack([p*4000,c*4])).astype(np.int64); u,i,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); f=inv.ravel()[f]; p=p[i]; c=c[i]
        a=np.linalg.norm(np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]),axis=1); f=f[a>1e-9]; return p,f,(neon(c) if neonize else c)/255.
    def tris(s): return sum(len(x) for x in s.F)
def vn(p,f):
    # angle-free, position-welded normals, so hard edges still give one clean outline
    key=np.round(p,5); u,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel(); n=np.zeros_like(u); c=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]); c=nrm(c)
    for i in range(3): np.add.at(n,inv[f[:,i]],c)
    return nrm(n)[inv]
def look(a,W=250,H=250,yaw=2.75,pitch=.18,bg=(58,60,72),fit=.84,label=None):
    p=np.vstack(a.P); f=np.vstack(a.F); c=np.clip(np.vstack(a.C)[f[:,0]],0,255).astype(int); key,inv=np.unique(c,axis=0,return_inverse=True); inv=inv.ravel()
    cy,sy=math.cos(yaw),math.sin(yaw); cp,sp=math.cos(pitch),math.sin(pitch); Q=np.array([[1,0,0],[0,cp,-sp],[0,sp,cp]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]]); q=p@Q.T; lo,hi=q.min(0),q.max(0); ctr=Q.T@((lo+hi)/2); sc=fit*min(W/max(hi[0]-lo[0],1e-3),H/max(hi[1]-lo[1],1e-3))
    im=render([(p.astype(np.float32),f[inv==i].astype(np.int32),tuple(int(x) for x in key[i]),False) for i in range(len(key))],W=W,H=H,scale=sc,yaw=yaw,pitch=pitch,center=ctr,bg=bg,glow=False)
    if label: cv2.putText(im,label,(5,14),cv2.FONT_HERSHEY_SIMPLEX,.42,(235,235,235),1,cv2.LINE_AA)
    return im
def board(items,path,cols=8,W=230,H=230,**k):
    ims=[look(a,W,H,label="%s %d"%(n,a.tris()),**k) for n,a in items]; bl=np.full((H,W,3),58,np.uint8)
    while len(ims)%cols: ims.append(bl)
    save(path,np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]))
