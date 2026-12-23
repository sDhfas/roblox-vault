from strand import *
def arrow(t,L=4.6,H=2.7,D=.62,seed=11):
    """Fuga arrowhead. Tip at x=0 pointing +x; fire sweeps back (-x) and flares into two barbs (+y / -y). z = thickness."""
    m=Mesh(); n=14; s=np.linspace(0,1,n); g=np.random.default_rng(seed)
    # fan of tongues, back to front in z, outermost = the barbs
    V=[(-.10,.0,.70,"ember"),(.52,-.36,.66,"ember"),(-.56,.36,.66,"red"),(.26,.42,.60,"orange"),(-.30,-.42,.60,"orange"),(1.,.05,.56,"orange"),(-1.,-.05,.56,"orange"),(.06,.0,.86,"amber"),(.70,.30,.46,"ember"),(-.72,-.30,.46,"amber")]
    for j,(v,zz,r,body) in enumerate(V):
        ph=g.uniform(0,TAU); out=abs(v)
        ln=L*(1.02-.16*out+.06*math.sin(TAU*t+ph)); e=2.25-.2*out
        x=-ln*(s*.98); y=v*H*(s**e)*(1+.10*np.sin(TAU*(s*.9-t)+ph)*s)
        y=y+ (.42*out*H*np.clip(s-.62,0,1)**1.4*np.sign(v) if out>.7 else 0)          # barbs keep flaring at the ends
        y=y+.22*s**1.5*np.sin(TAU*(1.1*s-t)+ph); z=zz*D*np.sin(np.clip(s*1.1,0,1)*np.pi*.62)+.16*s**1.5*np.cos(TAU*(1.0*s-t)+ph)
        prof=np.clip(s*1.75,0,1)**1.25*(1-s**2.6)**.9; prof[0]=.004; prof[-1]=.004
        R=r*1.12; T=Tongue(np.stack([x,y,z],-1),R*prof*1.05,R*prof*.55,side=(0,1,0))
        flame(m,T,None,t,R,body=body,line="red" if j%3 else "deep",deep=None,strokes=9 if out<.9 else 10,pal=("cream","gold","cream","ember","amber","red"),w=(.07,.2),length=(.25,.55),spin=.25,seed=seed*50+j,rimw=.10 if out<.9 else .17,linew=.13,accent=(4,"mag") if j==4 else ((3,"mint") if j==8 else None),base=.6)
    # the point itself: a solid cream blade
    s2=np.linspace(0,1,7); 
    for sg in (1,-1):
        P=np.stack([.55-2.6*s2,sg*H*1.0*(np.clip(s2*2.6-.55,0,9)/L)**2.05*1.12,np.full(7,.02*sg)],-1); pr=np.sin(np.clip(s2*.94+.05,0,1)*np.pi)**.8*.12; pr[0]=.002; pr[-1]=.002
        T=Tongue(P,pr,pr*.9,side=(0,1,0)); T.hull(m,C["cream"],lambda u,v:.05*np.clip(v*4,0,1),6); T.hull(m,C["amber"],lambda u,v:.10*np.clip(v*4,.02,1),6,True)
    # sparks torn off the barbs
    for j in range(8):
        ph=(g.uniform()+t)%1.; sg=1 if j%2 else -1; x0=-L*(.55+.75*ph); y0=sg*H*(.75+.5*ph)*g.uniform(.6,1.15); k=math.sin(ph*np.pi); s3=np.linspace(0,1,7)
        P=np.stack([x0-.55*k*s3,y0+sg*.22*k*s3+.05*np.sin(TAU*(.6*s3-t)+j),np.full(7,g.uniform(-.3,.3))],-1); pr=np.sin(np.clip(s3,.03,.97)*np.pi)*.10*k+.001
        T=Tongue(P,pr,pr*.7,side=(0,1,0)); T.hull(m,C[("gold","amber","ember","cream")[j%4]],0.,5); T.hull(m,C["red"],.035*k,5,True)
    return m
if __name__=="__main__":
    ims=[]
    for i in range(4):
        m=arrow(i/8); ims.append(render(parts_of(m),W=560,H=520,scale=88,yaw=np.pi,pitch=0,center=(-2.3,0,0)))
    m=arrow(.1); row2=[render(parts_of(m),W=560,H=520,scale=80,yaw=y,pitch=p,center=(-2.3,0,0)) for y,p in ((np.pi+.7,.15),(np.pi+1.3,.2),(np.pi-1.2,.3),(.6,.2))]
    print("tris",m.tris()); save("a_arrow.jpg",np.vstack([np.hstack(ims),np.hstack(row2)]))
