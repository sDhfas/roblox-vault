from strand import *
def quick(m,T,t,R,body,rim,line,seed,nu=5,rimw=.14,linew=.2,strokes=2,pal=("cream","gold","ember"),w=(.14,.34),ns=5,deep=None):
    """cheap tongue: body, uneven bright rim, dark outline, a couple of brush strokes"""
    g=np.random.default_rng(seed); n1,n2=per(g),per(g); ta=lambda v:np.clip(v*5,.35,1)*np.clip((1-v)*2.4,.02,1)**.8
    o1=lambda u,v:R*rimw*np.clip(.6+.9*n1(u,v,t),0,1.7)*ta(v); o2=lambda u,v:o1(u,v)+R*linew*np.clip(.7+.6*n2(u,v,t),.2,1.6)*ta(v)
    T.hull(m,C[body],0.,nu)
    if rim: T.hull(m,C[rim],o1,nu,True)
    T.hull(m,C[line],o2 if rim else (lambda u,v:R*linew*np.clip(.8+.5*n2(u,v,t),.2,1.6)*ta(v)),nu,True)
    for k in range(strokes):
        ph=(g.uniform()+t)%1.; L=g.uniform(.3,.6); v0=ph*(1+L)-L; T.stroke(m,C[pal[(k+seed)%len(pal)]],g.uniform(0,TAU),g.uniform(-.2,.2),v0,v0+L,g.uniform(*w),R*.025*(1+k),ns=ns,peak=g.uniform(.3,.6))
def blaze(t,seed=63):
    """foot of the column. jagged concave spire of spikes thrown up and out, with low wings of fire along the ground. radius 1 = column radius"""
    m=Mesh(); g=np.random.default_rng(seed); n=7; s=np.linspace(0,1,n); i=0
    # count, start radius, length, half width, elevation (deg), bend up, body colours, rim, line
    spec=[(6,.10,2.8,.21,82,.0,("white","cream","white"),"gold","amber"),
          (10,.42,2.15,.18,72,.04,("cream","gold","gold"),"white","amber"),
          (12,.74,1.6,.16,59,.08,("gold","amber","gold","cream"),"cream","ember"),
          (11,1.0,1.15,.14,44,.16,("gold","amber","orange","gold"),"cream","red"),
          (15,1.12,.92,.165,40,.85,("orange","ember","amber","red","orange"),"cream","deep"),
          (17,1.36,.70,.135,24,.95,("ember","orange","red","amber","ember"),"gold","deep")]
    for J,r0,L0,w0,el0,up,cols,rim,ln in spec:
        for j in range(J):
            th=TAU*(j+g.uniform(-.38,.38))/J+r0*5; tw=(g.uniform()+t)%1. ; beat=.80+.36*math.sin(TAU*(t+g.uniform()))**2; L=L0*g.uniform(.62,1.25)*beat; w=w0*g.uniform(.7,1.25); el=math.radians(np.clip(el0+g.uniform(-13,13),5,88)); p1=g.uniform(0,TAU)
            o=np.array([math.cos(th),0,-math.sin(th)]); q=np.array([-math.sin(th),0,-math.cos(th)]); d=o*math.cos(el)+np.array([0,math.sin(el),0])
            c=g.uniform(-.16,.16)*L
            P=o*r0+np.array([0,-.10,0])+d*(L*s)[:,None]+np.array([0,1.,0])*(up*L*s**2.2)[:,None]+q*(c*s**1.8+.05*L*s*np.sin(TAU*(s*1.1-t)+p1))[:,None]
            fl=up>.5; prof=(np.clip(.55+s*2.6,0,1)*(1-s)**.75*1.1 if fl else np.clip(s*3+.62,0,1)*(1-s)**1.05); prof[-1]=.003
            if fl: P=P+(q*(.17*L*s*np.sin(TAU*(1.05*s-t)+p1))[:,None])
            T=Tongue(P,w*prof*1.15,w*prof*.75,side=q); quick(m,T,t,w,cols[j%len(cols)],rim,ln,seed*91+i,strokes=2 if i%2 else 1); i+=1
    # wisps lying along the ground, beyond the flames
    for j in range(16):
        ph=(g.uniform()+t)%1.; th=g.uniform(0,TAU); r0=1.35+.55*ph; L=.55*math.sin(ph*np.pi)*g.uniform(.6,1.2)+.02; o=np.array([math.cos(th),0,-math.sin(th)]); q=np.array([-math.sin(th),0,-math.cos(th)])
        P=o*r0+o*(L*s)[:,None]+np.array([0,1.,0])*(.04+.10*L*np.sin(s*np.pi*.9))[:,None]+q*(.10*L*np.sin(TAU*s*.7+j))[:,None]; pr=np.sin(np.clip(s,.03,.97)*np.pi)*.045*math.sin(ph*np.pi)+.001
        T=Tongue(P,pr*1.5,pr*.6,side=q); T.hull(m,C[("gold","amber","cream","orange")[j%4]],0.,5); T.hull(m,C["red"],.018*math.sin(ph*np.pi),5,True)
    return m
def burst(e,seed=5,J=15,K=22,up=.35,spin=1.):
    """one-shot, e 0..1. a white-hot ball with a torn, swirling edge that rips apart into crescents and curling licks. reach ~1.6"""
    m=Mesh(); g=np.random.default_rng(seed); n=8; s=np.linspace(0,1,n); ax=nrm(np.array([.15,1.,.1])*spin)
    grow=1-(1-min(1,e*1.35))**2.6
    # solid heart, gone early
    k=np.clip(1-e/.34,0,1)
    if k>.02:
        r=(.20+.42*grow)*(.35+.65*k); nn=per(np.random.default_rng(seed+9),4)
        for c,o,fl in (("white",0,False),("gold",.10,True),("ember",.2,True)):
            U,V=np.meshgrid(np.arange(12)/12*TAU,np.linspace(.03,np.pi-.03,7)); rr=r*(1+o)*(1+.2*nn(U,V/np.pi,e)); p=np.stack([rr*np.sin(V)*np.cos(U),rr*np.cos(V),rr*np.sin(V)*np.sin(U)],-1).reshape(-1,3); f=grid(12,7,False); a,b,c2=p[f[40]]
            if np.cross(b-a,c2-a).dot(a+b+c2)<0: f=f[:,::-1]
            m.add(p,f[:,::-1] if fl else f,C[c])
    # crescents: lie around the ball, slide outwards, thin away
    for j in range(J):
        z=np.clip(1-2*(j+.5)/J+g.uniform(-.1,.1),-.97,.97); a=j*2.39996+g.uniform(-.4,.4); d=np.array([math.sqrt(1-z*z)*math.cos(a),z,math.sqrt(1-z*z)*math.sin(a)]); life=g.uniform(.62,.95); x=e/life
        if x>=1: continue
        tg=nrm(np.cross(ax,d)); lf=nrm(np.cross(d,tg)); tg=nrm(tg+lf*g.uniform(-.5,.7)); R=(.20+.95*grow*g.uniform(.75,1.15)); arc=g.uniform(1.0,1.7)*(1-.35*x); ang=(s-.45)*arc+e*1.5
        P=(d*np.cos(ang)[:,None]+tg*np.sin(ang)[:,None])*(R*(1+.28*s**2))[:,None]+np.array([0,up*e*e*1.1,0]); w=g.uniform(.17,.29)*(1-x**1.6)*(.55+.45*min(1,e*6)); prof=np.sin(np.clip(s**.75,.02,.985)*np.pi)**.85; prof[-1]=.003
        b=("white","cream","white","gold")[j%4] if x<.30 else ("cream","gold","gold","amber")[j%4] if x<.55 else ("gold","amber","orange","ember")[j%4]
        T=Tongue(P,w*prof*1.1,w*prof*.62,side=nrm(np.cross(d,tg))); quick(m,T,e,w,b,"gold" if x<.4 else "cream","ember" if x<.35 else ("red","deep")[j%2],seed*31+j,nu=6,rimw=.12,linew=.22,strokes=2,pal=("white","cream","orange"))
    # licks torn off the edge
    for j in range(K):
        z=np.clip(1-2*(j+.5)/K+g.uniform(-.15,.15),-.8,.99); a=j*2.39996+1.+g.uniform(-.5,.5); d=nrm(np.array([math.sqrt(1-z*z)*math.cos(a),z+up*.7,math.sqrt(1-z*z)*math.sin(a)])); t0=g.uniform(0,.18); life=g.uniform(.55,.82); x=(e-t0)/life
        if x<=.02 or x>=1: continue
        tg=nrm(np.cross(ax,d)); R0=.25+.85*(1-(1-x)**2.4)*g.uniform(.8,1.2); L=g.uniform(.45,.95)*math.sin(min(1,x*1.15+.12)*np.pi)**.6; w=g.uniform(.05,.10)*(1-x**2)
        P=d*(R0+L*s)[:,None]+tg*(L*(.55*s**1.6+.10*np.sin(TAU*(s-e*1.5)+j)))[:,None]+np.array([0,1.,0])*(up*(e*e+.5*L*s*s))[:,None]; prof=np.sin(np.clip(s**.6,.03,.99)*np.pi)**.8; prof[-1]=.002
        b=("cream","gold","gold","amber")[j%4] if x<.35 else ("gold","amber","orange","ember")[j%4] if x<.65 else ("orange","ember","red","ember")[j%4]
        T=Tongue(P,w*prof*1.2,w*prof*.8,side=tg); quick(m,T,e,w,b,"cream" if j%2 else None,("red","deep")[j%2],seed*57+j,strokes=1,linew=.3)
    return m
if __name__=="__main__":
    im=[render(parts_of(blaze(i/6)),W=560,H=400,scale=112,yaw=.3+i*.2,pitch=.06,center=(0,1.45,0)) for i in (0,2,4)]
    fr=[.05,.13,.22,.33,.46,.6,.74,.88]; r2=[np.hstack([render(parts_of(burst(e,sd,J,K,up,sp)),W=280,H=280,scale=78,yaw=.4,pitch=.1,center=(0,.2,0)) for e in fr]) for sd,J,K,up,sp in ((5,15,22,.35,1.),(8,13,24,.1,-1.))]
    import cv2
    a=np.hstack(im); b=np.vstack(r2); w=max(a.shape[1],b.shape[1]); pad=lambda q:cv2.copyMakeBorder(q,0,0,0,w-q.shape[1],cv2.BORDER_CONSTANT); save("a_blaze2.jpg",np.vstack([pad(a),pad(b)])); print("blaze",blaze(0).tris(),"burst",[burst(e).tris() for e in fr])
