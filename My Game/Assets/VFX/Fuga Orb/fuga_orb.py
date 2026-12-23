# fuga_orb.py (2026-12-22) -- three new drawings for the wind-up of Flame Arrow, made with the same brushes as the rest of the fire (strand.py, firelib.py,
# not changed): Orb = the giant ball between his hands, Bolt = the arrow of light (the picture he sent), Swirl = the fire that circles him on the floor.
# Everything is periodic in t (0..1), so the drawings loop.
from strand import *
from a_blaze2 import quick
def ball_of(m,r,shells,seed,t,amp=.16,nu=14,nv=9):
    nn=per(np.random.default_rng(seed),4)
    for c,o,fl in shells:
        U,V=np.meshgrid(np.arange(nu)/nu*TAU,np.linspace(.03,np.pi-.03,nv)); rr=r*(1+o)*(1+amp*np.sin(V)*nn(U,V/np.pi*1.3,t)); p=np.stack([rr*np.sin(V)*np.cos(U),rr*np.cos(V),rr*np.sin(V)*np.sin(U)],-1).reshape(-1,3); f=grid(nu,nv,False); a,b,c2=p[f[nu*4]]
        if np.cross(b-a,c2-a).dot(a+b+c2)<0: f=f[:,::-1]
        m.add(p,f[:,::-1] if fl else f,C[c])
def orb(t,seed=17):
    """radius 1. a white heart, wrapped in crescents of fire that all run the same way round it, licks rising off the top, a dark torn edge"""
    m=Mesh(); g=np.random.default_rng(seed); n=8; s=np.linspace(0,1,n); ax=nrm(np.array([.38,1.,.22]))
    ball_of(m,.60,(("white",0,False),("cream",.07,True),("gold",.16,True),("orange",.26,True)),seed+9,t)
    # count, radius, half width, arc, colours, rim, line
    for li,(J,R0,w0,arc0,cols,rim,ln) in enumerate(((8,.72,.20,1.75,("gold","amber","gold"),"cream","ember"),(11,.86,.20,1.6,("orange","amber","ember"),"cream","red"),(9,1.0,.16,1.4,("ember","red","orange"),"gold","deep"))):
        for j in range(J):
            z=np.clip(1-2*(j+.5)/J+g.uniform(-.08,.08),-.96,.96); a=j*2.39996+li*1.1+g.uniform(-.3,.3); ph=(g.uniform()+t)%1.; k=math.sin(ph*np.pi)**.55; d0=np.array([math.sqrt(1-z*z)*math.cos(a),z,math.sqrt(1-z*z)*math.sin(a)])
            # runs round the axis while it lives
            tg=nrm(np.cross(ax,d0)); lf=nrm(np.cross(d0,tg)); tg=nrm(tg+lf*g.uniform(-.25,.45)); arc=arc0*g.uniform(.8,1.2); an=(s-.5)*arc+(ph-.5)*2.1; R=R0*g.uniform(.96,1.05)
            P=(d0*np.cos(an)[:,None]+tg*np.sin(an)[:,None])*(R*(1+.16*s**2.2))[:,None]; w=w0*g.uniform(.8,1.2)*k+.004; prof=np.sin(np.clip(s**.8,.02,.985)*np.pi)**.8; prof[-1]=.003
            T=Tongue(P,w*prof*1.15,w*prof*.5,side=nrm(np.cross(d0,tg))); quick(m,T,t,w,cols[j%3],rim,ln,seed*31+li*50+j,nu=5,rimw=.13,linew=.24,strokes=1,pal=("cream","gold","ember"))
    # licks: they leave the surface, are dragged along and bend upwards
    for j in range(13):
        z=np.clip(1-1.35*(j+.5)/13+g.uniform(-.1,.1),-.35,.97); a=j*2.39996+.8+g.uniform(-.4,.4); ph=(g.uniform()+t)%1.; k=math.sin(ph*np.pi)**.7; d=np.array([math.sqrt(1-z*z)*math.cos(a),z,math.sqrt(1-z*z)*math.sin(a)]); tg=nrm(np.cross(ax,d)); L=g.uniform(.45,.95)*(.35+.65*k)
        rr=.74+.10*ph+L*s*.70; sw=.55*g.uniform(.6,1.2)
        P=d*rr[:,None]+tg*((sw*(s**1.4)+ph*.5)*L*1.2)[:,None]+np.array([0,1.,0])*(L*.75*s**1.7)[:,None]+tg*(.05*np.sin(TAU*(1.2*s-t)+j)*s)[:,None]; w=g.uniform(.10,.15)*k+.003; prof=np.clip(.7+s*1.6,0,1)*(1-s)**.95*1.2; prof[-1]=.003
        T=Tongue(P,w*prof*1.1,w*prof*.8,side=tg); quick(m,T,t,w,("orange","ember","amber","red")[j%4],"cream" if j%3 else "gold",("red","deep")[j%2],seed*77+j,nu=5,rimw=.13,linew=.24,strokes=1,pal=("cream","gold","ember"))
    for j in range(9):          # sparks torn off
        ph=(g.uniform()+t)%1.; a=g.uniform(0,TAU); y0=g.uniform(-.3,.9)+ph*.8; r=1.05+.35*ph; k=math.sin(ph*np.pi); s2=np.linspace(0,1,6); P=np.stack([(r+.05*s2)*np.cos(a+s2*.22),y0+.20*s2,(r+.05*s2)*np.sin(a+s2*.22)],-1); pr=np.sin(np.clip(s2,.03,.97)*np.pi)*.045*k+.001
        T=Tongue(P,pr,pr*.7); T.hull(m,C[("gold","amber","ember")[j%3]],0.,5); T.hull(m,C["red"],.02*k,5,True)
    return m
def bolt(t,seed=5):
    """an arrow drawn with light. tip at x = 0 pointing +x, like Arrow. white inside, gold and orange round it, no dark line. y / z = its barbs"""
    m=Mesh(); g=np.random.default_rng(seed)
    def beam(P,r,layers,side,nu=7):
        for c,o,fl in layers: T=Tongue(P,r,r,side=side); T.hull(m,C[c],(lambda u,v,o=o:o*np.clip(v*9,.15,1)*np.clip((1-v)*4,.05,1)),nu,fl)
    n=12; s=np.linspace(0,1,n)**1.25; x=.26-5.4*s; wob=.05*np.sin(TAU*(1.3*s-t))*s; prof=np.clip(s*11,0,1)**.8*(1-.72*s)*(1-s**9); prof[0]=.004; prof[-1]=.004
    beam(np.stack([x,wob,.05*np.cos(TAU*(1.1*s-t))*s],-1),.17*prof,(("white",0,False),("cream",.045,True),("gold",.10,True),("orange",.165,True)),(0,1,0))
    for q,(dy,dz,k) in enumerate(((1,0,1.),(-1,0,.92),(0,1,.66),(0,-1,.66))):
        n=11; s=np.linspace(0,1,n); L=(2.95+.12*math.sin(TAU*t+q))*k; b=s*L; out=.78*b*(1-.045*b)+.10*np.sin(TAU*(1.1*s-t)+q)*s**2; back=.66*b+.10*b*b/L
        P=np.stack([.20-back,dy*out,dz*out],-1); prof=np.clip(s*3.6,0,1)**.75*(1-s)**.58*1.06; prof[0]=.006; prof[-1]=.003
        beam(P,.155*k*prof,(("white",0,False),("cream",.04,True),("gold",.09,True),("orange",.15,True)),(0,dz,dy) if dz else (0,0,1))
        # a small flame blown off the end of each barb, as in the picture
        for j in range(3):
            s2=np.linspace(0,1,7); ph=(g.uniform()+t)%1.; e=P[-1]*(.86+.05*j)+np.array([-.2*ph,0,0]); Lf=(.75+.3*j)*k*(.5+.5*math.sin(ph*np.pi)); d=np.array([-.93,dy*.40,dz*.40]); w=.10*k*(1-.2*j)
            Q=e+d*(Lf*s2)[:,None]+np.array([0,dz,dy])*(.12*np.sin(TAU*(s2-t)+j*2)*s2)[:,None]; pr=np.clip(.3+s2*2.4,0,1)*(1-s2)**.9; pr[-1]=.003
            T=Tongue(Q,w*pr,w*pr*.7,side=(0,dy,dz)); T.hull(m,C[("gold","amber","orange")[j]],0.,6); T.hull(m,C[("orange","ember","red")[j]],w*.4,6,True)
    # threads of light streaming back
    for j in range(12):
        ph=(g.uniform()+t)%1.; a=g.uniform(0,TAU); r=.18+.55*ph*g.uniform(.5,1.2); x0=-.6-4.2*ph; L=1.5*math.sin(ph*np.pi)+.05; s2=np.linspace(0,1,8); rr=r+.12*np.sin(TAU*(s2*.8-t)+j)
        P=np.stack([x0-L*s2,rr*np.cos(a+s2*.7),rr*np.sin(a+s2*.7)],-1); pr=np.sin(np.clip(s2,.03,.97)*np.pi)*.035*math.sin(ph*np.pi)+.001; T=Tongue(P,pr,pr); T.hull(m,C[("cream","gold","amber")[j%3]],0.,5); T.hull(m,C["orange"],.022*math.sin(ph*np.pi),5,True)
    return m
def swirl(t,seed=8):
    """lies on the floor (y = 0), radius 1: three broad crescents chasing each other round him and thin streaks flung off outside them. one loop = a third of a turn"""
    m=Mesh(); g=np.random.default_rng(seed); n=13; s=np.linspace(0,1,n)
    def arc(a0,span,r0,r1,w,h,cols,y=.05,p=.75):
        a=a0+span*s; r=r0+(r1-r0)*s; P=np.stack([r*np.cos(a),np.full(n,y)+.015*np.sin(a*3),r*np.sin(a)],-1); prof=np.sin(np.clip(s**p,.012,.99)*np.pi)**.85; prof[-1]=.003
        for c,o,fl in cols: T=Tongue(P,w*prof,h*prof+.002,side=(math.cos(a0),0,math.sin(a0))); T.hull(m,C[c],(lambda u,v,o=o:o*np.clip(v*6,.1,1)*np.clip((1-v)*5,.05,1)),6,fl)
    for k in range(3):
        b=TAU*(k+t)/3
        arc(b,2.25,1.06,.80,.085,.035,(("cream",0,False),("gold",.028,True),("orange",.062,True)))
        arc(b+.95,1.55,.70,.50,.050,.028,(("cream",0,False),("gold",.022,True),("orange",.048,True)),y=.09)
        arc(b+.35,1.75,1.26,1.12,.030,.018,(("gold",0,False),("orange",.024,True)),y=.04)
    for j in range(11):          # streaks
        ph=(g.uniform()+t)%1.; a0=g.uniform(0,TAU)+ph*1.7; k=math.sin(ph*np.pi); r=g.uniform(1.25,1.9)+.25*ph
        arc(a0,g.uniform(.45,1.1),r,r+g.uniform(.05,.30),.016*k+.001,.012*k+.001,(("gold" if j%2 else "amber",0,False),("ember",.016*k,True)),y=.05+.10*g.uniform()*k)
    return m
if __name__=="__main__":
    a=[render(parts_of(orb(i/8)),W=330,H=330,scale=112,yaw=.5,pitch=.15,center=(0,.12,0)) for i in (0,2,4,6)]; b=[render(parts_of(bolt(i/6)),W=440,H=330,scale=66,yaw=y,pitch=p,center=(-2.4,0,0)) for i,(y,p) in enumerate(((np.pi,0),(np.pi+.6,.2),(np.pi+1.2,.25)))]; c=[render(parts_of(swirl(i/6)),W=440,H=330,scale=100,yaw=.3,pitch=.75) for i in range(3)]
    print("tris orb",orb(.1).tris(),"bolt",bolt(.1).tris(),"swirl",swirl(.1).tris()); save("/tmp/w/orb.jpg",np.vstack([np.hstack(a),np.hstack(b),np.hstack(c)]))
