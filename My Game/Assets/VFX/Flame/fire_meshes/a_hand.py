from strand import *
def hand(t,H=3.3,R=.62,seed=5,J=6):
    """fire wrapped around a fist at the origin, licking up"""
    m=Mesh(); g=np.random.default_rng(seed); n=13; s=np.linspace(0,1,n)
    for j in range(J):
        a=j*2.39996+.4; d=(0 if j==0 else R*.62); h=H*(1. if j==0 else g.uniform(.5,.86)); r=R*(1. if j==0 else g.uniform(.5,.72)); ph=g.uniform(0,TAU); ph2=g.uniform(0,TAU); k=g.uniform(.75,1.15); amp=R*(.75 if j==0 else 1.05)
        sway=amp*s**1.35
        x=d*np.cos(a)*(1-.55*s)+sway*np.sin(TAU*(k*s-t)+ph); z=d*np.sin(a)*(1-.55*s)+sway*.75*np.sin(TAU*(k*.9*s-t)+ph2)
        y=-R*(.95 if j==0 else .75)+(h+R*.9)*s+.12*h*s*np.sin(TAU*t+ph)
        prof=np.clip(s*7,0,1)**.55*(1-s)**.85*(1+.22*np.sin(TAU*(1.5*s-t)+ph)); prof[0]=.02; prof[-1]=0.004
        T=Tongue(np.stack([x,y,z],-1),r*prof*1.12,r*prof*.8,side=(np.cos(a),0,np.sin(a)),twist=s*1.6+ph)
        flame(m,T,None,t,r,body=("orange","ember","orange","amber","orange","ember")[j%6],line=("red","red","deep","red","red","deep")[j%6],strokes=(12 if j==0 else 7),seed=seed*100+j,nu=8,accent=(3,"mag") if j==1 else ((2,"mint") if j==4 else None))
    # loose licks breaking off the tips
    for j in range(5):
        ph=(g.uniform()+t)%1.; a=g.uniform(0,TAU); d=R*g.uniform(.2,1.); y0=H*(.55+.62*ph); L=H*.17*math.sin(ph*np.pi)**.8+.01; s2=np.linspace(0,1,6)
        P=np.stack([d*math.cos(a)+.16*np.sin(TAU*(s2*.6-t)+a),y0+L*s2,d*math.sin(a)+.16*np.cos(TAU*(s2*.6-t)+a)],-1); pr=np.sin(np.clip(s2,0.02,.98)*np.pi)**.9*R*.17*math.sin(ph*np.pi)
        T=Tongue(P,pr,pr*.7); T.hull(m,C[("gold","amber","ember")[j%3]],0.,5); T.hull(m,C["red"],R*.045,5,True)
    return m
if __name__=="__main__":
    ims=[]
    for i in range(8):
        m=hand(i/8); ims.append(render(parts_of(m),W=300,H=460,scale=98,yaw=.5,pitch=.1,center=(0,1.35,0)))
    print("tris",m.tris()); save("a_hand.jpg",np.hstack(ims))
