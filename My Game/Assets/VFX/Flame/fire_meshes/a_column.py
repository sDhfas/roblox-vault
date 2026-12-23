from strand import *
def fnoise(g,Ht,k=5,umax=9):
    """noise on a cylinder, periodic in angle, in y (tile Ht) and rushing upward once per loop"""
    q=[(g.integers(2,umax),g.integers(0,3),g.uniform(0,TAU),1/(1+.25*i)) for i in range(k)]
    return lambda u,y,t:sum(a*np.sin(i*u+TAU*j*(y/Ht-t)+p) for i,j,p,a in q)/1.9
def lens(m,col,th,y0,L,w,r,Ht,lean=0.,ns=6,curve=0.,clipy=None):
    """vertical brush stroke floating on the cylinder of radius r, facing out"""
    x=np.linspace(0,1,ns); prof=np.sin(np.clip(x,0,1)*np.pi)**.8*w; prof[0]=prof[-1]=w*.02; y=y0+L*x; u=th+lean*(x-.5)+curve*np.sin(x*np.pi)
    if clipy is not None:
        if y[-1]<=clipy[0] or y[0]>=clipy[1]: return
    rr=r if np.ndim(r)==0 else np.interp(x,np.linspace(0,1,len(r)),r)
    P=lambda a:np.stack([rr*np.cos(a),y,-rr*np.sin(a)],-1); p=np.empty((2*ns,3)); p[0::2]=P(u-prof); p[1::2]=P(u+prof); i=np.arange(ns-1)*2
    f=np.concatenate([np.stack([i,i+1,i+3],-1),np.stack([i,i+3,i+2],-1)]); m.add(p,f,C[col])
def cyl(m,col,rad,y0,y1,nu,ny,flip,capr=None):
    U,Y=np.meshgrid(np.arange(nu)/nu*TAU,np.linspace(y0,y1,ny)); r=rad(U,Y); p=np.stack([r*np.cos(U),Y,-r*np.sin(U)],-1).reshape(-1,3); f=grid(nu,ny,False)
    # orient outward
    a,b,c=p[f[0]]; 
    if np.cross(b-a,c-a).dot([(a+b+c)[0],0,(a+b+c)[2]])<0: f=f[:,::-1]
    m.add(p,f[:,::-1] if flip else f,C[col])
LAY=[("deep",1.13,.10),("red",1.06,.09),("ember",.95,.08),("orange",.82,.075),("amber",.66,.07),("gold",.49,.06)]
def column(t,Ht=5.,seed=51,strokes=60,tongues=13):
    m=Mesh(); g=np.random.default_rng(seed); ns=[fnoise(g,Ht) for _ in range(8)]
    for (c,r,a),n in zip(LAY,ns): cyl(m,c,lambda U,Y,r=r,a=a,n=n:r+a*1.35*n(U,Y,t),0,Ht,30,10,True)
    cyl(m,"white",lambda U,Y:.31+.055*ns[6](U,Y,t),0,Ht,18,10,False)
    pal=["red","ember","deep","gold","ember","red","orange","cream","deep","red"]
    for k in range(strokes): # streaks rushing up in front of the core (tile: draw the wrapped copy too)
        th=g.uniform(0,TAU); L=g.uniform(.9,2.6); w=g.uniform(.018,.06); y0=(g.uniform()+t*g.integers(1,3))%1.*Ht; r=g.uniform(.98,1.14); le=g.uniform(-.05,.05); c=pal[k%len(pal)]; w*=.8 if c in("deep","cream") else 1.
        for o in (0,-Ht): lens(m,c,th,y0+o,L,w,r,Ht,le,clipy=(0,Ht))
    n=9; s=np.linspace(0,1,n)
    for j in range(tongues): # flames peeling off the sides
        th=j*2.39996+g.uniform(-.2,.2); h=g.uniform(1.3,2.6); y0=(g.uniform()+t)%1.*Ht; rr=g.uniform(.11,.21); p1=g.uniform(0,TAU); out=g.uniform(.2,.55)
        r=.98+out*s**1.6+.05*np.sin(TAU*(s-t)+p1); u=th+.10*s**1.2*np.sin(TAU*(.8*s-t)+p1); prof=np.clip(s*3.2,0,1)**.8*(1-s)**.8; prof[0]=.01; prof[-1]=.003
        for o in (0,-Ht):
            y=y0+o+h*s
            if y[-1]<0 or y[0]>Ht: continue
            T=Tongue(np.stack([r*np.cos(u),y,-r*np.sin(u)],-1),rr*prof*1.25,rr*prof*.7,side=(-math.sin(th),0,-math.cos(th)))
            flame(m,T,None,t,rr,body=("orange","ember","red","amber")[j%4],line=("red","deep")[j%2],strokes=3,seed=seed*70+j,nu=6,ns=5,w=(.12,.3),linew=.22,rimw=.14)
    return m
def coltop(t,H=9.,seed=52):
    """the upper end: shells run out into long flame points"""
    m=Mesh(); g=np.random.default_rng(seed)
    n=10; s=np.linspace(0,1,n)
    for j in range(17):
        ring=0 if j<3 else 1 if j<9 else 2; th=j*2.39996; d=(.18,.6,.95)[ring]; h=H*(g.uniform(.8,1.),g.uniform(.5,.8),g.uniform(.25,.55))[ring]; r=(.42,.34,.26)[ring]*g.uniform(.85,1.15); p1=g.uniform(0,TAU)
        x=(d*(1-.35*s)*math.cos(th)+.16*s*np.sin(TAU*(1.1*s-t)+p1)); z=-(d*(1-.35*s)*math.sin(th)+.16*s*np.cos(TAU*(1.*s-t)+p1)); prof=np.clip(.75+s*2,0,1)*(1-s)**.7; prof[-1]=.002
        T=Tongue(np.stack([x,-.25+h*s,z],-1),r*prof,r*prof,side=(1,0,0)); flame(m,T,None,t,r,body=(("white","gold","cream","gold"),("amber","orange","gold","orange"),("ember","red","orange","red"))[ring][j%4],rim="cream" if ring else "gold",line=("amber","ember","deep")[ring],strokes=3,seed=seed*80+j,nu=6,ns=5,spin=.15,w=(.1,.25))
    return m
def blaze(t,seed=61):
    """the foot of the column: a burning mountain with concave flanks, tongues flung outward. radius 1 = column radius"""
    m=Mesh(); g=np.random.default_rng(seed); n=9; s=np.linspace(0,1,n)
    spec=[(4,.30,2.9,.42,-.18,("cream","gold","cream","white","gold"),"amber"),(7,.80,2.0,.42,-.42,("gold","amber","gold"),"ember"),(10,1.22,1.25,.38,-.38,("gold","amber","orange","gold"),"red"),(11,1.62,.72,.33,.05,("orange","ember","amber","red"),"deep"),(10,1.9,.42,.24,.75,("ember","red","orange"),"deep")]
    i=0
    for J,d0,h0,r0,lean,cols,ln in spec:
        for j in range(J):
            th=TAU*j/J+d0*3+g.uniform(-.14,.14); h=h0*g.uniform(.78,1.18)*(1+.12*math.sin(TAU*t+i)); r=r0*g.uniform(.85,1.15); p1=g.uniform(0,TAU); w=.10+.10*h0*.4
            rad=d0+lean*s**.7*(1.0 if lean<0 else 1.4); u=th+.12*s*np.sin(TAU*(.9*s-t)+p1); y=-.04+h*s**1.05; x=rad*np.cos(u)+w*s*np.sin(TAU*(s-t)+p1); z=-rad*np.sin(u)+w*s*np.cos(TAU*(s-t)+p1)
            prof=np.clip(s*3+.7,0,1)*(1-s)**.8*(1+.15*np.sin(TAU*(1.2*s-t)+p1)); prof[-1]=.003
            T=Tongue(np.stack([x,y,z],-1),r*prof,r*prof*.8,side=(math.cos(th),0,-math.sin(th))); flame(m,T,None,t,r,body=cols[j%len(cols)],line=ln,strokes=4,seed=seed*90+i,nu=6,ns=5,spin=.3,rimw=.12,linew=.17); i+=1
    return m
if __name__=="__main__":
    def comp(i,yaw,pitch,sc,cen,W,H):
        t=i/8; ms=[]
        for k in range(4):
            for p,f,c,v in parts_of(column(t)): ms.append((p+np.array([0,5.*k,0],np.float32),f,c,v))
        ms+=parts_of(blaze(t)); return render(ms,W=W,H=H,scale=sc,yaw=yaw,pitch=pitch,center=cen)
    im=[comp(i,.3+i,0.02,86,(0,2.7,0),480,520) for i in (0,1,2)]+[comp(0,.3,0,24,(0,10,0),240,520)]
    im2=[render(parts_of(column(0)),W=480,H=430,scale=80,yaw=.3,pitch=.0,center=(0,2.5,0)),render(parts_of(blaze(.2)),W=620,H=430,scale=120,yaw=.3,pitch=.12,center=(0,1.4,0)),render(parts_of(coltop(.1)),W=300,H=430,scale=42,yaw=.3,pitch=0,center=(0,4.5,0))]
    save("a_col1.jpg",np.hstack(im)); save("a_col2.jpg",np.hstack(im2)); print("column",column(0).tris(),"blaze",blaze(0).tris(),"top",coltop(0).tris())
