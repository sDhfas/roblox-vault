from strand import *
def burst(e,seed=71,J=26,upb=.25):
    """one-shot fire burst, e 0..1: a white-hot knot throws out long curling tongues that tear loose and thin away. reach ~1.5"""
    m=Mesh(); g=np.random.default_rng(seed); n=11; s=np.linspace(0,1,n)
    cr=.40*math.sin(np.clip(e*2.1+.16,0,1)*np.pi)**.8
    if cr>.04:
        for q,(c,o,fl) in enumerate((("white",0,False),("gold",.16,True),("ember",.34,True),("deep",.46,True))):
            nn=per(np.random.default_rng(seed+9),4); U,V=np.meshgrid(np.arange(14)/14*TAU,np.linspace(.02,np.pi-.02,9)); r=cr*(1+o)*(1+.24*nn(U,V/np.pi*1.2,e))
            p=np.stack([r*np.sin(V)*np.cos(U),r*np.cos(V),r*np.sin(V)*np.sin(U)],-1).reshape(-1,3); f=grid(14,9,False); a,b,c2=p[f[60]]
            if np.cross(b-a,c2-a).dot(a+b+c2)<0: f=f[:,::-1]
            m.add(p,f[:,::-1] if fl else f,C[c])
    for j in range(J):
        z=1-2*(j+.5)/J+g.uniform(-.12,.12); z=np.clip(z,-1,1); a=j*2.39996+g.uniform(-.5,.5); d=np.array([math.sqrt(1-z*z)*math.cos(a),z+upb,math.sqrt(1-z*z)*math.sin(a)]); d/=np.linalg.norm(d)
        q=nrm(np.cross(d,g.normal(size=3))); big=j%3==0; L=g.uniform(1.15,1.6) if big else g.uniform(.6,1.05); late=g.uniform(.7,1.)
        x=np.clip(e/late,0,1); head=.12+L*(1-(1-x)**3.2); base=.05+L*np.clip((x-.3)/.7,0,1)**1.7*.94; k=(1-x**2.6)
        if k<.06 or head-base<.05: continue
        rr=base+(head-base)*s; curl=g.uniform(-.75,.75); wav=.10*np.sin(TAU*(1.1*s-e*1.6)+j)*s
        P=d*rr[:,None]+q*(curl*rr**1.7*.5+wav)[:,None]+np.array([0,1,0])*(.30*x*x*rr*s)[:,None]
        r=(g.uniform(.13,.19) if big else g.uniform(.07,.12))*(.35+.65*k); prof=np.clip(s*4,0,1)**.7*(1-s)**.9*1.25 if base<.12 else np.sin(np.clip(s**.8,.02,.98)*np.pi)**.9; prof[-1]=.002; prof[0]=max(prof[0],.01)
        T=Tongue(P,r*prof*1.2,r*prof*.75,side=q); hot=1-x; b=("cream","gold","amber")[j%3] if hot>.7 else ("gold","amber","orange","ember")[j%4] if hot>.35 else ("orange","ember","red","ember")[j%4]
        flame(m,T,None,e,r,body=b,line=("red","deep")[j%2] if hot<.7 else "ember",strokes=3 if big else 2,seed=seed*20+j,nu=6,ns=5,w=(.12,.3),linew=.26,rimw=.15)
    return m
if __name__=="__main__":
    fr=[.05,.12,.21,.32,.44,.57,.7,.84]; save("a_burst.jpg",np.vstack([np.hstack([render(parts_of(burst(e,sd,J,u)),W=290,H=290,scale=88,yaw=.4,pitch=.1,center=(0,.25,0)) for e in fr]) for sd,J,u in ((71,26,.25),(77,30,.5))])); print([burst(e).tris() for e in fr])
