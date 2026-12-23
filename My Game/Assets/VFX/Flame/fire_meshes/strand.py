"""Anime flame geometry. A flame = tongues (curved, tapered bodies); every tongue has an orange body, a cream rim and a red
outline of uneven thickness (inverted hulls) and tapered brush strokes that ride up its surface. Everything is periodic in
t in [0,1), so N frames loop perfectly. y is up, units are studs."""
import numpy as np, math
from firelib import render, save, simplify
TAU=2*np.pi
C=dict(deep=(128,18,6),red=(196,26,6),ember=(226,66,8),orange=(242,112,16),amber=(248,158,36),gold=(252,204,70),cream=(255,244,170),white=(255,252,226),mag=(238,96,250),mint=(110,238,190))
def nrm(a): return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
class Mesh:
    def __init__(s): s.p=[];s.f=[];s.c=[];s.n=0
    def add(s,p,f,col):
        p=np.asarray(p,np.float64); s.p.append(p); s.f.append(np.asarray(f,np.int64)+s.n); s.c.append(np.tile(np.array(col,np.float64),(len(p),1)) if np.ndim(col)==1 else np.asarray(col,np.float64)); s.n+=len(p)
    def get(s): return np.vstack(s.p),np.vstack(s.f),np.vstack(s.c)
    def tris(s): return sum(len(f) for f in s.f)
def frames(P,up0):
    """parallel-transport frames along a polyline"""
    T=nrm(np.gradient(P,axis=0)); N=np.zeros_like(P); v=np.array(up0,float); v=v-T[0]*v.dot(T[0]); N[0]=nrm(v)
    for i in range(1,len(P)):
        v=N[i-1]-T[i]*N[i-1].dot(T[i]); N[i]=nrm(v)
    return T,N,np.cross(T,N)
def grid(nu,ns,flip):
    I=np.arange(nu*ns).reshape(ns,nu); a=I[:-1];b=I[1:]; a2=np.roll(a,-1,1); b2=np.roll(b,-1,1)
    f=np.concatenate([np.stack([a,b2,b],-1).reshape(-1,3),np.stack([a,a2,b2],-1).reshape(-1,3)])
    return f[:,::-1] if flip else f
class Tongue:
    """P: centreline (n,3); a,b: half widths along the two frame axes (n)"""
    def __init__(s,P,a,b,side=(1,0,0),twist=None):
        s.P=P; s.a=a; s.b=b; s.T,s.N,s.B=frames(P,side); s.n=len(P); s.S=np.linspace(0,1,s.n)
        if twist is not None:
            c,q=np.cos(twist)[:,None],np.sin(twist)[:,None]; s.N,s.B=s.N*c+s.B*q,s.B*c-s.N*q
    def at(s,u,v,off=0.):
        """surface point; u angle, v 0..1 along; off outward"""
        x=np.clip(v,0,1)*(s.n-1); i=np.minimum(x.astype(int),s.n-2); k=(x-i)[...,None]
        L=lambda A:A[i]*(1-k)+A[i+1]*k
        a=np.interp(v,s.S,s.a); b=np.interp(v,s.S,s.b); cu,su=np.cos(u),np.sin(u); N,B=L(s.N),L(s.B)
        nn=nrm((cu*np.maximum(b,1e-4))[...,None]*N+(su*np.maximum(a,1e-4))[...,None]*B)
        return L(s.P)+(cu*a)[...,None]*N+(su*b)[...,None]*B+nn*np.asarray(off)[...,None]
    def hull(s,m,col,off=0.,nu=8,flip=False,vs=None):
        vs=s.S if vs is None else vs; U,V=np.meshgrid(np.arange(nu)/nu*TAU,vs)
        o=off(U,V) if callable(off) else np.full_like(U,off)
        p=s.at(U,V,o); f=grid(nu,len(vs),flip)
        # caps
        q=p.reshape(-1,3); n=len(q); c0,c1=p[0].mean(0),p[-1].mean(0); k=np.arange(nu); k2=(k+1)%nu; last=(len(vs)-1)*nu
        cap=np.concatenate([np.stack([np.full(nu,n),k2,k],-1),np.stack([np.full(nu,n+1),last+k,last+k2],-1)]); cap=cap[:,::-1] if flip else cap
        m.add(np.vstack([q,c0,c1]),np.vstack([f,cap]),col)
    def stroke(s,m,col,u0,du,v0,v1,w,off,ns=8,peak=.45,bend=0.):
        """tapered brush stroke on the surface from v0 to v1. w = half width in radians at its widest"""
        if v1<=.01 or v0>=.99: return
        x=np.linspace(0,1,ns); v=v0+(v1-v0)*x; keep=(v>=-.001)&(v<=1.001)
        if keep.sum()<3: return
        prof=np.where(x<peak,np.clip(np.sin(np.clip(x/peak,0,1)*np.pi/2),0,1)**1.2,np.clip(np.cos(np.clip((x-peak)/(1-peak),0,1)*np.pi/2),0,1)**1.4)*w
        env=np.clip(np.minimum(v/.08,(1-v)/.1),0,1); prof=prof*env
        u=u0+du*x+bend*np.sin(x*np.pi); v=np.clip(v,0,1)
        l=s.at(u-prof,v,off); r=s.at(u+prof,v,off); p=np.empty((2*ns,3)); p[0::2]=l; p[1::2]=r
        i=np.arange(ns-1)*2; f=np.concatenate([np.stack([i,i+1,i+3],-1),np.stack([i,i+3,i+2],-1)])
        # face outward
        nn=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]).sum(0); mid=ns//2; o=s.at(u[mid:mid+1],v[mid:mid+1],np.array([1.]))[0]-s.at(u[mid:mid+1],v[mid:mid+1],np.array([0.]))[0]
        m.add(p,f if nn.dot(o)>0 else f[:,::-1],col)
def per(rng,k=3,amp=1.):
    """random smooth function of (angle u, v) and periodic t"""
    q=[(rng.integers(1,4),rng.uniform(2,7),rng.integers(1,3),rng.uniform(0,TAU),rng.uniform(.5,1)) for _ in range(k)]
    return lambda u,v,t: amp*sum(a*np.sin(i*u+j*v*2-TAU*l*t+p) for i,j,l,p,a in q)/math.sqrt(k)
def flame(m,T,rng,t,size,body="orange",rim="cream",line="red",deep=None,strokes=10,pal=("cream","gold","amber","ember","cream","red"),w=(.08,.22),length=(.22,.5),spin=.5,nu=8,rimw=.10,linew=.16,seed=0,speed=1,accent=None,tip=1.,base=.25,lift=.012,ns=7):
    g=np.random.default_rng(seed); n1,n2=per(g),per(g); R=size
    ta=lambda v:np.clip(v*5,base,1)*np.clip((1-v)*2.2,0.02,1)**.8          # outlines run out into a point
    o1=lambda u,v:R*rimw*np.clip(.5+.95*n1(u,v,t),.0,1.7)*ta(v)
    o2=lambda u,v:o1(u,v)+R*linew*np.clip(.7+.6*n2(u,v,t),.16,1.6)*ta(v)
    T.hull(m,C[body],0.,nu)
    if rim: T.hull(m,C[rim],o1,nu,True)
    T.hull(m,C[line],o2 if rim else (lambda u,v:R*linew*np.clip(.7+.6*n2(u,v,t),.16,1.6)*ta(v)),nu,True)
    if deep: T.hull(m,C[deep],lambda u,v:o2(u,v)+R*linew*.6*ta(v)*np.clip(.6+.8*n1(u,v,t),0,1.6),nu,True)
    for k in range(strokes):
        ph=(g.uniform()+speed*t)%1.; L=g.uniform(*length); u0=g.uniform(0,TAU); du=g.uniform(-.5,.9)*spin; ww=g.uniform(*w); c=pal[k%len(pal)]
        if accent and k==accent[0]: c=accent[1]; ww*=.7; L*=.6
        v0=ph*(1+L)-L; T.stroke(m,C[c],u0+ph*spin*1.5,du,v0,v0+L,ww,R*(lift+lift*.8*(k%5)),ns=ns,peak=g.uniform(.3,.6),bend=g.uniform(-.25,.25))
def parts_of(m):
    """for the preview renderer: split by colour"""
    p,f,c=m.get(); key=(c[f[:,0]]).astype(int); u,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel()
    return [(p.astype(np.float32),f[inv==i].astype(np.int32),tuple(int(x) for x in u[i]),False) for i in range(len(u))]
