from strand import *
def braid(t,H=2.6,R=.42,K=6,seed=21):
    """fire pulled into a rope between two palms: y 0 (lower palm) .. H (upper palm)"""
    m=Mesh(); g=np.random.default_rng(seed); n=15; s=np.linspace(0,1,n); cols=["red","orange","ember","deep","amber","orange"]; pr0=[1.,.95,.9,1.05,.72,.85]
    for j in range(K):
        a0=TAU*j/K; tw=TAU*1.15*s+a0+TAU*t*1.; rr=R*(.56+.16*np.sin(TAU*(1.5*s-t)+j*2.1))*(1-.25*np.sin(np.pi*s))+R*.35*(np.clip(.18-s,0,1)+np.clip(s-.82,0,1))*3
        P=np.stack([rr*np.cos(tw),H*(-.03+1.06*s),rr*np.sin(tw)],-1); prof=(.72+.28*np.sin(TAU*(1.*s-t)+j*1.7))*np.clip(s*9,.12,1)**.6*np.clip((1-s)*9,.12,1)**.6
        r=R*.62*pr0[j]; T=Tongue(P,r*prof,r*prof*.72,side=(math.cos(a0),0,math.sin(a0)))
        flame(m,T,None,t,r,body=cols[j],line="deep" if j%2 else "red",strokes=9,seed=seed*30+j,nu=7,w=(.12,.34),length=(.18,.42),spin=.35,rimw=.09,linew=.15,accent=(2,"mint") if j==1 else ((2,"mag") if j==3 else None),base=.8)
    for j in range(7): # licks peeling off the rope
        ph=(g.uniform()+t)%1.; a=g.uniform(0,TAU)+ph*1.2; y0=H*g.uniform(.05,.75)+ph*.6; k=math.sin(ph*np.pi); s2=np.linspace(0,1,6); d=R*(.95+.75*ph)
        P=np.stack([d*np.cos(a+.5*s2),y0+.75*k*s2,d*np.sin(a+.5*s2)],-1); pr=np.sin(np.clip(s2,.03,.97)*np.pi)**.8*.10*k+.001
        T=Tongue(P,pr,pr*.6); T.hull(m,C[("cream","gold","ember","amber")[j%4]],0.,5); T.hull(m,C["red"],.03*k,5,True)
    return m
def stream(t,L=11.,R=.95,seed=31,J=9):
    """fire streaming back along -x from the origin (comet tail of the arrow, flame behind the drawing hand)"""
    m=Mesh(); g=np.random.default_rng(seed); n=16; s=np.linspace(0,1,n)
    for j in range(J):
        a=j*2.39996; d=0 if j==0 else R*g.uniform(.35,.8); ln=L*(1 if j==0 else g.uniform(.5,.95)); r=R*(.95 if j==0 else g.uniform(.42,.7)); p1,p2=g.uniform(0,TAU,2); k=g.uniform(1.4,2.2); amp=R*(.55 if j==0 else .8)
        x=-ln*s; y=d*math.sin(a)*(1+.5*s)+amp*s**1.2*np.sin(TAU*(k*s-2*t)+p1)+.5*s**1.6; z=d*math.cos(a)*(1+.5*s)+amp*.8*s**1.2*np.sin(TAU*(k*.92*s-2*t)+p2)
        prof=np.clip(s*6,0,1)**.7*(1-s)**.75*(1+.2*np.sin(TAU*(2*s-2*t)+p1)); prof[0]=.03; prof[-1]=.003
        T=Tongue(np.stack([x,y,z],-1),r*prof,r*prof*.8,side=(0,1,0),twist=s*1.5+p1)
        flame(m,T,None,t,r,body=("amber","ember","orange","red","orange","ember","amber","ember","orange")[j%9],line=("red","deep")[j%2],strokes=12 if j==0 else 7,seed=seed*40+j,nu=7,length=(.14,.34),speed=2,spin=.4,accent=(3,"mag") if j==2 else None)
    for j in range(10):
        ph=(g.uniform()+t*2)%1.; a=g.uniform(0,TAU); d=R*g.uniform(.6,1.7); x0=-L*(.25+.85*ph); k=math.sin(ph*np.pi); s2=np.linspace(0,1,7)
        P=np.stack([x0-1.1*k*s2,d*math.sin(a)+.7*ph+.09*np.sin(TAU*(.6*s2-t)+j),d*math.cos(a)+np.zeros(7)],-1); pr=np.sin(np.clip(s2,.03,.97)*np.pi)**.8*.15*k+.001
        T=Tongue(P,pr,pr*.7,side=(0,1,0)); T.hull(m,C[("gold","amber","ember","cream")[j%4]],0.,5); T.hull(m,C["red"],.045*k,5,True)
    return m
def ground(t,W=2.6,H=3.6,seed=41,J=9):
    """a patch of burning ground: tongues of different height in an ellipse, base at y=0"""
    m=Mesh(); g=np.random.default_rng(seed); n=11; s=np.linspace(0,1,n)
    for j in range(J):
        a=j*2.39996+.3; d=W*math.sqrt((j+.3)/J); h=H*(1.05-.6*(d/W)**1.4)*g.uniform(.75,1.1); r=.62*g.uniform(.8,1.15)*(1.1-.35*d/W); p1,p2=g.uniform(0,TAU,2); k=g.uniform(.7,1.05); puls=1+.14*math.sin(TAU*t+p1)
        x=d*math.cos(a)*(1-.35*s)+.5*s**1.3*np.sin(TAU*(k*s-t)+p1); z=d*math.sin(a)*(1-.35*s)*.75+.4*s**1.3*np.sin(TAU*(k*.9*s-t)+p2); y=-.12+h*puls*s
        prof=np.clip(s*5+.55,0,1)*(1-s)**.8*(1+.2*np.sin(TAU*(1.3*s-t)+p1)); prof[-1]=.003
        T=Tongue(np.stack([x,y,z],-1),r*prof,r*prof*.8,side=(math.cos(a),0,math.sin(a)),twist=s*1.2+p1)
        flame(m,T,None,t,r,body=("orange","ember","amber","red","orange","ember")[j%6],line=("red","deep")[j%2],strokes=6,seed=seed*60+j,nu=7,accent=(2,"mag") if j==4 else None)
    for j in range(6):
        ph=(g.uniform()+t)%1.; a=g.uniform(0,TAU); d=W*.7*g.uniform(0,1); y0=H*(.45+.75*ph); k=math.sin(ph*np.pi); s2=np.linspace(0,1,7)
        P=np.stack([d*math.cos(a)*.6+.1*np.sin(TAU*(s2*.5-t)+j),y0+.6*k*s2,d*math.sin(a)*.5+np.zeros(7)],-1); pr=np.sin(np.clip(s2,.03,.97)*np.pi)**.8*.12*k+.001
        T=Tongue(P,pr,pr*.7); T.hull(m,C[("gold","amber","ember")[j%3]],0.,5); T.hull(m,C["red"],.035*k,5,True)
    return m
if __name__=="__main__":
    a=[render(parts_of(braid(i/8)),W=260,H=460,scale=125,yaw=.4,pitch=.05,center=(0,1.3,0)) for i in range(4)]+[render(parts_of(ground(i/8)),W=360,H=460,scale=78,yaw=.4,pitch=.15,center=(0,1.9,0)) for i in range(3)]
    b=[render(parts_of(stream(i/8)),W=1060,H=300,scale=82,yaw=np.pi,pitch=.05,center=(-5.6,.3,0)) for i in (0,2)]
    save("a_rest1.jpg",np.hstack(a)); save("a_rest2.jpg",np.vstack(b)); print("braid",braid(0).tris(),"stream",stream(0).tris(),"ground",ground(0).tris())
