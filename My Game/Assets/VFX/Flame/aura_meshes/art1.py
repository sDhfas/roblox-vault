from auralib import *
G=np.random.default_rng
A=lambda:Art()
# ------------------------------------------------------------ Zenin
BRASS=R((240,190,78),.6,(60,20,20)); COPPER=R((226,110,62),.55,(50,10,20)); MINT=(150,255,214); MINTD=(40,170,140)
def Round():
    a=A(); q=lambda g:tf(g,(0,0,.45),(-90,0,0))
    a.solid(q(lathe([(0,0),(.2,0),(.2,.07),(.16,.08),(.16,.56),(0,.56)],14)),BRASS,INK,.028); a.solid(q(lathe([(0,.55),(.135,.55),(.13,.72),(.095,.88),(.045,.97),(0,.99)],14)),COPPER,INK,.028)
    a.raw(q(annulus(.05,.09,14,-.004)),INK); return a
def line3(a,P,r=.026,c=MINT,n=4,closed=False): a.raw(tube(P,r,n,closed,None if not closed else (0,0,1)),c); return a
def Cyl():
    a=A(); th=np.arange(30)/30*TAU
    for z in (-.42,.42):
        a.raw(tube(np.stack([np.cos(th),np.sin(th),np.full(30,z)],-1),.034,4,True,(0,0,1)),MINT); a.raw(tube(np.stack([.2*np.cos(th[::3]),.2*np.sin(th[::3]),np.full(10,z)],-1),.03,4,True,(0,0,1)),MINTD)
        for k in range(6):
            b=k*TAU/6; u=np.arange(12)/12*TAU; a.raw(tube(np.stack([.62*np.cos(b)+.26*np.cos(u),.62*np.sin(b)+.26*np.sin(u),np.full(12,z)],-1),.026,4,True,(0,0,1)),MINT if z<0 else MINTD)
    for k in range(6):
        b=(k+.5)*TAU/6; line3(a,[[math.cos(b),math.sin(b),-.42],[math.cos(b),math.sin(b),.42]],.03,MINT)
        b=k*TAU/6; a.raw(tube([[.88*math.cos(b),.88*math.sin(b),-.42],[.88*math.cos(b),.88*math.sin(b),.42]],.018,4),MINTD)
    return a
def WireGun():
    a=A(); m=lambda uv,x=0.:np.array([[x,v,-u] for u,v in uv]); bub=[(1.55,.32),(1.55,.5),(1.36,.5),(1.33,.58),(1.25,.51),(.25,.53),(.05,.61),(-.12,.61),(-.3,.5),(-.4,.66),(-.5,.62),(-.44,.42),(-.38,.2),(-.56,-.3),(-.66,-.72),(-.34,-.82),(-.22,-.74),(-.12,-.3),(0,-.06),(.12,-.12),(.32,-.13),(.43,-.03),(.43,.12),(.62,.16),(.62,.32)]
    for x in (-.09,.09): a.raw(tube(m(bub,x),.024,4,True,(1,0,0)),MINT)
    for u,v in bub[::3]: a.raw(tube([[-.09,v,-u],[.09,v,-u]],.016,4),MINTD)
    for x in (-.17,.17):
        a.raw(tube(m([(.0,.14),(.56,.14),(.56,.54),(0,.54)],x),.024,4,True,(1,0,0)),MINT)
        for v in (.27,.41): a.raw(tube(m([(.0,v),(.56,v)],x),.016,4),MINTD)
    a.raw(tube(m([(.1,.0),(.16,-.02),(.17,.08)],0),.02,4),MINT); return a
STONE=R((150,154,172),.45,(20,20,56)); COB=(96,160,255)
def crk(k,w,c=COB,hot=(200,226,255)):
    def paint(p,n,b,col):
        v=np.sin(k*p[:,0]+1.7*np.sin(k*.8*p[:,1]+1.))+np.sin(k*.9*p[:,1]+1.4*np.sin(k*.7*p[:,2]))+.6*np.sin(k*1.3*p[:,2]+p[:,0]*3); m=np.abs(v)<w; col[m]=c; col[np.abs(v)<w*.35]=hot; return col
    return paint
def Fist(sg=1):
    fx=[-.42,-.14,.14,.42]
    def d(P):
        palm=bx(P,(0,.02,.16),(.55,.4,.42),.14); f=[bx(P,(x,.06-.03*abs(x),-.42),(.128,.34,.2),.09) for x in fx]; g=[bx(P,(x,-.22,-.24),(.12,.15,.24),.08) for x in fx]
        th=SU(.05,cap(P,(-.62*sg,-.08,.2),(-.52*sg,-.36,-.26),.17,.15),cap(P,(-.52*sg,-.36,-.26),(-.12*sg,-.42,-.44),.15,.13)); wr=cap(P,(0,.02,.5),(0,.02,1.05),.37,.44)
        return np.minimum(SU(.04,SU(.035,*f,*g),palm,wr),th)
    a=A().solid(sdf(d,(-.95,-.75,-.8),(.95,.6,1.6),.042,1500),STONE,INK,.035,crk(4.2,.13)); g=G(3)
    for i in range(7): # broken wrist
        b=i*TAU/7; a.solid(tf(cone(.13,g.uniform(.25,.5),5),(.3*math.cos(b),.02+.3*math.sin(b),1.3),(90,0,g.uniform(-20,20))),STONE,INK,.03)
    return a
def Rock(seed,ramp=STONE,ink=INK,glow=None,k=5.):
    g=G(seed); p=g.normal(size=(17,3)); p=p/np.linalg.norm(p,axis=1,keepdims=True)*g.uniform(.72,1.,(17,1))*np.array([1.,.72,.86])*.5; gm=hull_of(p); a=A().solid(gm,ramp,ink,.035)
    if glow:
        q,f=gm; E={tuple(sorted((t[i],t[(i+1)%3]))) for t in f for i in range(3)}; E=sorted(E); n=vn(q,f)
        for e in g.permutation(len(E))[:len(E)//2]: u,v=E[e]; pu,pv=q[u]+n[u]*.012,q[v]+n[v]*.012; m=(pu+pv)/2+g.normal(size=3)*.02; a.raw(tube([pu,m,pv],[.008,.03,.008],4),glow[0]); a.raw(tube([pu+n[u]*.012,m+(n[u]+n[v])*.012,pv+n[v]*.012],[.004,.014,.004],4),glow[1])
    return a
STEEL=R((206,216,232),.7,(40,50,90)); GRN=R((38,92,74),.4,(8,16,24)); GOLD=R((240,192,76),.6,(70,24,16))
def Katana():
    a=A(); t=np.linspace(0,1,13); y=.02+2.5*t; c=.2*t**2; w=.105-.018*t; L=np.stack([c-w*.55,y],-1); Rr=np.stack([c+w*.75,y],-1); tip=[[c[-1]+.0,2.78]]; poly=np.vstack([L,tip,Rr[::-1]])
    a.solid(prism(poly,.05),STEEL,INK,.022); 
    for z in (-.034,.034): wv=.02*np.sin(np.arange(13)*2.1); a.raw(sheet(np.vstack([np.stack([c+w*.18+wv,y],-1),tip,Rr[::-1]]),z,"xy"),WHITE)
    a.solid(lathe([(0,-.03),(.2,-.03),(.215,0),(.2,.03),(0,.03)],12),GOLD,INK,.02); a.solid(tf(lathe([(0,-.8),(.075,-.8),(.068,-.4),(.07,-.02),(0,-.02)],8),s=(1,1,.7)),GRN,INK,.02)
    for k in range(7):
        for z in (-.056,.056): a.raw(tf(sheet([(0,-.045),(.034,0),(0,.045),(-.034,0)],0,"xy"),(0,-.1-.1*k,z)),(236,232,214))
    a.solid(tf(lathe([(0,-.86),(.085,-.86),(.085,-.79),(0,-.79)],8),s=(1,1,.75)),GOLD,INK,.018); return a
def Saya():
    a=A(); t=np.linspace(0,1,13); y=2.55*t; c=.2*t**2; w=.13-.02*t; poly=np.vstack([np.stack([c-w*.7,y],-1),[[c[-1],2.68]],np.stack([c+w*.8,y],-1)[::-1]]); a.solid(prism(poly,.12),R((38,30,58),.45,(6,4,14)),INK,.024)
    for yy,h in ((.03,.09),(.5,.07),(2.5,.12)): a.solid(box(.29,h,.17,(.2*(yy/2.55)**2+.005,yy,0)),GOLD,INK,.014)
    P=np.array([[-.13,.56,.02],[-.3,.4,.05],[-.34,.1,.02],[-.26,-.2,.05],[-.3,-.42,0]]); a.solid(tube(P,.03,5),R((220,60,60)),INK,.014); return a
def Steam(k,n=4):
    a=A(); g=G(11)
    for j in range(13):
        ph=(g.uniform()+k/n)%1.; an=j*2.39996+g.uniform(-.2,.2); r=g.uniform(1.,1.45); L=g.uniform(.7,1.6); y0=-.2+3.*ph; q=np.linspace(0,1,9); th=an+.55*q*(1 if j%2 else -1); e=math.sin(ph*math.pi)**.7; rr=r+.12*np.sin(q*5+an)
        P=np.stack([rr*np.cos(th),y0+L*q,rr*np.sin(th)],-1); tg=np.stack([-np.sin(th),np.zeros(9),np.cos(th)],-1); a.raw(ribbon(P,tg,lens(9,(.12 if j%3==0 else .055)*e+.002,peak=.35)),(WHITE,(214,224,236),(150,164,184))[j%3])
        if j%3==0: rad=np.stack([np.cos(th),np.zeros(9),np.sin(th)],-1); a.raw(ribbon(P-rad*.02+tg*.05*e,tg,lens(9,.03*e+.001,peak=.5)),(96,110,136))
    return a
def Crack(seed=5,core=INK,rim=WHITE,B=8,mid=None):
    a=A(); g=G(seed)
    for lay,(c,k,y) in enumerate(((rim,1.,0.),)+(((mid,.68,.008),) if mid else ())+((core,.42 if mid else .55,.016),)):
        g=G(seed)
        for b in range(B):
            an=(b+g.uniform(-.25,.25))*TAU/B; n=7; r=np.linspace(0,1,n)*g.uniform(.62,1.); jit=np.concatenate([[0],g.normal(size=n-1)*.12]); th=an+np.cumsum(jit)*.6; P=np.stack([r*np.cos(th),np.full(n,y),r*np.sin(th)],-1); T=nrm(np.gradient(P,axis=0)); side=np.stack([-T[:,2],np.zeros(n),T[:,0]],-1); w=.085*(1-np.linspace(0,1,n))**.7+.004; a.raw(ribbon(P,side,w*k),c)
            if b%2==0:
                i=3; th2=th[i]+g.choice([-1,1])*.8; q=np.linspace(0,1,5)*g.uniform(.2,.38); P2=P[i]+np.stack([q*np.cos(th2),np.zeros(5),q*np.sin(th2+.2)],-1); T=nrm(np.gradient(P2,axis=0)); a.raw(ribbon(P2,np.stack([-T[:,2],np.zeros(5),T[:,0]],-1),(.042*(1-np.linspace(0,1,5))+.003)*k),c)
            else: g.choice([-1,1]); g.uniform()
    return a
def WindCut():
    a=A(); q=np.linspace(-1.15,1.15,17); P=np.stack([np.sin(q)*1.5,np.zeros(17),-np.cos(q)*1.5],-1); rad=nrm(P); a.raw(ribbon(P,rad,lens(17,.13,.7)),WHITE); a.raw(ribbon(P*.96+np.array([0,.012,0]),rad,lens(17,.05,.8)),(150,170,196)); a.raw(ribbon(P*.96-np.array([0,.012,0]),rad,lens(17,.05,.8)),(150,170,196)); q=q*.8; P=np.stack([np.sin(q)*1.22,np.full(17,.02),-np.cos(q)*1.22],-1); a.raw(ribbon(P,nrm(P),lens(17,.03,.8)),(224,232,244)); return a
def Frame():
    a=A(); K=R((38,30,40),.35,(8,4,12)); AMB=(255,204,96)
    for y in (-.62,.62): a.solid(box(1.9,.13,.05,(0,y,0)),K,INK,.016)
    for x in (-.88,.88): a.solid(box(.14,1.36,.05,(x,0,0)),K,INK,.016)
    for x in np.linspace(-.8,.8,8):
        for y in (-.62,.62):
            for z in (-.027,.027): a.raw(tf(sheet([(-.055,-.034),(.055,-.034),(.055,.034),(-.055,.034)],0,"xy"),(x,y,z)),AMB)
    for z in (-.03,.03):
        for g in ((-.79,.54,.79,.5),(-.79,-.5,.79,-.54),(-.79,.54,-.75,-.54),(.75,.54,.79,-.54)): x0,y1,x1,y0=g; a.raw(sheet([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],z,"xy"),AMB)
    return a
SHB=[(6,4,14),(16,12,34),(34,26,74),(92,78,172)]; RIMB=(188,168,255)
def Dog(white=False):
    rp=[(128,120,176),(196,192,226),(246,246,255),WHITE] if white else SHB; ink=(26,18,48) if white else RIMB; g=G(4)
    tuft=[]
    for i in range(12):
        b=i*TAU/12; r=.5+.06*(i%2); c=np.array([math.cos(b)*r*.86,-.32+math.sin(b)*r*.8,.55]); tuft.append((c*np.array([.7,1,1]),c+np.array([math.cos(b)*.34,math.sin(b)*.3-.06,.5+.2*(i%3)])))
    def d(P):
        X=P.copy(); X[:,0]=np.abs(X[:,0]); head=SU(.14,ell(P,(0,.05,.05),(.46,.42,.52)),cap(P,(0,-.02,-.3),(0,-.1,-1.02),.28,.165)); jaw=cap(P,(0,-.34,-.1),(0,-.5,-.82),.19,.1); chk=ell(X,(.33,-.1,.05),(.22,.27,.32)); ear=cap(X,(.27,.34,.14),(.42,.98,.3),.19,.02); br=cap(X,(.1,.24,-.44),(.36,.34,-.24),.075,.05); nk=cap(P,(0,-.2,.35),(0,-.62,1.05),.46,.5)
        return U(SU(.07,head,chk,br,ear,nk,jaw),*[cap(P,u,v,.15,.012) for u,v in tuft])
    a=A().solid(sdf(d,(-1.05,-1.35,-1.35),(1.05,1.15,1.95),.05,1400),rp,ink,.04,cuts=(-.35,.2,.75))
    for s in (-1,1):
        a.solid(tf(ball(1,10),(s*.27,.1,-.43),(0,-s*28,s*18),(.12,.055,.05)),[(255,228,150)]*4 if not white else [(214,30,44)]*4,INK,.02)
        for i,z in enumerate((-.98,-.82,-.66,-.5)): a.solid(tf(cone(.042,.17 if i in(0,3) else .1,5),(s*(.105+.045*i),-.2-.012*i,z),(180,0,0)),[(240,236,220)]*4,INK,.012)
        for i,z in enumerate((-.8,-.62,-.46)): a.solid(tf(cone(.036,.13 if i==0 else .08,5),(s*(.07+.035*i),-.44+.045*i,z),(0,0,0)),[(240,236,220)]*4,INK,.012)
    a.solid(ball(.085,8,(0,-.02,-1.16),(1.2,.9,.8)),[INK]*4,None)
    mk=(214,30,44) if white else (220,212,255)
    for x,y,k in ((0,.47,1.),(-.11,.36,.7),(.11,.36,.7)): a.raw(tf(sheet([(0,-.1),(.05,0),(0,.1),(-.05,0)],0,"xy"),(x,y,-.36+.1*abs(x)*3),(-48,0,0),k*1.1),mk)
    return a
def DogRun(k):
    F=[(62,40,-58,-40,-.03,.05),(12,-10,-30,-8,.05,.0),(-46,-62,48,30,.16,-.05),(30,70,-6,14,.06,.05)][k]; f1,f2,h1,h2,ar,hd=F; H=np.array([0,.02,.72]); S=np.array([0,.02+hd*.5,-.55]); M=np.array([0,.04+ar,.1])
    def leg(P,o,x,th,bend,l1=.42,l2=.5):
        t=math.radians(th); q=np.array([x,o[1]-.08,o[2]]); k1=q+l1*np.array([0,-math.cos(t),-math.sin(t)]); t2=t+math.radians(bend); e=k1+l2*np.array([0,-math.cos(t2),-math.sin(t2)]); return SU(.04,cap(P,q,k1,.16,.09),cap(P,k1,e,.085,.05),cap(P,e,e+np.array([0,-.01,-.12]),.055,.045))
    def d(P):
        X=P.copy(); X[:,0]=np.abs(X[:,0]); b=SU(.12,cap(P,H,M,.24,.23),cap(P,M,S,.23,.32)); nk=cap(P,S+(0,.12,-.08),(0,.44+hd,-1.),.25,.17); he=SU(.07,ell(P,(0,.5+hd,-1.08),(.2,.19,.24)),cap(P,(0,.46+hd,-1.2),(0,.38+hd,-1.58),.12,.065)); jw=cap(P,(0,.36+hd,-1.12),(0,.27+hd,-1.46),.08,.045); er=cap(X,(.12,.62+hd,-1.02),(.17,.92+hd,-.9),.08,.012); tl=SU(.06,cap(P,H+(0,.1,.1),(0,.22+ar,1.25),.1,.09),cap(P,(0,.22+ar,1.25),(0,.42+ar,1.7),.09,.012))
        L=[leg(P,S,.17,f1,-24),leg(P,S,-.17,f2,-30),leg(P,H,.17,h1,34),leg(P,H,-.17,h2,30)]; return U(SU(.06,b,nk,he,er,tl,*L),jw)
    a=A().solid(sdf(d,(-.6,-1.25,-1.75),(.6,1.2,1.85),.045,1150),SHB,RIMB,.034,cuts=(-.35,.2,.75))
    for s in (-1,1): a.raw(ball(.04,6,(s*.15,.54+hd,-1.2)),(255,232,160))
    return a
def Pool(k,n=3):
    a=A(); th=np.arange(56)/56*TAU; ph=k*TAU/n
    r=1+.09*np.sin(5*th+ph)+.06*np.sin(9*th-ph)+.05*np.sin(3*th+2*ph)+.13*np.clip(np.sin(7*th+1.3+ph*.5),.6,1)-.08; f=lambda s,o=0:np.stack([(r*s+o)*np.cos(th),(r*s+o)*np.sin(th)],-1)
    a.raw(sheet(f(1.)),RIMB); a.raw(sheet(f(.95),.012),(8,4,16)); 
    for s0 in ((k/n+.0)%1,(k/n+.5)%1): s=.2+.7*s0; a.raw(annulus(np.append(r,r[0])*s,np.append(r,r[0])*(s+.03*(1-s0)+.012),56,.024),(84,68,170) if s0<.6 else (46,36,92))
    return a
# ------------------------------------------------------------ Grade 1
CROW=[(8,6,14),(16,12,28),(32,24,58),(92,70,156)]; CRIM=(196,150,255)
def Crow(k):
    fi,fo=[(52,38),(14,-6),(-34,-52),(-6,30)][k]; a=A()
    def d(P): return SU(.05,ell(P,(0,0,.05),(.16,.15,.36)),sph(P,(0,.1,-.36),.135),cap(P,(0,.02,.3),(0,.06,.62),.1,.05))
    a.solid(sdf(d,(-.35,-.35,-.7),(.35,.4,.85),.035,420),CROW,CRIM,.026); a.solid(tf(cone(.06,.26,6),(0,.09,-.45),(-98,0,0)),[(120,80,20),(190,130,40),(240,180,70),(255,226,140)],INK,.014)
    a.solid(prism([(-.06,0),(.06,0),(.2,.42),(.08,.36),(0,.46),(-.08,.36),(-.2,.42)],.03) and tf(prism([(-.06,0),(.06,0),(.2,.42),(.08,.36),(0,.46),(-.08,.36),(-.2,.42)],.03),(0,.04,.42),(80,0,0)),CROW,CRIM,.02)
    inn=[(0,-.2),(.52,-.27),(.56,.2),(.3,.26),(0,.2)]; out=[(0,-.27),(.34,-.27),(.8,-.1),(.6,-.03),(.72,.12),(.5,.1),(.56,.28),(.36,.2),(.34,.36),(.16,.24),(0,.2)]
    for s in (-1,1):
        q=prism([(x,-z) for x,z in inn],.045); q=tf(q,(0,0,0),(-90,0,0)); o=tf(tf(prism([(x,-z) for x,z in out],.035),(0,0,0),(-90,0,0)),(.53,0,0)); 
        t1=math.radians(fi); r1=rot(0,0,fi); r2=rot(0,0,fo); o=(((o[0]-np.array([.53,0,0]))@r2.T)+np.array([.53,0,0])@r1.T,o[1]); q=(q[0]@r1.T,q[1]); g=cat(q,o); g=(g[0]+np.array([.1,.06,0]),g[1]); g=tf(g,s=(s,1,1)); a.solid(g,CROW,CRIM,.02)
        a.raw(ball(.028,6,(s*.105,.14,-.43)),(255,214,90))
    return a
def Feather():
    a=A(); o=[(0,-1),(.12,-.7),(.2,-.3),(.13,-.2),(.22,.1),(.16,.18),(.19,.5),(.1,.85),(0,1.),(-.1,.8),(-.16,.4),(-.1,.32),(-.19,.02),(-.13,-.3),(-.16,-.55),(-.07,-.85)]; a.solid(prism(o,.03),CROW,CRIM,.03); 
    for z in (-.022,.022): a.raw(sheet([(-.012,-1.1),(.012,-1.1),(.006,.9),(-.006,.9)],z,"xy"),(214,196,255))
    return a
ICE=(206,240,255); ICED=(96,170,226)
def Ring1():
    a=A(); a.raw(annulus(.978,1.,72),WHITE); a.raw(annulus(.945,.955,72),ICED)
    for i in range(72): b=i*TAU/72; L=.07 if i%9==0 else .03; q=np.array([[.94-L,-.006],[.94,-.006],[.94,.006],[.94-L,.006]]); c,s=math.cos(b),math.sin(b); a.raw(sheet([(x*c-y*s,x*s+y*c) for x,y in q],.004),WHITE if i%9==0 else ICE)
    return a
def Ring2():
    a=A()
    for i in range(4): b=i*TAU/4; a.raw(annulus(.985,1.,18,0,b+.12,b+TAU/4-.12),ICE); a.raw(annulus(.9,.925,14,0,b+.3,b+TAU/4-.3),WHITE)
    for i in range(12):
        b=i*TAU/12; c,s=math.cos(b),math.sin(b); k=.05 if i%3==0 else .026; a.raw(sheet([((.955+x*k)*c-y*k*.6*s,(.955+x*k)*s+y*k*.6*c) for x,y in ((-1,0),(0,-1),(1,0),(0,1))],.004),WHITE if i%3==0 else ICED)
    return a
def Thread():
    a=A(); a.raw(box(.05,1,.05),WHITE); a.raw(tf(box(.13,.96,.012)),ICED); a.raw(tf(box(.012,.96,.13)),ICED); return a
YEL=(255,206,60); TEAL=(70,220,214)
def RatioBar():
    a=A(); y7=R((255,206,60),.6,(80,30,10)); t3=R((70,220,214),.6,(10,40,80))
    for i in range(10): a.solid(box(.66,.12,.12,(-3.15+.7*i,0,0)),y7 if i<7 else t3,INK,.022)
    for i in range(11):
        if i!=7: a.solid(box(.045,.42 if i%5 else .6,.06,(-3.5+.7*i,0,0)),[(236,240,250)]*4,INK,.016)
    a.solid(box(.09,1.5,.1,(1.4,0,0)),[WHITE]*4,(214,30,44),.04)
    for s in (-1,1): a.solid(tf(prism([(-.2,.34),(.2,.34),(0,0)],.12),(1.4,.8*s if s>0 else -.8,0),(0,0,0),(1,s,1)),[(255,80,70)]*3+[(255,190,170)],INK,.025)
    return a
def Cleaver():
    a=A(); g=G(8); a.solid(prism([(-.23,0),(.23,0),(.27,1.95),(.18,2.1),(-.18,2.1),(-.27,1.95)],.13),R((238,222,176),.5,(90,60,60)),INK,.03); pts=[]
    for z in (-.068,.068):
        for i in range(17):
            y=.12+1.86*(i+.5)/17; x=(-.15,.02,.16)[i%3]+g.uniform(-.03,.03); r=g.uniform(.035,.07); n=7; th=np.arange(n)/n*TAU+g.uniform(0,1); q=[(x+r*g.uniform(.7,1.2)*math.cos(t),y+r*1.25*g.uniform(.7,1.2)*math.sin(t)) for t in th]; a.raw(sheet(q,z,"xy"),(34,24,30))
        for y in (.3,.72,1.14,1.56): a.raw(sheet([(-.245,y-.02),(.245,y+.17),(.245,y+.2),(-.245,y+.01)],z*1.03,"xy"),(150,120,96))
    a.solid(tf(lathe([(0,-.62),(.085,-.62),(.07,-.3),(.075,0),(0,0)],8)),R((70,60,84),.4,(12,8,22)),INK,.024); a.solid(box(.5,.07,.2,(0,0,0)),R((190,196,214)),INK,.02)
    P=np.array([[.05,-.6,0],[.2,-.78,.05],[.12,-1.0,.1],[.3,-1.2,.04]]); a.solid(tube(P,[.05,.06,.05,.012],5,flat=.35),R((238,222,176)),INK,.016); return a
PINK=R((255,92,170),.55,(80,10,90)); 
def Palm(sg=1):
    fx=[(-.33,.98,-8),(-.11,1.14,-2),(.11,1.1,3),(.32,.9,9)]
    def d(P):
        X=P.copy(); X[:,0]*=sg; q=bx(X,(0,.02,0),(.43,.47,.145),.12); f=[SU(.03,cap(X,(x,.4,0),(x+math.sin(math.radians(t))*.35,.4+(L-.4)*.55,-.03),.125,.115),cap(X,(x+math.sin(math.radians(t))*.35,.4+(L-.4)*.55,-.03),(x+math.sin(math.radians(t))*.6,L,-.1),.115,.095)) for x,L,t in fx]
        th=SU(.05,cap(X,(.3,-.28,-.05),(.66,-.02,-.12),.16,.13),cap(X,(.66,-.02,-.12),(.78,.3,-.15),.13,.1)); pad=ell(X,(.2,-.22,-.12),(.24,.26,.12)); wr=cap(X,(0,-.4,.02),(0,-.95,.06),.27,.33); return U(SU(.05,q,pad,th,wr),*f)
    a=A().solid(sdf(d,(-1.1,-1.35,-.5),(1.1,1.4,.5),.045,1300),PINK,INK,.036)
    for y,x0,x1 in ((.2,-.34,.2),(.02,-.36,.3)): a.raw(tube([[x0*sg,y,-.15],[(x0+x1)/2*sg,y+.07,-.165],[x1*sg,y-.02,-.15]],[.006,.02,.006],4),(120,20,90))
    return a
def Burst(seed=2,n=22):
    """jagged shock ring, neutral: colour it with Part.Color"""
    a=A(); g=G(seed); m=n*2+1; th=np.linspace(0,TAU,m); o=np.where(np.arange(m)%2==0,1.,1.)*0+np.where(np.arange(m)%2==0,.9,1.); sp=g.uniform(.0,.3,m); o=np.where(np.arange(m)%2==0,.88,1.02+sp); o[-1]=o[0]; i=np.where(np.arange(m)%2==0,.84,.74-.3*sp); i[-1]=i[0]
    for k,(c,s,z) in enumerate((((112,112,112),0.,0.),((255,255,255),.03,.01),)):
        th_=th; r1=o-s*2.2; r0=np.minimum(i+s*1.6,r1-.01); cc=np.cos(th_);ss=np.sin(th_)
        for zz in (z,-z): a.raw(annulus(r0,r1,m-1,zz,plane="xy"),c)
    return a
def jag(g,n,amp): p=np.zeros((n,3)); p[:,1]=np.linspace(0,1,n); p[1:-1,0]=g.normal(size=n-2)*amp; p[1:-1,2]=g.normal(size=n-2)*amp; return p
def BBolt(k):
    a=A(); g=G(40+k); P=jag(g,8,.13); w=np.array([.012,.05,.062,.05,.055,.042,.03,.003])
    def bolt(P,w): a.raw(tube(P,w,5),(6,2,8)); q,f=tube(P,w+.030*np.clip(w*22,.2,1),5); a.raw((q,f[:,::-1]),(255,40,50)); q,f=tube(P,w+.052*np.clip(w*22,.2,1),5); a.raw((q,f[:,::-1]),(255,214,214))
    bolt(P,w)
    for i in (2,4,5):
        d=nrm(g.normal(size=3)+np.array([0,.8,0])); L=g.uniform(.18,.34); m=np.linspace(0,1,4)[:,None]; q=P[i]+d*L*m; q[1:-1]+=g.normal(size=(2,3))*.03; bolt(q,np.array([.034,.03,.018,.002]))
    return a
def BStar():
    a=A(); g=G(9); n=9; th=np.arange(n)/n*TAU+.2; L=g.uniform(.55,1.,n); L[0]=1.15; L[4]=1.1
    def st(s,off,z,c):
        v=[]
        for i in range(n): v.append((math.cos(th[i])*(L[i]*s),math.sin(th[i])*(L[i]*s))); b=th[i]+math.pi/n; v.append((math.cos(b)*(.2*s+off),math.sin(b)*(.2*s+off)))
        for zz in (z,-z): a.raw(sheet(v,zz,"xy"),c)
    st(1.,.05,0,(255,34,44)); st(.84,.02,.01,(255,236,226)); st(.7,.0,.02,(8,2,10)); return a
S1=dict(Round=Round,Cyl=Cyl,WireGun=WireGun,FistR=lambda:Fist(1),FistL=lambda:Fist(-1),RockA=lambda:Rock(1),RockB=lambda:Rock(2),Katana=Katana,Saya=Saya,Steam_1=lambda:Steam(0),Steam_2=lambda:Steam(1),Steam_3=lambda:Steam(2),Steam_4=lambda:Steam(3),Crack=Crack,WindCut=WindCut,Frame=Frame,DogB=Dog,DogW=lambda:Dog(True),
 DogRun_1=lambda:DogRun(0),DogRun_2=lambda:DogRun(1),DogRun_3=lambda:DogRun(2),DogRun_4=lambda:DogRun(3),Pool_1=lambda:Pool(0),Pool_2=lambda:Pool(1),Pool_3=lambda:Pool(2))
S2=dict(Crow_1=lambda:Crow(0),Crow_2=lambda:Crow(1),Crow_3=lambda:Crow(2),Crow_4=lambda:Crow(3),Feather=Feather,Ring1=Ring1,Ring2=Ring2,Thread=Thread,RatioBar=RatioBar,Cleaver=Cleaver,PalmR=lambda:Palm(1),PalmL=lambda:Palm(-1),Burst=Burst,**{"BBolt_%d"%(i+1):(lambda i=i:BBolt(i)) for i in range(6)},BStar=BStar)
if __name__=="__main__":
    import sys,time; t=time.time(); board([(n,f()) for n,f in S1.items()],"out/s1.jpg",9,210,210); print(time.time()-t); board([(n,f()) for n,f in S2.items()],"out/s2.jpg",9,210,210); print(time.time()-t)
