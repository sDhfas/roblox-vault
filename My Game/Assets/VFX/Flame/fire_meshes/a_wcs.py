from strand import *
K=dict(ink=(10,8,12),dark=(58,56,64),grey=(136,134,144),pale=(206,206,214),white=(255,255,255),red=(170,10,16),blood=(96,4,8))
C.update({"k_"+k:v for k,v in K.items()})
def ribbon(m,P,wdir,w,col,both=True):
    """flat tapered ribbon through points P, half width w (array), widened along wdir"""
    n=len(P); wd=np.broadcast_to(wdir,P.shape); p=np.empty((2*n,3)); p[0::2]=P-wd*w[:,None]; p[1::2]=P+wd*w[:,None]; i=np.arange(n-1)*2
    f=np.concatenate([np.stack([i,i+1,i+3],-1),np.stack([i,i+3,i+2],-1)]); m.add(p,np.vstack([f,f[:,::-1]]) if both else f,C[col])
def lensw(n,w,e=.8,peak=.5): 
    x=np.linspace(0,1,n); q=np.where(x<peak,x/peak,(1-x)/(1-peak)); return np.clip(np.sin(q*np.pi/2),0,1)**e*w+w*.01
def spire(seed,H=1.,R=.15):
    """ink-drawn peak of broken space: concave flanks, white body, black contour, brush lines up its face. base at y=0"""
    m=Mesh(); g=np.random.default_rng(seed); J=int(g.integers(3,6)); n=11; s=np.linspace(0,1,n)
    for j in range(J):
        h=H*(1. if j==0 else g.uniform(.25,.8)); x0=0 if j==0 else g.uniform(-.17,.17)*H; z0=g.uniform(-.03,.03)*H; r=R*(1 if j==0 else g.uniform(.4,.75)); lean=g.uniform(-.03,.03)
        prof=((1-s)**2.6*.86+.14*(1-s)**.8)*1.6; prof[-1]=.002; P=np.stack([x0+lean*s+.012*np.sin(s*9+j),h*s,np.full(n,z0)],-1); T=Tongue(P,r*prof,r*prof*.55,side=(1,0,0)); nz=per(g)
        T.hull(m,C["k_white"] if j%2==0 else C["k_pale"],0.,8); T.hull(m,C["k_ink"],lambda u,v,nz=nz,r=r:r*(.10+.12*np.clip(nz(u,v,0),0,2))*np.clip((1-v)*4,.05,1),8,True)
        for k in range(9): # brush lines
            v0=g.uniform(0,.55); T.stroke(m,C[("k_ink","k_grey","k_dark","k_ink","k_white","k_grey")[k%6]],g.uniform(0,TAU),g.uniform(-.2,.2),v0,v0+g.uniform(.3,.6),g.uniform(.05,.2),r*.02*(1+k%3)+.001,ns=6,peak=.3)
    for j in range(10): # ink bleeding out along the cut
        L=g.uniform(.15,.5)*H; x=g.uniform(-.25,.25)*H; y=g.uniform(-.03,.05)*H; q=np.linspace(-.5,.5,6); ribbon(m,np.stack([x+q*L,np.full(6,y),np.full(6,g.uniform(-.08,.08)*H)],-1),np.array([0,1.,0]),lensw(6,g.uniform(.003,.011)*H),("k_white","k_ink","k_white","k_grey","k_dark")[j%5])
    return m
def star(core=.56,arm=.11,pts=((0,1.),(1,.62),(2,1.),(3,.62))):
    """four-point glint. black heart, white rim (tint with Part.Color). flat, faces +z and -z"""
    m=Mesh()
    def outline(k,off):
        v=[]
        for i,l in pts:
            a=i*np.pi/2+np.pi/2; 
            for d in (0,):
                v.append((math.cos(a)*(l*k+off*2.6),math.sin(a)*(l*k+off*2.6)))
            b=a+np.pi/4; q=arm*k+off; 
            for w in (-.28,0,.28): # concave shoulders
                c=b+w; rr=q*(1+1.6*abs(w)); v.append((math.cos(c)*rr,math.sin(c)*rr))
        return np.array(v)
    for k,off,col,z in ((1.,.0,"k_white",0.),(core,.0,"k_ink",.012)):
        o=outline(k,off); n=len(o)
        for sg in (1,-1):
            p=np.vstack([np.column_stack([o,np.full(n,z*sg)]),[0,0,z*sg*1.6+.002*sg]]); i=np.arange(n); f=np.stack([np.full(n,n),i,(i+1)%n],-1); m.add(p,f if sg>0 else f[:,::-1],C[col])
    return m
def shard(seed):
    """splinter of broken space: long lozenge, dark heart, bright rim. long axis x"""
    m=Mesh(); g=np.random.default_rng(seed)
    for k,col,z in ((1.,"k_white",0),(.62,"k_ink",.01)):
        a=g.uniform(-.25,.25); v=np.array([[-1,0],[a-.1,.09],[a+.35,.055],[1,0],[a+.05,-.075],[a-.4,-.05]])*np.array([k,k*.9]); n=6
        for sg in (1,-1):
            p=np.vstack([np.column_stack([v,np.full(n,z*sg)]),[a*k*.5,0,z*sg+.004*sg]]); i=np.arange(n); f=np.stack([np.full(n,n),i,(i+1)%n],-1); f=f[:,::-1] # v runs clockwise
            m.add(p,f if sg>0 else f[:,::-1],C[col])
    return m
def blade(seed,bow=.62,D=.26,th=.05,n=25):
    """the travelling cut: crescent in the xz plane, middle bowed toward -z (forward), half width 1. black heart, white leading edge, brush streaks trailing"""
    m=Mesh(); g=np.random.default_rng(seed); x=np.linspace(-1,1,n); d=(1-np.abs(x)**1.8)**.9; zl=-(1-x*x)*bow
    P=np.stack([x,np.zeros(n),zl+d*D*.42],-1)
    for k,col,o,fl in ((1,"k_ink",0,False),(1,"k_white",.030,True)):
        T=Tongue(P,np.maximum(d*D*.42,.003),np.maximum(d*th*.5,.002),side=(0,0,1)); T.hull(m,C[col],(lambda u,v,o=o:o*np.clip(np.minimum(v,1-v)*6,.05,1)),8,fl)
    for j in range(46): # streaks torn off the trailing edge
        xx=g.uniform(-.93,.93); dd=(1-abs(xx)**1.8)**.9; z0=-(1-xx*xx)*bow+dd*D*g.uniform(.1,.9); L=g.uniform(.10,.75)*(.35+.65*dd); y=g.uniform(-1,1)*th*.9; q=np.linspace(0,1,6)
        ribbon(m,np.stack([xx+q*L*xx*.25,np.full(6,y),z0+q*L],-1),np.array([1.,0,0]),lensw(6,g.uniform(.004,.017),peak=.25),("k_white","k_ink","k_pale","k_white","k_grey","k_ink")[j%6])
    for j in range(8): # hairlines along the edge
        a,b=sorted(g.uniform(-.98,.98,2)); 
        if b-a<.3: b=min(.99,a+.4)
        q=np.linspace(a,b,10); ribbon(m,np.stack([q,np.full(10,g.uniform(-1,1)*th*1.3),-(1-q*q)*bow-g.uniform(.01,.06)],-1),np.array([0,1.,0]),lensw(10,g.uniform(.003,.008)),("k_white","k_ink")[j%2])
    return m
def rift(seed,n=33):
    """the world parted: a long thin black seam (x -1..1) with torn white lips and ink running along it"""
    m=Mesh(); g=np.random.default_rng(seed); x=np.linspace(-1,1,n); e=np.clip((1-np.abs(x))*5,0,1)**.7; wob=.0012*np.sin(x*31+seed)+.0008*np.sin(x*67)
    P=np.stack([x,wob,np.zeros(n)],-1); w=.0062*e*(1+.35*np.sin(x*23+seed)*np.sin(x*9)); w=np.maximum(w,.0003)
    T=Tongue(P,w,w*1.6,side=(0,1,0)); T.hull(m,C["k_ink"],0.,6); T.hull(m,C["k_white"],lambda u,v:.0042*np.clip(np.minimum(v,1-v)*8,.02,1)*(1+.6*np.sin(v*90+u)),6,True)
    for j in range(60):
        L=g.uniform(.03,.34); c=g.uniform(-.95+L/2,.95-L/2); q=np.linspace(-.5,.5,6); y=g.normal()*.012; ribbon(m,np.stack([c+q*L,np.full(6,y)+q*g.normal()*.004,np.full(6,g.uniform(-.01,.01))],-1),np.array([0,1.,0]),lensw(6,g.uniform(.0007,.0032)),("k_white","k_ink","k_white","k_grey","k_ink","k_pale")[j%6])
    return m
def windring(seed,J=22):
    """brush-stroke wind swirl on the ground, radius ~1"""
    m=Mesh(); g=np.random.default_rng(seed)
    for j in range(J):
        a=g.uniform(0,TAU); L=g.uniform(.5,2.4); r=g.uniform(.66,1.12); dr=g.uniform(-.05,.16); nn=max(8,int(L*8)); q=np.linspace(0,1,nn); th=a+L*q; rr=r+dr*q; y=g.uniform(0,.05)+.04*q*g.uniform(-1,1); P=np.stack([rr*np.cos(th),y,-rr*np.sin(th)],-1); rad=np.stack([np.cos(th),np.zeros(nn),-np.sin(th)],-1)
        w=lensw(nn,g.uniform(.004,.028) if j%4 else g.uniform(.03,.055),peak=.7); ribbon(m,P,rad,w,("k_white","k_pale","k_white","k_grey")[j%4])
        if j%4==0: # dry-brush gaps
            for k in range(3): o=g.uniform(-.7,.7)*w; i0=int(nn*.25); ribbon(m,(P+rad*o[:,None]+np.array([0,.004,0]))[i0:],rad[i0:],lensw(nn-i0,.0035),"k_grey")
    return m
def slashmark(seed):
    """a thin curved wound (tint). chord along x, length 2"""
    m=Mesh(); g=np.random.default_rng(seed); n=13; q=np.linspace(-1,1,n); b=g.uniform(.18,.42); P=np.stack([q,b*(1-q*q),np.zeros(n)],-1); ribbon(m,P,np.array([0,1.,0]),lensw(n,.045,peak=g.uniform(.3,.7)),"k_white"); ribbon(m,P+np.array([0,0,.006]),np.array([0,1.,0]),lensw(n,.018),"k_grey"); return m
def halftone(nx=17,ny=12):
    """manga screentone patch, dots shrink outward. plane xy, size about 2 x 1.4"""
    m=Mesh(); k=6; a=np.arange(k)/k*TAU
    for i in range(nx):
        for j in range(ny):
            x=(i+(j%2)*.5-nx/2)/nx*2; y=(j-ny/2+.5)/ny*1.4; r=.047*np.clip(1.18-math.hypot(x*.95,y*1.25),0,1)**.7
            if r<.008: continue
            p=np.vstack([np.stack([x+r*np.cos(a),y+r*np.sin(a),np.zeros(k)],-1),[x,y,0]]); q=np.arange(k); f=np.stack([np.full(k,k),q,(q+1)%k],-1); m.add(p,np.vstack([f,f[:,::-1]]),C["k_white"])
    return m
if __name__=="__main__":
    bg=(196,190,176)
    a=[render(parts_of(spire(s)),W=230,H=330,scale=290,center=(0,.5,0),bg=bg,glow=False) for s in (1,2,3,4,5)]+[render(parts_of(star()),W=300,H=330,scale=135,bg=(110,106,104),glow=False),render(parts_of(halftone()),W=300,H=330,scale=130,bg=(110,106,104),glow=False)]
    b=[render(parts_of(blade(1)),W=760,H=300,scale=350,pitch=.7,center=(0,0,-.2),bg=bg,glow=False),render(parts_of(windring(3)),W=560,H=300,scale=230,pitch=.5,bg=(110,106,104),glow=False),render(parts_of(shard(2)),W=440,H=300,scale=190,bg=bg,glow=False)]
    c=[render(parts_of(rift(1)),W=1760,H=130,scale=860,bg=bg,glow=False)]
    def pad(r,w): return cv2.copyMakeBorder(r,0,0,0,w-r.shape[1],cv2.BORDER_CONSTANT)
    import cv2
    rows=[np.hstack(a),np.hstack(b),c[0]]; w=max(r.shape[1] for r in rows); save("a_wcs.jpg",np.vstack([pad(r,w) for r in rows]))
    for n,x in dict(spire=spire(1),star=star(),shard=shard(1),blade=blade(1),rift=rift(1),windring=windring(1),slash=slashmark(1),half=halftone()).items(): print(n,x.tris(),end="  ")
