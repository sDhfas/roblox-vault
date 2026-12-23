from strand import *
from a_blaze2 import quick
def burst(e,seed=5,up=.8,flat=0.,sw=.5):
    """one-shot, e 0..1. a white-hot heart throws flames out; they stay joined to it, bend upwards at the tips, then the middle hollows out and they tear away.
    dark red outside, orange inside that, yellow and cream at the heart. reach ~1.6"""
    m=Mesh(); g=np.random.default_rng(seed); n=10; s=np.linspace(0,1,n)
    k=math.sin(np.clip(.22+e*2.0,0,1)*np.pi)**.8 if e<.39 else 0
    if k>.05:
        r=.46*k; nn=per(np.random.default_rng(seed+9),4)
        for c,o,fl in (("white",0,False),("cream",.09,True),("gold",.20,True),("ember",.30,True)):
            U,V=np.meshgrid(np.arange(14)/14*TAU,np.linspace(0,np.pi,9)); rr=r*(1+o)*(1+.20*np.sin(V)*nn(U,V/np.pi*1.3,e)); p=np.stack([rr*np.sin(V)*np.cos(U),rr*np.cos(V),rr*np.sin(V)*np.sin(U)],-1).reshape(-1,3); f=grid(14,8,False); a,b,c2=p[f[46]]
            if np.cross(b-a,c2-a).dot(a+b+c2)<0: f=f[:,::-1]
            m.add(p,f[:,::-1] if fl else f,C[c])
    # layer: count, reach, half width, delay, colours when hot / warm / cold, line
    lay=[(9,(1.05,1.6),(.115,.17),0.,(("amber","gold"),("ember","orange"),("red","ember")),"deep"),
         (11,(.8,1.2),(.10,.15),.03,(("gold","cream"),("orange","amber"),("ember","orange")),"red"),
         (9,(.45,.85),(.10,.14),.05,(("cream","white"),("gold","cream"),("amber","orange")),"ember"),
         (12,(.9,1.75),(.035,.06),.02,(("cream","gold"),("gold","amber"),("ember","red")),None)]
    i=0
    for li,(J,Ls,ws,dl,cols,ln) in enumerate(lay):
        for j in range(J):
            i+=1; z=1-(j+.5)/J*(1.35-flat)+g.uniform(-.1,.1); z=np.clip(z,-.55,.985); a=(j*2.39996+li*1.3)+g.uniform(-.5,.5); h=math.sqrt(1-z*z); o=np.array([math.cos(a),0,math.sin(a)]); d=o*h+np.array([0,z,0]); q=np.array([-math.sin(a),0,math.cos(a)])
            L=g.uniform(*Ls); life=g.uniform(.72,1.); x=np.clip((e-dl)/life,0,1)
            if x<=.01: continue
            out=1-(1-min(1,x*1.02))**4.2; head=.16+L*out; base=.06+L*.93*np.clip((x-.34)/.66,0,1)**1.35; thin=(1-x**2.2)
            if thin<.05 or head-base<.04: continue
            rr=base+(head-base)*s; bend=up*g.uniform(.55,1.1)*(1-.55*max(z,0)); swl=sw*g.uniform(.4,1.2)*(1 if g.uniform()<.8 else -1)
            wav=.085*np.sin(TAU*(1.15*s-e*2.2)+i*1.7)*s*(.6+.8*x)
            P=d*rr[:,None]*(1-.10*rr[:,None]*h)+np.array([0,1.,0])*(bend*h*rr**2.1*.52+.35*x*x*s)[:,None]+q*(swl*rr**1.8*.42+wav)[:,None]
            w=g.uniform(*ws)*thin*(.5+.5*min(1,x*5)); at0=base<.12
            prof=(np.clip(.45+s*2.2,0,1)*(1-s)**.8*1.15*(1+.18*np.sin(TAU*(1.3*s-e*2)+i))) if at0 else np.sin(np.clip(s**.7,.03,.985)*np.pi)**.8; prof[-1]=.002
            T=Tongue(P,w*prof*1.15,w*prof*.75,side=q); pal=cols[0 if x<.16 else 1 if x<.48 else 2]; b=pal[j%2]
            if ln: quick(m,T,e,w,b,"cream" if (j+li)%3 else "gold",ln,seed*41+i,nu=6,rimw=.13,linew=.24,strokes=2,pal=("cream","gold","ember"))
            else: T.hull(m,C[b],0.,5); T.hull(m,C["red"],w*.35,5,True)
    return m
if __name__=="__main__":
    fr=[.04,.11,.19,.29,.41,.55,.70,.85]; r2=[np.hstack([render(parts_of(burst(e,sd,u,fl,sw)),W=280,H=300,scale=82,yaw=.4,pitch=.1,center=(0,.45,0)) for e in fr]) for sd,u,fl,sw in ((5,.8,0,.5),(8,1.2,.5,.8),(21,.3,-.3,.9))]
    save("a_burst3.jpg",np.vstack(r2)); print([burst(e).tris() for e in fr])
