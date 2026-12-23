"""The explosion's pillar as in the user's Roblox reference: ONE straight-sided cylinder of vertical streaks with a white core, flickering
between a bright and a deep, inked drawing. x across (radius 1), y up (0..20), the painted side looks along -z and is turned to the viewer in
game; an inner wall of fire is there for whoever stands inside. Also: Lines (the ink rain round the pinched pillar), Shaft (pale light shafts
off the base) and the low burst at its foot."""
from strand import *
from a_blaze2 import quick
C.update(yellow=(255,230,44),maroon=(70,8,8),ink=(10,7,9),light=(255,250,236))
H=20.
ORDER=["white","cream","yellow","gold","amber","orange","ember","red","deep","maroon"]
NODES=np.array([0,.02,.045,.08,.12,.17,.23,.3,.4,.52,.66,.82,.93,1.])
front=lambda x:-.55*np.sqrt(np.clip(1-np.asarray(x,float)**2,0,1))
def wav(g,amp,k=3):
    q=[(g.uniform(.35,1.5),g.uniform(0,TAU),g.uniform(.4,1)) for _ in range(k)]
    return lambda y:amp*sum(a*np.sin(f*y+p) for f,p,a in q)/math.sqrt(k)
def ribbon(m,col,L,Rr,Y,off,sub=1,inner=False):
    """surface between the left edge L(y) and right edge Rr(y) (arrays over Y), lying on the painted front"""
    k=np.linspace(0,1,sub+1); X=L[:,None]*(1-k)+Rr[:,None]*k; Z=front(X)+off; P=np.stack([X,np.repeat(Y[:,None],sub+1,1),Z],-1); nu=sub+1; I=np.arange(len(Y)*nu).reshape(len(Y),nu)
    a,b,c,d=I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]; f=np.concatenate([np.stack([a,b,c],-1).reshape(-1,3),np.stack([a,c,d],-1).reshape(-1,3)]); p=P.reshape(-1,3)
    n=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]).sum(0)
    m.add(p,f if n[2]<0 else f[:,::-1],C[col])
def sliver(m,col,x,y0,L,w,off,lean=0.,ns=7,peak=.5,flat=None):
    """a long brush stroke, pointed at both ends"""
    s=np.linspace(0,1,ns); pr=np.where(s<peak,s/peak,(1-s)/(1-peak)); pr=np.sin(np.clip(pr,.02,1)*np.pi/2)**.8*w; xc=x+lean*s
    if flat is None: ribbon(m,col,xc-pr,xc+pr,y0+L*s,off)
    else:
        Y=y0+L*s; p=np.concatenate([np.stack([xc-pr,Y,np.full(ns,flat)],-1),np.stack([xc+pr,Y,np.full(ns,flat)],-1)]); i=np.arange(ns-1); f=np.concatenate([np.stack([i,i+1,i+1+ns],-1),np.stack([i,i+1+ns,i+ns],-1)])
        n=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]).sum(0); f=f if n[2]<0 else f[:,::-1]; m.add(np.vstack([p,p+[0,0,.004]]),np.vstack([f,f[:,::-1]+2*ns]),C[col])
def tone(a): return ORDER[int(np.clip(a,0,len(ORDER)-1))]
def beam(i,deep):
    m=Mesh(); g=np.random.default_rng(900+i*7+(500 if deep else 0)); xc=g.uniform(-.07,.07)
    # one full-width sheet behind everything, so no gap ever opens
    Y=H*.9*NODES; ribbon(m,"red" if deep else "orange",np.full(len(Y),-.985),np.full(len(Y),.985),Y-.05,.05,8)
    # the streaks: bands of uneven width, straight, edge to edge
    e=[-1.]
    while e[-1]<.97:
        a=abs(e[-1]-xc); e.append(e[-1]+g.choice([.035,.055,.09,.14,.2],p=[.2,.26,.26,.18,.10] if not deep else [.32,.3,.2,.12,.06])*g.uniform(.8,1.2))
    e[-1]=1.; ed=[wav(g,.007) for _ in e]; le=[g.uniform(-.0025,.0025) for _ in e]; prev=None
    for k in range(len(e)-1):
        ye=H*g.uniform(.78,1.); Y=ye*NODES; tap=np.clip((1-NODES)/.16,0,1)**.8; edge=lambda j:(np.full(len(Y),e[j]) if j in(0,len(e)-1) else e[j]+le[j]*Y+ed[j](Y))
        L,Rr=edge(k),edge(k+1); mid=(L+Rr)/2; L,Rr=mid+(L-mid)*tap,mid+(Rr-mid)*tap; a=abs((e[k]+e[k+1])/2-xc)
        q=(1.0+a*6.6+g.normal(0,1.2)) if not deep else (2.6+a*5.2+g.normal(0,1.5))
        q=np.clip(q,1.6 if a<.3 else 2.2,7.4) if not deep else np.clip(q,2.2,9.)
        c=tone(q); 
        if c==prev: c=tone(q+(1 if g.uniform()<.6 else -1))
        prev=c; ribbon(m,c,L,Rr,Y-.05,0.,max(1,int((e[k+1]-e[k])/.09)))
    # dark wedges opening upwards either side of the core
    for sg in ((-1,1) if not deep else (-1,1,-1,1)):
        x0=g.uniform(.16,.34); dx=g.uniform(.10,.24); w=g.uniform(.035,.075)*(1.5 if deep else .8); Y=H*.86*NODES; x=xc+sg*(x0+dx*(1-np.exp(-Y/2.6))); ww=w*(.12+.88*(1-np.exp(-Y/1.5)))*np.clip((1-NODES)/.2,0,1)**.7
        ribbon(m,("maroon" if g.uniform()<.6 else "deep") if deep else ("ember" if g.uniform()<.5 else "red"),x-ww,x+ww,Y+.12,-.012,2)
        if deep: ribbon(m,"red" if g.uniform()<.5 else "ember",x+sg*ww,x+sg*(ww+.018+.02*g.uniform())*1.,Y+.12,-.014)
    # white core with a cream and a yellow fringe: clean edges
    wc=(g.uniform(.075,.13) if not deep else g.uniform(.035,.075)); Y=H*.97*NODES; tp=np.clip((1-NODES)/.12,0,1)**.7; w1,w2=wav(g,.006),wav(g,.006)
    for c,add,off in (("yellow",.075 if not deep else .05,-.018),("cream",.034 if not deep else .02,-.024),("white",0.,-.030)): ribbon(m,c,xc-(wc+add)*tp+w1(Y),xc+(wc+add)*tp+w2(Y),Y-.05,off,3)
    if g.uniform()<.55: # sometimes the core is split, a second thin beam beside it
        sg=g.choice([-1,1]); x=xc+sg*(wc+g.uniform(.10,.2)); ribbon(m,"cream",x-.03*tp,x+.03*tp,Y-.05,-.024); ribbon(m,"white",x-.017*tp,x+.017*tp,Y-.05,-.030)
    # strokes rushing up it
    for k in range(34 if not deep else 30):
        x=g.uniform(-.95,.95); L=g.uniform(1.1,4.8); a=abs(x-xc); y0=H*.8*g.uniform()**1.6-1.; y0=max(y0,-.05)
        c=g.choice(["cream","white","yellow","gold"] if (a<.62 and not deep) or g.uniform()<.42 else ["ember","red","orange","deep"]); sliver(m,c,x,y0,L,g.uniform(.007,.03)*(1. if c not in("cream","white") else .7),-.036-.0009*k,g.uniform(-.012,.012),peak=g.uniform(.3,.7))
    # ink: hair-thin lines, most of them from the ground to the top
    for k in range(12 if not deep else 40):
        x=np.clip(g.normal(0,.62),-.985,.985) if g.uniform()<.7 else g.choice([-1,1])*g.uniform(.8,.985)
        if abs(x-xc)<wc+.03: continue
        w=g.choice([.0035,.005,.009],p=[.5,.35,.15]); ye=H*g.uniform(.3,.95); y0=0 if g.uniform()<.7 else g.uniform(0,3); Y=y0+(ye-y0)*np.array([0,.3,.7,1.]); X=x+le[0]*Y; ribbon(m,"ink" if deep or g.uniform()<.4 else "deep",X-w,X+w*np.array([1,1,.8,0]),Y,-.075)
    # its edge: slivers torn off it, always upright
    for k in range(26):
        sg=(-1,1)[k%2]; o=abs(g.normal(0,.055)); L=g.uniform(.9,3.8)*(1-.3*o/.1); y0=H*.75*g.uniform()**1.5; sliver(m,g.choice(["red","ember","orange","deep"] if not deep else ["red","deep","ember","maroon"]),sg*(.99+o),max(0,y0),L,g.uniform(.008,.026)*(1.4 if o<.03 else .8),0,sg*g.uniform(-.01,.02),flat=g.uniform(-.05,.05))
    # the inner wall, for whoever is caught inside
    n=26; th=np.sort(g.uniform(-.4,.4,n)/n+np.arange(n)/n)*TAU
    for k in range(n):
        a0,a1=th[k],th[(k+1)%n]+(TAU if k==n-1 else 0); y=np.array([-.05,3,9,17.]); w=np.array([1,1,.9,.3]); am=(a0+a1)/2; p=[]
        for q in range(4): 
            for a in (am+(a0-am)*w[q],am+(a1-am)*w[q]): p.append([1.02*math.cos(a),y[q],1.02*math.sin(a)])
        p=np.array(p); f=[]
        for q in range(3): f+=[[2*q,2*q+1,2*q+3],[2*q,2*q+3,2*q+2]]
        f=np.array(f); nn=np.cross(p[f[0,1]]-p[f[0,0]],p[f[0,2]]-p[f[0,0]]); f=f if nn.dot([math.cos(am),0,math.sin(am)])<0 else f[:,::-1]
        m.add(p,f,C[g.choice(["gold","amber","orange","ember","red"] if not deep else ["orange","ember","red","deep"])])
    return m
def lines(i):
    """the rain of vertical lines that stands round the pillar whenever it pinches in"""
    m=Mesh(); g=np.random.default_rng(300+i)
    for k in range(64):
        x=g.choice([-1,1])*g.uniform(.34,1.3); w=g.choice([.004,.007,.013,.026],p=[.42,.33,.18,.07]); y0=0 if g.uniform()<.75 else g.uniform(0,2.5); L=g.uniform(5,17); sliver(m,g.choice(["ember","red","orange","deep","maroon"],p=[.3,.3,.16,.16,.08]),x,y0-.3,L,w,0,g.uniform(-.008,.008),ns=5,peak=.25,flat=g.uniform(-.5,.3))
    for sg in (-1,1):
        for q in range(2): x=sg*g.uniform(.40,.62); sliver(m,"maroon",x,-.4,g.uniform(9,14),g.uniform(.04,.085),0,sg*.05,ns=6,peak=.45,flat=g.uniform(-.15,.1))
    return m
def shafts(i):
    """pale light shafts fanned out from the base, three nested lengths so they fade in steps. reach 1, apex at 0"""
    m=Mesh(); g=np.random.default_rng(40+i); n=(7,6,8)[i%3]
    for k in range(n):
        sg=(-1,1)[k%2]; a=math.radians(g.uniform(9,66)); h=math.radians(g.uniform(1.6,6.5)); L=g.uniform(.6,1.)
        for q,(f,s) in enumerate(((1.,1.),(.72,.8),(.46,.62))):
            z=-.02-.012*k-.003*q; r=[.05,L*f*.93,L*f]; hh=[h*s,h*s,h*s*.45]; p=[]
            for rr,ha in zip(r,hh):
                for u in (-ha,ha): p.append([sg*rr*math.cos(a+u),rr*math.sin(a+u),z])
            p=np.array(p); f=np.array([[0,1,3],[0,3,2],[2,3,5],[2,5,4]]); nn=np.cross(p[1]-p[0],p[3]-p[0]); f=f if nn[2]<0 else f[:,::-1]; m.add(p,f,C["light"])
    return m
def foot(t,seed=71):
    """the burst at its base. every jet is a bundle of straight brush strokes, white-hot in the middle and red at its sides, stabbing up and
    out of the ground. low: never taller than a third of what you see of the pillar. radius 1 = the pillar"""
    m=Mesh(); g=np.random.default_rng(seed); s=np.array([0,.16,.42,.72,1.]); pr=np.array([.85,1.,.74,.38,.01])
    # jets, start radius, length, elevation, how hot (0 = white heart)
    rings=[(10,.62,1.02,75,0.),(13,.84,.94,58,.35),(15,.98,.66,37,.8),(17,1.02,.42,14,1.4)]
    ramp=("white","cream","yellow","gold","amber","orange","ember","red","deep")
    for q,(c,r1,r2) in enumerate((("red",1.13,1.42),("orange",1.08,1.30),("yellow",1.02,1.19),("cream",.94,1.07))): # the light it throws on the ground: jagged, brightest inside
        N=46; a=np.arange(2*N)/(2*N)*TAU+g.uniform(0,1); rr=np.where(np.arange(2*N)%2==0,r1*g.uniform(.96,1.02,2*N),r1+(r2-r1)*g.uniform(.15,1.,2*N)*(.7+.5*np.sin(math.pi*(t+g.uniform(0,1,2*N)))**2)); y=.006+.007*q
        p=np.vstack([np.stack([rr*np.cos(a),np.full(2*N,y),-rr*np.sin(a)],-1),[[0,y,0]]]); i=np.arange(2*N); f=np.stack([np.full(2*N,2*N),i,(i+1)%(2*N)],-1); nn=np.cross(p[f[0,1]]-p[f[0,0]],p[f[0,2]]-p[f[0,0]]); m.add(p,f if nn[1]>0 else f[:,::-1],C[c])
    for K,r0,L0,el0,heat in rings:
        for k in range(K):
            th0=TAU*(k+g.uniform(-.42,.42))/K+r0*5; e0=math.radians(np.clip(el0+g.uniform(-13,13),4,86)); big=g.uniform(.5,1.3)*(.5+.68*math.sin(math.pi*(t+g.uniform()))**2); wide=g.uniform(.75,1.35)
            o=np.array([math.cos(th0),0,-math.sin(th0)]); q=np.array([-math.sin(th0),0,-math.cos(th0)]); d0=o*math.cos(e0)+np.array([0,math.sin(e0),0]); u0=np.cross(q,d0)
            for j in range(7):
                a=TAU*j*.382+g.uniform(-.5,.5); off=0 if j==0 else (.055 if j<3 else .105 if j<5 else .15)*wide; L=L0*big*(1. if j==0 else g.uniform(.72,1.) if j<3 else g.uniform(.5,.88) if j<5 else g.uniform(.34,.72))
                side=q*math.cos(a)+u0*math.sin(a)*.8; d=nrm(d0+side*off*1.5); c=ramp[int(np.clip(heat+(0,1.2,2.1,3.1,4.,5.2,6.4)[j]+g.uniform(-.5,.6),0,8))]; w=(.040 if j==0 else .034 if j<3 else .030)*g.uniform(.75,1.3)*(.6+.4*L0*big)
                P=o*(r0+g.uniform(-.04,.04))+side*off*.45+np.array([0,-.05,0])+d*(L*s)[:,None]+side*(.03*L*s**2)[:,None]
                T=Tongue(P,pr*w*1.2,pr*w*.85,side=q); T.hull(m,C[c],0.,4)
    # sparks of fire flung sideways, low over the ground
    for j in range(26):
        ph=(g.uniform()+t)%1.; th=g.uniform(0,TAU); k=math.sin(ph*np.pi); r0=1.1+.6*ph; o=np.array([math.cos(th),0,-math.sin(th)]); L=g.uniform(.08,.3)*k+.02; y=g.uniform(.03,.4)
        P=o*r0+np.array([0,y*.7+.15*ph,0])+(o+np.array([0,g.uniform(.05,.5),0]))*(L*s)[:,None]; T=Tongue(P,np.array([.2,1.,.8,.4,.02])*g.uniform(.008,.018)*k+.0006,np.array([.2,1.,.8,.4,.02])*.008*k+.0006,side=np.array([-math.sin(th),0,-math.cos(th)])); T.hull(m,C[("ember","orange","red","amber","gold")[j%5]],0.,4)
    return m
# ------------------------------------------------------------ preview: the caster's own camera (perspective)
def view(parts,W=1130,Hh=530,fov=79.,eye=(0,8.,48.),pitch=-7.,bg=(16,18,40),glow=True,sky=None):
    """parts in studs, camera at eye looking along -z... (viewer sits on -z side of the drawing: rotate it 180 first)"""
    import cv2; from firelib import L as RL
    zb=np.full(W*Hh,-1e9,np.float32); ib=np.full(W*Hh,-1,np.int32); cols=[]; f=Hh/2/math.tan(math.radians(fov/2)); cp,sp=math.cos(math.radians(pitch)),math.sin(math.radians(pitch))
    al=np.ones(len(parts)); im=None
    for n,(p,fa,c,_) in enumerate(parts):
        cols.append(c); q=p-np.array(eye,np.float32); y=q[:,1]*cp-(-q[:,2])*sp; d=-q[:,2]*cp+q[:,1]*sp; x=q[:,0]; ok=d>.5; keep=ok[fa].all(1); fa=fa[keep]
        if len(fa)==0: continue
        dd=np.maximum(d,.5); v=np.stack([W/2+x/dd*f,Hh/2-(-y)/dd*f*-1,1000./dd],-1).astype(np.float32); v[:,1]=Hh/2+y/dd*f   # raster flips y itself
        RL.raster(np.ascontiguousarray(v),np.ascontiguousarray(fa.astype(np.int32)),np.full(len(fa),n,np.int32),len(fa),W,Hh,zb,ib)
    im=np.zeros((Hh,W,3),np.uint8); im[:]=bg; g=np.linspace(0,1,Hh)[:,None,None]; ib=ib.reshape(Hh,W); cols=np.array(cols,np.uint8); im[ib>=0]=cols[ib[ib>=0]]
    if glow:
        q=np.where((ib>=0)[...,None]&(im.max(2)>150)[...,None],im,0).astype(np.uint8); q=cv2.addWeighted(cv2.GaussianBlur(q,(0,0),W/70),.5,cv2.GaussianBlur(q,(0,0),W/22),.5,0); im=cv2.add(im,(q*.42).astype(np.uint8))
    return im
def place(m,k,at=(0,0,0),yaw=0.,sc=(1,1,1)):
    cy,sy=math.cos(yaw),math.sin(yaw); R=np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]]); return [(((p*np.array(sc)*k)@R.T+np.array(at)).astype(np.float32),f,c,v) for p,f,c,v in parts_of(m)]
def ground(c=(150,96,64)):
    p=np.array([[-400,0,60],[400,0,60],[400,0,-500],[-400,0,-500]],np.float32); return [(p,np.array([[0,1,2],[0,2,3],[0,2,1],[0,3,2]],np.int32),c,False)]
def scene(b=None,ft=None,wide=1.,ln=None,sh=None,R=21.,sk=None):
    P=ground()
    if b is not None: P+=place(b,R,sc=(wide,1,wide),yaw=math.pi)
    if ln is not None: P+=place(ln,R,yaw=math.pi)
    if ft is not None: P+=place(ft,R)
    if sk is not None: P+=place(sk,26.,sc=(1,.62,1))
    if sh is not None: P+=place(sh,R*3.6,at=(0,1,14),yaw=math.pi)
    return P
if __name__=="__main__":
    import cv2
    ims=[]
    for i in range(3): ims.append(view(scene(beam(i,False),foot(i/6)),760,360))
    for i in range(3): ims.append(view(scene(beam(i,True),foot(i/6+.5)),760,360))
    ims.append(view(scene(beam(0,True),foot(.2),.5,ln=lines(0)),760,360)); ims.append(view(scene(beam(3,False),foot(.4),.5,ln=lines(1)),760,360)); ims.append(view(scene(beam(2,False),foot(.7),1.,sh=shafts(0)),760,360))
    rows=[np.hstack(ims[k:k+3]) for k in (0,3,6)]; save("a_beam.jpg",np.vstack(rows))
    print("beam",[beam(i,d).tris() for d in (0,1) for i in range(4)],"lines",lines(0).tris(),"shafts",shafts(0).tris(),"foot",[foot(i/6).tris() for i in range(6)])
