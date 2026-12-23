from strand import *
from a_blaze2 import quick
def spire(t,seed=64):
    """the foot of the column: a jagged concave spire of narrow spikes hugging it. radius 1 = column radius"""
    m=Mesh(); g=np.random.default_rng(seed); n=8; s=np.linspace(0,1,n); i=0
    spec=[(8,.20,3.0,.115,86,.0,("white","cream","white","gold"),"gold","amber"),
          (14,.55,2.3,.105,80,.04,("cream","gold","gold","amber"),"white","ember"),
          (17,.86,1.65,.098,72,.08,("gold","amber","gold","cream","orange"),"cream","red"),
          (17,1.06,1.10,.090,60,.22,("amber","orange","gold","ember"),"cream","deep")]
    for J,r0,L0,w0,el0,up,cols,rim,ln in spec:
        for j in range(J):
            th=TAU*(j+g.uniform(-.42,.42))/J+r0*5; beat=.74+.46*math.sin(TAU*(t+g.uniform()))**2; L=L0*g.uniform(.55,1.3)*beat; w=w0*g.uniform(.65,1.3); el=math.radians(np.clip(el0+g.uniform(-9,9),5,90)); p1=g.uniform(0,TAU)
            o=np.array([math.cos(th),0,-math.sin(th)]); q=np.array([-math.sin(th),0,-math.cos(th)]); d=o*math.cos(el)+np.array([0,math.sin(el),0]); c=g.uniform(-.14,.14)*L
            P=o*r0+np.array([0,-.10,0])+d*(L*s)[:,None]+np.array([0,1.,0])*(up*L*s**2.2)[:,None]+q*(c*s**1.8+.075*L*s*np.sin(TAU*(s*1.1-t)+p1))[:,None]
            prof=np.clip(s*3+.6,0,1)*(1-s)**.95; prof[-1]=.003
            quick(m,Tongue(P,w*prof*1.15,w*prof*.8,side=q),t,w,cols[j%len(cols)],rim,ln,seed*91+i,strokes=2,rimw=.16,linew=.24,pal=("cream","ember","gold","white"),w=(.18,.42)); i+=1
    return m
def skirt(t,seed=66):
    """the ring of ground fire round it: many small curling flames, taller inside. outer edge at radius 1"""
    m=Mesh(); g=np.random.default_rng(seed); n=7; s=np.linspace(0,1,n); J=66
    for j in range(J):
        u=(j+.5)/J; r0=.56+.42*u**.8+g.uniform(-.03,.03); th=j*2.39996+g.uniform(-.25,.25); L=(.46-.27*u)*g.uniform(.6,1.4)*(.8+.35*math.sin(TAU*(t+g.uniform()))**2); w=(.060-.022*u)*g.uniform(.7,1.3); p1=g.uniform(0,TAU)
        o=np.array([math.cos(th),0,-math.sin(th)]); q=np.array([-math.sin(th),0,-math.cos(th)]); lean=g.uniform(-.05,.30)
        P=o*(r0-L*lean*.8)+np.array([0,-.02,0])+o*(L*lean*s)[:,None]+np.array([0,1.,0])*(L*s**1.05)[:,None]+q*(.17*L*np.sin(TAU*(1.05*s-t)+p1)*s)[:,None]+o*(.08*L*np.cos(TAU*(.9*s-t)+p1)*s)[:,None]
        prof=np.clip(.55+s*2.6,0,1)*(1-s)**.75*1.1; prof[-1]=.003
        quick(m,Tongue(P,w*prof*1.15,w*prof*.85,side=q),t,w,("orange","amber","ember","gold","red","orange","ember")[j%7],"cream" if j%3 else "gold",("deep","red")[j%2],seed*77+j,strokes=1,rimw=.15,linew=.22,pal=("cream","gold","ember"))
    for j in range(14): # licks that let go
        ph=(g.uniform()+t)%1.; th=g.uniform(0,TAU); r0=g.uniform(.5,.95); k=math.sin(ph*np.pi); o=np.array([math.cos(th),0,-math.sin(th)]); q=np.array([-math.sin(th),0,-math.cos(th)]); s2=np.linspace(0,1,6)
        P=o*r0+np.array([0,.16+.34*ph,0])+np.array([0,1.,0])*(.10*k*s2)[:,None]+q*(.03*k*np.sin(s2*4+j))[:,None]; pr=np.sin(np.clip(s2,.03,.97)*np.pi)*.018*k+.0004
        T=Tongue(P,pr,pr*.7,side=q); T.hull(m,C[("gold","amber","cream","orange")[j%4]],0.,5); T.hull(m,C["red"],.006*k,5,True)
    return m
def rays(e,seed=18,J=64):
    """needles of light thrown out of the impact, upper half. e 0..1. reach 1"""
    m=Mesh(); g=np.random.default_rng(seed); s=np.array([0,.12,.3,.6,1.])
    for j in range(J):
        z=abs(g.uniform(0,1))**1.4-.01; a=j*2.39996+g.uniform(-.4,.4); h=math.sqrt(max(0,1-z*z)); d=np.array([h*math.cos(a),z,h*math.sin(a)]); L=g.uniform(.35,1.)*(1.1 if j%5==0 else .85); r0=L*(.10+.84*e**1.25); r1=L*(.5+.5*min(1,e*2.4))
        if r1-r0<.03: continue
        w=g.uniform(.004,.011)*(1-e**2.2)*(2.0 if j%8==0 else 1); prof=np.array([.10,1.,.80,.42,.03]); q=nrm(np.cross(d,[.3,.9,.2]))
        T=Tongue(d*(r0+(r1-r0)*s)[:,None],w*prof,w*prof,side=q); T.hull(m,C[("white","cream","white","gold","white","amber")[j%6]],0.,4); T.hull(m,C[("amber","ember","gold")[j%3]],w*.5,4,True)
    return m
if __name__=="__main__":
    from a_column import column
    def comp(i,yaw,pitch,sc,cen,W,H):
        t=i/6; ms=[]
        for k in range(3):
            for p,f,c,v in parts_of(column(t)): ms.append((p+np.array([0,5.*k,0],np.float32),f,c,v))
        ms+=parts_of(spire(t)); ms+=[(p*np.array([1.55,1.05,1.55],np.float32),f,c,v) for p,f,c,v in parts_of(skirt(t))]; return render(ms,W=W,H=H,scale=sc,yaw=yaw,pitch=pitch,center=cen)
    a=np.hstack([comp(i,.3+i,.10,108,(0,2.0,0),560,520) for i in (0,2,4)]); b=np.hstack([render(parts_of(rays(e)),W=420,H=300,scale=200,center=(0,.45,0),pitch=.1) for e in (.08,.32,.6,.84)])
    save("a_foot.jpg",np.vstack([a,b])); print("spire",[spire(i/6).tris() for i in range(6)],"skirt",skirt(0).tris(),"rays",rays(.1).tris())
