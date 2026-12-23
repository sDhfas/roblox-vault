from auralib import *
from art1 import crk,Crack,GOLD,STEEL,G,Pool
import art1
A=lambda:Art()
FIRE=[(120,16,10),(226,62,14),(255,150,36),(255,236,140)]
# ------------------------------------------------------------ Disaster curses
def Insect(k):
    a=A(); fl=(48,4,-34)[k]; body=[(70,14,20),(140,30,22),(214,66,30),(255,170,80)]
    def d(P): return SU(.05,ell(P,(0,-.06,.34),(.27,.25,.42)),ell(P,(0,.02,-.06),(.2,.19,.2)),ell(P,(0,-.02,-.34),(.24,.22,.22)))
    def pt(p,n,b,c): m=(p[:,2]>.05)&(np.sin(p[:,2]*21)>.35); c[m]=(255,196,70); return c
    a.solid(sdf(d,(-.45,-.45,-.75),(.45,.4,.9),.034,760),body,(44,8,16),.03,pt); a.solid(tf(cone(.07,.34,6),(0,-.08,.7),(80,0,0)),FIRE,(44,8,16),.018)
    a.solid(tf(ball(1,10),(0,-.1,-.5),(0,0,0),(.15,.09,.07)),[(30,4,10)]*4,None)
    for i in range(6):
        for s in (1,-1): a.solid(tf(cone(.022,.085,4),(-.11+.044*i,-.1+.085*s,-.56),(180 if s>0 else 0,0,0)),[(250,240,214)]*4,None)
    for s in (-1,1):
        a.solid(ball(.075,8,(s*.15,.08,-.48)),[(255,220,110)]*4,(44,8,16),.016); a.raw(tube([[s*.07,.16,-.44],[s*.14,.34,-.6],[s*.2,.36,-.78]],[.02,.014,.008],4),(44,8,16))
        for z0,L,sw in ((-.1,.92,-16),(.12,.7,24)):
            w=prism([(0,-.05),(L*.35,-.17),(L*.8,-.15),(L,-.02),(L*.86,.09),(L*.4,.11),(0,.05)],.02); w=tf(w,(0,0,0),(-90,0,0)); w=tf(w,(0,0,0),(0,sw,0)); w=(w[0]@rot(0,0,fl*(1 if z0<0 else .8)).T+np.array([.12,.14,z0]),w[1]); w=tf(w,s=(s,1,1)); a.solid(w,[(255,140,50),(255,170,70),(255,206,110),(255,240,190)],(150,30,14),.02)
    return a
BARK=R((150,104,70),.5,(30,12,26)); THORN=R((214,196,150),.5,(80,40,40))
def Root(seed,turns,H,r0,r1,w=.15,thorns=11,n=44):
    a=A(); g=G(seed); q=np.linspace(0,1,n); th=q*turns*TAU+seed; rr=(r0+(r1-r0)*q)*(1+.07*np.sin(q*17+seed)); P=np.stack([rr*np.cos(th),H*q**.9+.06*np.sin(q*23),rr*np.sin(th)],-1); rad=w*(1-q)**.55*(1+.16*np.sin(q*41))+.012
    a.solid(tube(P,rad,7),BARK,INK,.032)
    for i in range(3): # bark lines
        ph=g.uniform(0,TAU); o=np.stack([np.cos(th+0*q)*np.cos(ph),np.full(n,math.sin(ph)),np.sin(th)*np.cos(ph)],-1); s=slice(3+4*i,n-6-3*i); a.raw(tube((P+o*rad[:,None]*1.0)[s],.012,3),(84,48,40))
    for i in range(thorns):
        k=int(3+(n-9)*(i+.5)/thorns); o=nrm(np.array([math.cos(th[k]),g.uniform(-.3,.8),math.sin(th[k])])); L=g.uniform(.14,.26)*(1.1-.6*q[k]); b=P[k]+o*rad[k]*.7; a.solid(tube([b,b+o*L*.6,b+o*L+np.array([0,.04,0])],[.045,.026,.004],5),THORN,INK,.018)
    return a
LIL=[(150,40,130),(226,96,186),(255,158,222),(255,226,246)]
def petal(L,W,cup): 
    s=np.linspace(0,1,7); w=W*np.sin(np.clip(s*.94+.03,0,1)*np.pi)**.7*(1-.25*s); up=cup*s**1.6; top=np.stack([-w,up,-s*L],-1); bot=np.stack([w,up,-s*L],-1); mid=np.stack([0*s,up-.05*np.sin(s*np.pi),-s*L],-1); p=np.vstack([top,mid,bot]); n=7; f=[]
    for r in (0,1):
        i=np.arange(n-1)+r*n; f+=[np.stack([i,i+n,i+n+1],-1),np.stack([i,i+n+1,i+1],-1)]
    f=np.vstack(f); q=p+np.array([0,.02,0]); m=len(p); return np.vstack([q,p-np.array([0,.012,0])]),np.vstack([f,f[:,::-1]+m])
def Flower(k):
    a=A(); open_=(74,38,8)[k]; sc=(.62,.86,1.)[k]
    for lay,(n,L,W,cup,add) in enumerate(((6,.62,.2,.12,0),(5,.42,.15,.12,20))):
        for i in range(n): g=petal(L*sc,W*sc,cup); g=tf(g,r=(min(open_+add,84),0,0)); g=tf(g,(0,.05*lay,0),(0,(i+.5*lay)*360/n,0)); a.solid(g,LIL if lay==0 else [LIL[1],LIL[2],LIL[3],WHITE],(92,14,86),.02,L=(-.3,.9,-.2))
    a.solid(ball(.11,8,(0,.12,0),(1,.8,1)),R((255,206,70),.6,(120,30,20)),(92,14,86),.016)
    for i in range(3): g=petal(.4*sc,.11,-.1); g=tf(g,(0,-.05,0),(8,i*120+30,0)); a.solid(g,R((86,170,96),.5,(10,40,50)),INK,.018)
    a.solid(tube([[0,-.02,0],[.03,-.2,.02],[-.02,-.42,0]],[.035,.03,.02],5),R((86,150,86),.5,(10,40,50)),INK,.014); return a
def Horn():
    """branches growing from behind the head"""
    a=A()
    for s in (-1,1):
        P=np.array([[.18,0,.1],[.42,.16,.12],[.6,.5,.05],[.52,.86,.02],[.72,1.2,.0]])*np.array([s,1,1]); a.solid(tube(P,[.1,.095,.075,.055,.01],6),BARK,INK,.026)
        for i,o,L in ((2,(.7,.3,0),.42),(3,(-.5,.6,.1),.34),(2,(.2,.2,-.8),.3)): o=nrm(np.array(o)*np.array([s,1,1])); a.solid(tube([P[i],P[i]+o*L*.55+np.array([0,.05,0]),P[i]+o*L+np.array([0,.14,0])],[.055,.036,.006],5),BARK,INK,.022)
    return a
def Petal():
    a=A(); a.solid(tf(petal(.5,.17,.1),(0,0,.25)),LIL,(92,14,86),.022,L=(-.3,.9,-.2)); return a
SEA=[(10,40,120),(24,110,206),(70,200,236),(206,250,255)]; NAVY=(8,20,64)
def Fish(k):
    a=A(); b=(-1,0,1)[k]; bend=lambda z:b*.22*np.clip((z+.1),0,None)**1.5
    def d(P):
        X=P.copy(); X[:,0]-=bend(P[:,2]); bd=SU(.06,ell(X,(0,0,-.08),(.17,.29,.56)),cap(X,(0,0,.3),(0,.02,.66),.13,.05)); m=ell(X,(0,-.07,-.6),(.3,.085,.2)); return cut(bd,m)
    def pt(p,n,bb,c): m=p[:,1]<-.08; c[m]=np.array([(120,170,210),(190,226,240),(236,252,255),WHITE],float)[bb[m]]; return c
    a.solid(sdf(d,(-.6,-.45,-.8),(.6,.45,.85),.034,820),SEA,NAVY,.028,pt); X=lambda z:float(bend(np.array(z)))
    a.solid(tf(prism([(0,0),(.36,.34),(.27,.02),(.36,-.3)],.03),(X(.66),.02,.6),(0,-90+b*34,0)),SEA,NAVY,.022); a.solid(tf(prism([(-.24,0),(.26,0),(.2,.1),(-.02,.27)],.03),(0,.24,0),(0,-90,0)),SEA,NAVY,.02)
    for s in (-1,1):
        a.solid(tf(prism([(0,0),(.32,-.16),(.24,.06),(.04,.1)],.025),(s*.13,-.08,-.06),(0,0 if s>0 else 180,0),1.),SEA,NAVY,.018); a.solid(ball(.062,8,(s*.135,.09,-.37)),[(255,236,120)]*4,NAVY,.018); a.raw(ball(.028,6,(s*.17,.09,-.41)),NAVY)
        for i in range(4): a.solid(tf(cone(.024,.08,4),(s*(.03+.034*i),-.02,-.6+.045*i),(180,0,0)),[WHITE]*4,None); a.solid(tf(cone(.024,.07,4),(s*(.03+.034*i),-.13,-.58+.045*i)),[WHITE]*4,None)
    return a
def Wave(k,n=4):
    """a ring of water curling outward, radius 1"""
    a=A(); N=60; th=np.linspace(0,TAU,N+1); ph=k*TAU/n; h=.34+.13*np.sin(4*th+ph)+.09*np.sin(7*th-ph)+.05*np.sin(11*th+2*ph); u=np.array([0,.3,.55,.75,.9,1.]); rad=np.array([.86,.93,1.0,1.07,1.13,1.16]); yy=np.array([0,.34,.68,.92,1.,.9]); col=[(10,40,120),(24,110,206),(70,200,236),(70,200,236),(230,252,255)]
    p=np.stack([np.stack([(rad[j]+.05*(h-.34)*u[j])*np.cos(th),h*yy[j],(rad[j]+.05*(h-.34)*u[j])*np.sin(th)],-1) for j in range(6)])
    for j in range(5):
        q=np.vstack([p[j],p[j+1]]); i=np.arange(N); m=N+1; f=np.vstack([np.stack([i,i+m,i+m+1],-1),np.stack([i,i+m+1,i+1],-1)]); c=np.tile(np.array(col[j],float),(len(f),1))
        if j in (1,2): s=np.sin(9*th[f[:,0]%m]+2*ph+j)>.55; c[s]=col[j+1] if j==1 else (206,250,255)
        a.raw((q,f),c); a.raw((q,f[:,::-1]),c*.72)
    a.raw(tube(p[5][:-1],.03+.02*np.sin(13*th[:-1]+ph),5,True,(0,1,0)),(236,253,255)); g=G(5+k)
    for i in range(12): t=g.uniform(0,TAU); r=g.uniform(1.1,1.3); s=g.uniform(.02,.055); a.solid(ball(s,6,(r*math.cos(t),g.uniform(.25,.75),r*math.sin(t))),SEA[1:]+[WHITE],None)
    return a
def Coil(k,n=3):
    """ribbon of water winding up round the body, radius 1, height 1"""
    a=A(); N=64; q=np.linspace(0,1,N); ph=k*TAU/n; th=q*1.75*TAU; e=np.sin(np.clip(q*1.02,0,1)*np.pi)**.55; r=1.+.05*np.sin(q*26-ph)-.18*q; y=q+.018*np.sin(q*31-ph); P=np.stack([r*np.cos(th),y,r*np.sin(th)],-1); up=np.tile(np.array([0.,1.,0.]),(N,1)); rd=np.stack([np.cos(th),np.zeros(N),np.sin(th)],-1); w=.105*e*(1+.22*np.sin(q*22-ph))+.002
    def strip(o0,o1,off,c): c0=P+up*(w*o0)[:,None]+rd*off; c1=P+up*(w*o1)[:,None]+rd*off; p=np.empty((2*N,3)); p[0::2]=c0;p[1::2]=c1; i=np.arange(N-1)*2; f=np.concatenate([np.stack([i,i+1,i+3],-1),np.stack([i,i+3,i+2],-1)]); a.raw((p,np.vstack([f,f[:,::-1]])),c)
    strip(-1.,1.,0,(24,110,206)); strip(-1.25,-.92,0,NAVY); strip(1.,1.34,0,(236,253,255))
    for off in (.012,-.012): strip(-.2,.5,off,(70,200,236)); strip(.12,.34,off*1.8,(206,250,255))
    g=G(3+k)
    for i in range(12): t=g.uniform(.08,.92); j=int(t*(N-1)); a.solid(ball(g.uniform(.016,.04),6,P[j]+rd[j]*g.uniform(.06,.2)+up[j]*g.uniform(-.1,.12)),SEA[1:]+[WHITE],None)
    return a
LAVA=[(16,8,14),(38,24,32),(66,44,52),(112,84,88)]
def Lava(seed): return art1.Rock(seed,LAVA,(12,6,12),((255,96,20),(255,226,110)))
def Crater():
    a=A(); g=G(3); n=18; prof=[(1.,0),(.86,.16),(.7,.42),(.55,.72),(.5,.84),(.4,.8),(.3,.62)]; p,f=lathe(prof,n); r=1+.09*np.sin(np.arctan2(p[:,2],p[:,0])*5+p[:,1]*6)+.05*np.sin(np.arctan2(p[:,2],p[:,0])*9); p=p*np.stack([r,np.ones(len(p)),r],-1); p[:,1]+=np.where(p[:,1]>.7,.07*np.sin(np.arctan2(p[:,2],p[:,0])*4+1),0)
    a.solid((p,f),LAVA,(12,6,12),.035); a.raw(tf(lathe([(0,.0),(.42,0),(.3,.05),(0,.07)],12),(0,.64,0)),(255,170,50)); a.raw(tf(lathe([(0,0),(.24,0),(.12,.04),(0,.05)],10),(0,.7,0)),(255,240,150))
    for i in range(6):
        b=i*TAU/6+g.uniform(-.3,.3); s=np.linspace(0,1,6); L=g.uniform(.55,1.); y=.84-(.84)*s*L; rr=np.interp(-y,[-.84,-.72,-.42,-.16,0],[.52,.57,.72,.88,1.02])+.03; bb=b+.12*np.sin(s*6+i); P=np.stack([rr*np.cos(bb),y,rr*np.sin(bb)],-1); a.raw(tube(P,[.05,.06,.045,.05,.035,.012],5),(255,100,22)); a.raw(tube(P+np.stack([np.cos(bb),0*bb,np.sin(bb)],-1)*.03,[.02,.03,.02,.026,.014,.004],4),(255,226,110))
    return a
def Fissure(): return Crack(7,(255,240,150),(30,14,20),9,(255,110,24))
SKIN=[(58,64,104),(104,118,160),(152,170,204),(214,226,244)]; STI=(24,18,40)
def LHand(k,sg=1):
    cl=(16,40)[k]
    J=[]
    for i,(x,L) in enumerate(((-.3,.92),(-.1,1.12),(.1,1.08),(.29,.86))):
        t=0.; p=np.array([x,.36,0.]); sp=(x)*26; js=[p]
        for s,q in enumerate((.42,.33,.3)): t+=cl*(.5+.4*s); dr=np.array([math.sin(math.radians(sp)),math.cos(math.radians(t)),-math.sin(math.radians(t))]); p=p+dr*L*q*1.15; js.append(p)
        J.append(js)
    def d(P):
        X=P.copy(); X[:,0]*=sg; pl=bx(X,(0,.0,0),(.38,.42,.13),.12); fs=[]
        for js in J:
            for s,(r0,r1) in enumerate(((.1,.075),(.09,.065),(.08,.022))): fs.append(cap(X,js[s],js[s+1],r0,r1))
            fs+= [sph(X,js[1],.1),sph(X,js[2],.09)]
        th=SU(.04,cap(X,(.3,-.2,-.04),(.62,.1,-.2),.12,.09),cap(X,(.62,.1,-.2),(.66,.46,-.42),.09,.022)); wr=cap(X,(0,-.35,0),(0,-1.25,.06),.17,.2); return SU(.045,pl,th,wr,*fs)
    a=A().solid(sdf(d,(-1.,-1.6,-1.7),(1.,1.75,.45),.045,950),SKIN,STI,.034)
    for y,r in ((-.56,.2),(-.95,.21)):
        th=np.arange(16)/16*TAU; a.raw(tube(np.stack([r*np.cos(th),np.full(16,y),r*np.sin(th)+.03],-1),.02,4,True,(0,1,0)),STI)
        for t in th[::2]: c=np.array([r*1.06*math.cos(t),y,r*1.06*math.sin(t)+.03]); a.raw(tube([c-np.array([0,.085,0]),c+np.array([0,.085,0])],.016,4),STI)
    for i in range(5): x=-.28+.14*i; a.raw(tube([[(x-.045)*sg,.06,-.145],[(x+.045)*sg,.18,-.14]],.015,4),STI); a.raw(tube([[(x-.04)*sg,.17,-.145],[(x+.05)*sg,.07,-.14]],.015,4),STI)
    return a
SOUL=[(70,40,190),(116,86,246),(164,150,255),(232,228,255)]
def Soul(k,n=3):
    a=A(); ph=k*TAU/n; s=np.linspace(0,1,12); P=np.stack([.2*s**1.4*np.sin(s*7-ph),-.4+1.75*s,.12*s**1.3*np.cos(s*6-ph)],-1); w=.44*np.sin(np.clip(s*1.12+.12,0,1)*np.pi)**.6*(1-s)**.5+.01; a.solid(tube(P,w,10),SOUL,(40,20,120),.05)
    for sg,L in ((-1,.8),(1,1.)): q=np.linspace(0,1,7); a.solid(tube(np.stack([sg*(.26+.12*np.sin(q*5-ph)),.05+L*q,.06*q],-1),.13*(1-q)**.8*np.clip(q*6+.4,0,1)+.004,6),SOUL,(40,20,120),.035)
    e=[(18,8,54)]*4
    for sg in (-1,1): a.solid(tf(ball(1,10),(sg*.16,-.02,-.36),(0,-sg*22,sg*12),(.09,.13,.07)),e,None); a.raw(ball(.03,6,(sg*.15,-.0,-.45)),(255,120,160))
    a.solid(tf(ball(1,10),(.0,-.28,-.34),(18,0,0),(.13,.1+.03*k,.07)),e,None); return a
def Stitch(n=26):
    a=A(); th=np.arange(48)/48*TAU; a.raw(tube(np.stack([np.cos(th),.05*np.sin(3*th),np.sin(th)],-1),.022,4,True,(0,1,0)),(200,190,255))
    for i in range(n): t=i*TAU/n; c=np.array([math.cos(t),.05*math.sin(3*t),math.sin(t)]); tg=np.array([-math.sin(t),0,math.cos(t)]); d=(np.array([0,.11,0])+tg*.035*(1 if i%2 else -1)); a.solid(tube([c-d,c+d],.02,4),[(90,70,200)]*4,None)
    return a
# ------------------------------------------------------------ Special grade
IV=R((250,240,214),.6,(90,60,60))
def Wheel():
    a=A(); a.solid(ring(1.,.085,40,7),GOLD,INK,.026); a.solid(ring(.5,.045,28,6),GOLD,INK,.02); a.solid(tf(ball(.2,14),s=(1,.62,1)),GOLD,INK,.026); a.solid(tf(lathe([(0,.1),(.13,.1),(.08,.2),(.03,.3),(0,.31)],10)),IV,INK,.018); a.solid(tf(lathe([(0,.1),(.13,.1),(.08,.2),(.03,.3),(0,.31)],10),r=(180,0,0)),IV,INK,.018)
    for i in range(8):
        t=lambda g:tf(g,r=(0,i*45,0)); a.solid(t(tf(lathe([(0,.16),(.045,.16),(.04,.5),(.055,.9),(.04,1.06),(.05,1.12),(.085,1.2),(.05,1.27),(.04,1.33),(.065,1.4),(.03,1.5),(0,1.52)],8),r=(-90,0,0))),GOLD,INK,.02)
        a.solid(tf(tf(box(.13,.17,.13),(0,0,-1.),(0,45,0)),r=(0,i*45+22.5,0)) if False else tf(tf(ball(.085,8),(0,0,-1.)),r=(0,i*45+22.5,0)),IV,INK,.018)
    return a
def ExSword():
    a=A(); B=R((226,240,255),.7,(60,90,170)); poly=[(-.16,0),(-.2,.35),(-.3,.42),(-.2,.6),(-.32,.74),(-.2,.9),(-.22,2.2),(0,2.75),(.22,2.2),(.2,.9),(.32,.74),(.2,.6),(.3,.42),(.2,.35),(.16,0)]; a.solid(prism(poly,.08),B,INK,.026)
    for z in (-.048,.048): a.raw(sheet([(-.035,.3),(.035,.3),(.035,2.1),(0,2.4),(-.035,2.1)],z,"xy"),(255,214,110))
    a.solid(tf(lathe([(0,-.5),(.09,-.5),(.07,-.3),(.1,0),(0,0)],8)),GOLD,INK,.02); return a
NEO=(60,255,150); NEP=(255,70,170); NEY=(255,226,80)
def Seven():
    a=A(); o=[(-.5,.72),(.5,.72),(.5,.42),(.06,-.72),(-.28,-.72),(.13,.4),(-.24,.4),(-.24,.24),(-.5,.24)]; a.solid(prism(o,.26),R((255,64,84),.55,(90,0,60)),(255,236,150),.05); p,f=prism(o,.26); a.raw((p+vn(p,f)*.09,f[:,::-1]),INK); return a
def Reel():
    a=A(); K=R((44,30,72),.4,(8,4,20)); W=3.9;Hh=1.75
    for y in (-Hh/2,Hh/2): a.solid(box(W+.24,.2,.4,(0,y,0)),K,INK,.03); a.raw(box(W,.05,.44,(0,y*.93,0)),NEO)
    for i,x in enumerate((-W/2,-W/6,W/6,W/2)): a.solid(box(.2 if i in(0,3) else .1,Hh,.4,(x,0,0)),K,INK,.03 if i in (0,3) else .016); a.raw(box(.045,Hh*.84,.44,(x+(.1 if i==0 else -.1 if i==3 else 0),0,0)),NEP if i in (0,3) else NEO)
    for i in range(9):
        for y in (-1,1): a.solid(ball(.075,8,(-W/2+i*W/8,y*Hh/2,-.22)),[NEY if (i%2)==(y>0) else (255,120,60)]*4,INK,.018)
    a.solid(prism([(-.62,0),(.62,0),(.34,.36),(0,.52),(-.34,.36)],.3) and tf(prism([(-.62,0),(.62,0),(.34,.36),(0,.52),(-.34,.36)],.3),(0,Hh/2+.09,0)),K,INK,.03); s=[]
    for i in range(10): r=.2 if i%2==0 else .085; s.append((r*math.sin(i*TAU/10),r*math.cos(i*TAU/10)))
    for z in (-.165,.165): a.raw(tf(sheet(s,z,"xy"),(0,Hh/2+.3,0)),NEY)
    return a
def Coin():
    a=A(); a.solid(tf(lathe([(0,-.06),(.4,-.06),(.44,0),(.4,.06),(0,.06)],16),r=(90,0,0)),GOLD,INK,.03); s=[]
    for i in range(10): r=.25 if i%2==0 else .11; s.append((r*math.sin(i*TAU/10),r*math.cos(i*TAU/10)))
    for z in (-.072,.072): a.raw(sheet(s,z,"xy"),(255,250,210)); 
    return a
PALE=[(120,106,150),(190,178,208),(240,232,244),WHITE]; CLAW=[(14,8,20),(40,24,50),(92,60,104),(200,160,210)]
def Claw(sg=1):
    """a huge guarding hand, fingers bent forward and down"""
    F=[]
    for x,L,sp in ((-.5,1.,-14),(-.17,1.18,-4),(.17,1.14,5),(.48,.94,15)):
        p=np.array([x,.1,-.42]); js=[p]
        for t,q in ((12,.5),(-28,.42),(-66,.34)): t=math.radians(t); dr=np.array([math.sin(math.radians(sp)),math.sin(t),-math.cos(t)]); p=p+dr*L*q; js.append(p)
        F.append(js)
    T=[np.array([.5,-.1,-.1]),np.array([.92,-.14,-.42]),np.array([.98,-.36,-.82])]
    def d(P):
        X=P.copy(); X[:,0]*=sg; pl=SU(.1,bx(X,(0,0,0),(.62,.2,.52),.17),ell(X,(0,.1,.1),(.52,.24,.46))); fs=[]
        for js in F: fs+=[cap(X,js[0],js[1],.165,.135),cap(X,js[1],js[2],.135,.11),cap(X,js[2],js[3],.11,.08),sph(X,js[1],.17),sph(X,js[2],.14)]
        th=[cap(X,T[0],T[1],.17,.13),cap(X,T[1],T[2],.13,.09)]; wr=cap(X,(0,0,.45),(0,.05,1.35),.32,.4); return SU(.06,pl,wr,*fs,*th)
    a=A().solid(sdf(d,(-1.4,-1.25,-2.1),(1.4,.75,1.8),.055,1600),PALE,INK,.042)
    for js in F+[T]:
        u=nrm(js[-1]-js[-2]); b=js[-1]-u*.03; e=b+u*.42+np.array([0,-.14,0]); P=np.array([b,b+u*.22,e])*np.array([sg,1,1]); a.solid(tube(P,[.092,.066,.004],6),CLAW,INK,.024)
    for i in range(4): x=(-.45+.3*i)*sg; a.raw(tube([[x,.27,.3],[x*1.05,.31,.0],[x*1.08,.26,-.3]],[.004,.018,.004],4),(150,120,170))
    return a
def Crown():
    a=A(); C=R((250,236,246),.6,(120,60,130)); a.solid(ring(1.,.05,40,6),C,INK,.02); a.solid(ring(.8,.022,36,5),[(255,150,200)]*4,None)
    for i in range(14): b=i*360/14; L=.52 if i%2==0 else .27; a.solid(tf(tf(prism([(-.06,0),(.06,0),(.0,L)],.05),(0,0,-1.03),(-72,0,0)),r=(0,b,0)),C,INK,.018)
    for i in range(7): t=i*TAU/7; a.solid(ball(.055,7,(.8*math.cos(t),0,.8*math.sin(t))),R((255,110,180)),INK,.014)
    return a
def WRing():
    a=A(); a.solid(ring(1.,.11,40,8,"z"),R((232,232,248),.7,(90,70,140)),INK,.032); a.solid(tf(lathe([(0,-.3),(.16,-.08),(.3,.1),(.22,.2),(0,.2)],8),(0,1.34,0)),R((255,170,214),.75,(150,40,120)),INK,.026)
    for s in (-1,1): a.solid(tube([[s*.16,1.08,0],[s*.28,1.24,0],[s*.22,1.42,0]],[.05,.045,.02],5),R((232,232,248)),INK,.02)
    return a
BONE=R((236,222,190),.6,(70,40,50)); BLK=[(10,4,10),(34,14,22),(70,26,34),(140,50,54)]; CRED=R((206,30,40),.45,(50,0,20))
def Skull():
    a=A(); d=lambda P:cut(SU(.08,ell(P,(0,.08,.04),(.36,.34,.42)),bx(P,(0,-.17,-.16),(.2,.16,.2),.08)),ell(P,(.15,.03,-.36),(.105,.11,.16)),ell(P,(-.15,.03,-.36),(.105,.11,.16)),ell(P,(0,-.12,-.4),(.045,.07,.12)))
    a.solid(sdf(d,(-.5,-.5,-.55),(.5,.55,.6),.034,760),BONE,INK,.03)
    for s in (-1,1): a.raw(ball(.085,8,(s*.15,.03,-.24)),(26,6,12)); a.raw(ball(.028,6,(s*.15,.03,-.33)),(255,50,40)); a.solid(tube([[s*.3,.22,.02],[s*.56,.34,.0],[s*.64,.62,-.08],[s*.52,.84,-.2]],[.085,.075,.05,.006],6),BONE,INK,.024)
    for i in range(6): a.solid(box(.052,.1,.05,(-.135+.054*i,-.33,-.33)),BONE,INK,.012)
    return a
def roof(w,h,lift,n=7):
    q=np.linspace(-1,1,n); P=[]
    X,Z=np.meshgrid(q,q); m=np.maximum(np.abs(X),np.abs(Z)); y=h*(1-m)**1.5+lift*(np.abs(X*Z))**2.2; top=np.stack([X*w,y,Z*w],-1).reshape(-1,3); bot=top*np.array([1,1,1])-np.array([0,.07,0]); I=np.arange(n*n).reshape(n,n); A_,B,C_,D_=I[:-1,:-1].ravel(),I[:-1,1:].ravel(),I[1:,1:].ravel(),I[1:,:-1].ravel(); f=np.vstack([np.stack([A_,D_,C_],-1),np.stack([A_,C_,B],-1)]); e=np.concatenate([I[0,:],I[1:,-1],I[-1,:-1][::-1],I[1:-1,0][::-1]]); e2=np.roll(e,-1); k=n*n; s=np.vstack([np.stack([e,e2,e2+k],-1),np.stack([e,e2+k,e+k],-1)]); return orient(np.vstack([top,bot]),np.vstack([f,f[:,::-1]+k,s]))
def Shrine():
    a=A(); g=G(6)
    a.solid(box(1.7,.16,1.2,(0,.08,0)),BLK,INK,.03); a.solid(box(1.4,.14,.95,(0,.23,0)),CRED,INK,.026)
    for x in (-.52,.52):
        for z in (-.32,.32): a.solid(tf(lathe([(0,0),(.09,0),(.075,.1),(.075,1.),(.1,1.1),(0,1.1)],8),(x,.3,z)),CRED,INK,.024)
    a.solid(box(1.34,.12,.9,(0,1.42,0)),BLK,INK,.026); a.solid(tf(roof(1.18,.62,.42),(0,1.48,0),s=(1,1,.82)),BLK,INK,.034); a.solid(box(.7,.36,.46,(0,1.98,0)),CRED,INK,.026); a.solid(tf(roof(.72,.5,.34),(0,2.14,0),s=(1,1,.82)),BLK,INK,.03)
    for s in (-1,1): a.solid(tube([[s*.12,2.58,0],[s*.42,2.72,0],[s*.62,3.02,0],[s*.52,3.34,-.04]],[.1,.085,.06,.006],6),BONE,INK,.026)
    a.solid(tf(lathe([(0,0),(.1,0),(.06,.16),(.1,.24),(0,.42)],8),(0,2.56,0)),GOLD,INK,.02)
    a.solid(tf(ball(1,14),(0,.82,-.02),(0,0,0),(.42,.4,.3)),[(20,2,8)]*4,None)
    for i in range(7):
        x=-.33+.11*i; a.solid(tf(cone(.052,.26 if i%2==0 else .2,5),(x,1.2,-.34),(180,0,0)),BONE,INK,.014); a.solid(tf(cone(.052,.24 if i%2 else .18,5),(x,.42,-.34)),BONE,INK,.014)
    th=np.linspace(-1,1,9); P=np.stack([th*.62,1.32-.16*(1-th**2)-.02,np.full(9,-.5)],-1); a.solid(tube(P,.045,6),BONE,INK,.018)
    for i in (2,4,6): a.solid(tf(prism([(-.06,0),(.06,0),(.06,-.12),(-.02,-.12),(-.02,-.24),(-.1,-.24)],.02),(P[i][0],P[i][1]-.03,-.52)),IV,INK,.01)
    for i in range(9): b=g.uniform(-1,1); q=np.array([b*.8,.1,-.62-.1*g.uniform()]); a.solid(ball(.13*g.uniform(.8,1.15),8,q),BONE,INK,.02); a.raw(ball(.035,6,q+np.array([-.045,.02,-.115])),INK); a.raw(ball(.035,6,q+np.array([.045,.02,-.115])),INK)
    return a
def RedCut(seed,n=23):
    a=A(); g=G(20+seed); x=np.linspace(-1,1,n); bow=(.3,.16,.44)[seed]; P=np.stack([x,bow*(1-x*x),np.zeros(n)],-1); wd=np.array([0,1.,0]); pk=(.4,.55,.35)[seed]
    for z in (0,): a.raw(ribbon(P,wd,lens(n,.125,.75,pk)),(226,20,34))
    for z in (.012,-.012): a.raw(ribbon(P+np.array([0,.012,z]),wd,lens(n,.082,.8,pk)),(8,2,8)); a.raw(ribbon((P+np.array([0,.075,z*1.6]))[3:-3],wd,lens(n-6,.014,.8,pk)),(255,226,220))
    for j in range(7): L=g.uniform(.2,.6); c=g.uniform(-.7,.7); q=np.linspace(-.5,.5,5); xx=c+q*L; a.raw(ribbon(np.stack([xx,bow*(1-xx*xx)-g.uniform(.1,.24),np.full(5,g.uniform(-.05,.05))],-1),wd,lens(5,.014)),((226,20,34),(8,2,8))[j%2])
    return a
def swirl(a,c,R0,w,seed,k,n,J,sg,lat=1.1):
    g=G(seed)
    for j in range(J):
        L=g.uniform(1.4,2.8); a0=g.uniform(0,TAU)+sg*k*TAU/n/1.; b0=g.uniform(-lat,lat); b1=b0+g.uniform(-.7,.7); m=15; q=np.linspace(0,1,m); th=a0+sg*L*q; ph=b0+(b1-b0)*q; P=R0*np.stack([np.cos(ph)*np.cos(th),np.sin(ph),np.cos(ph)*np.sin(th)],-1); nn=nrm(P); T=nrm(np.gradient(P,axis=0)); sd=np.cross(T,nn); a.raw(ribbon(P,sd,lens(m,w*g.uniform(.5,1.3),peak=.65)),c[j%len(c)])
def Orb(kind,k,n=4):
    a=A(); C=dict(B=((210,240,255),(52,140,255),(14,60,226),(6,14,90)),R=((255,236,220),(255,74,60),(220,14,34),(80,0,16)),P=((255,232,255),(196,84,255),(120,24,226),(36,2,84)))[kind]
    if kind=="P": a.raw(ball(.56,16),(20,0,40)); a.raw(ball(.3,12),WHITE)
    else: a.raw(ball(.6,16),C[0])
    p,f=ball(.86,20); a.raw((p,f[:,::-1]),C[1]); p,f=ball(.97,20); a.raw((p,f[:,::-1]),C[2]); p,f=ball(1.06,20); a.raw((p,f[:,::-1]),C[3])
    sg={"B":1,"R":-1,"P":1}[kind]; swirl(a,(C[0],C[1],WHITE,C[2]),.7,.075,3,k,n,13,sg); swirl(a,(C[1],C[0],C[2]),.88,.05,8,k,n,9,sg*1.0)
    g=G(15); 
    if kind=="R": # pushes outward
        for j in range(12): d=nrm(g.normal(size=3)); o=((g.uniform()+k/n)%1.); r0=1.05+.5*o; e=math.sin(o*math.pi); s=nrm(np.cross(d,(0.1,1,.2))); q=np.linspace(0,1,5); a.raw(ribbon(d*(r0+q[:,None]*.5*e),s,lens(5,.05*e+.002,peak=.3)),C[j%3])
    else: # drags inward
        for j in range(10): b=g.uniform(-.55,.55); o=((g.uniform()-k/n)%1.); L=1.5; m=11; q=np.linspace(0,1,m); th=j*TAU/10+1.2*L*q*sg-k*TAU/n*sg*.25; r=(1.7-.62*q)*(1-.25*(1-o)); e=math.sin(o*math.pi)**.6; P=np.stack([r*np.cos(th),b*(1-.5*q),r*np.sin(th)],-1); a.raw(ribbon(P,np.array([0,1.,0]),lens(m,.034*e+.001,peak=.75)),C[j%3])
    if kind=="P":
        for j in range(7):
            d=nrm(g.normal(size=3)); s=nrm(np.cross(d,(0,1,.1))); P=np.stack([d*(.95+.17*i)+s*g.normal()*.11*(i>0)*(i<4) for i in range(5)]); a.raw(tube(P,[.03,.034,.026,.018,.003],4),WHITE if j%2 else (240,150,255))
    return a
def Lens():
    a=A(); th=np.linspace(0,TAU,65); w=.012+.03*np.clip(np.sin(th*1.+.6),0,1)**2+.018*np.clip(np.sin(th*2-1),0,1)**3; a.raw(annulus(1-w,1+w*.4,64),(226,244,255)); a.raw(annulus(1-w-.03,1-w-.018,64),(90,160,255)); return a
# ------------------------------------------------------------ neutral energy (tint with Part.Color)
N1,N2,N3,N4=(255,255,255),(178,178,178),(112,112,112),(44,44,44)
def Flame(style,k,n=6):
    """cursed energy licking round the legs. radius about 1, height about 1"""
    a=A(); g=G(50+style); J=(9,8)[style]; t=k/n
    for j in range(J):
        an=j*TAU/J+g.uniform(-.2,.2); H=g.uniform(.55,1.05); rr=g.uniform(.8,1.0); ph=g.uniform(0,TAU); m=9; s=np.linspace(0,1,m); sw=.16*s**1.2
        r=rr*(1+.12*s-.2*s*s)+sw*np.sin(TAU*(s*1.1-t)+ph); th=an+sw*1.2*np.cos(TAU*(s*.9-t)+ph)
        if style==1: r=r+.07*np.sign(np.sin(s*13+ph))*s; th=th+.09*np.sign(np.cos(s*11+ph))*s
        P=np.stack([r*np.cos(th),H*s*(1+.12*math.sin(TAU*t+ph)),r*np.sin(th)],-1); w=(.12,.13)[style]*np.clip(s*6+.25,0,1)*(1-s)**.8*(1+.25*np.sin(TAU*(1.4*s-t)+ph))+.003; rd=(math.cos(an),0,math.sin(an))
        g3=tube(P,w,5,flat=.55); a.raw(g3,N2 if j%2 else N1); p,f=tube(P,w+.022*np.clip(w*20,0,1),5,flat=.6); a.raw((p,f[:,::-1]),N3); p,f=tube(P,w+.046*np.clip(w*20,0,1),5,flat=.65); a.raw((p,f[:,::-1]),N4)
        o=(g.uniform()+t)%1.; e=math.sin(o*math.pi); q=np.array([(rr+.05)*math.cos(an+.2),H*(.8+.6*o),(rr+.05)*math.sin(an+.2)]); a.raw(tf(box(.05,.05,.05),q,(o*200,o*160,0),.2+1.2*e),N1)
    return a
def ZBolt(k):
    a=A(); g=G(70+k); P=art1.jag(g,8,.12); w=np.array([.01,.03,.036,.03,.032,.024,.018,.002])
    def b(P,w): a.raw(tube(P,w,4),N1); p,f=tube(P,w+.024*np.clip(w*30,.2,1),4); a.raw((p,f[:,::-1]),N3)
    b(P,w)
    for i in (2,5): d=nrm(g.normal(size=3)+np.array([0,.7,0])); q=P[i]+d*g.uniform(.16,.3)*np.linspace(0,1,4)[:,None]; q[1:-1]+=g.normal(size=(2,3))*.03; b(q,np.array([.02,.018,.01,.002]))
    return a
def Shard():
    a=A(); a.solid(hull_of(np.array([[0,.5,0],[0,-.5,0],[.16,.04,0],[-.16,.04,0],[0,.04,.13],[0,.04,-.13]])),[N3,N2,N1,N1],N4,.03); return a
S3=dict(**{"Insect_%d"%(i+1):(lambda i=i:Insect(i)) for i in range(3)},RootA=lambda:Root(1,1.6,2.3,1.35,.95),RootB=lambda:Root(4,.8,1.5,1.75,1.05,.13,7,30),**{"Flower_%d"%(i+1):(lambda i=i:Flower(i)) for i in range(3)},Horn=Horn,Petal=Petal,**{"Fish_%d"%(i+1):(lambda i=i:Fish(i)) for i in range(3)},**{"Wave_%d"%(i+1):(lambda i=i:Wave(i)) for i in range(4)},**{"Coil_%d"%(i+1):(lambda i=i:Coil(i)) for i in range(3)},
 LavaA=lambda:Lava(3),LavaB=lambda:Lava(5),LavaC=lambda:Lava(8),Crater=Crater,Fissure=Fissure,**{"LHandR_%d"%(i+1):(lambda i=i:LHand(i,1)) for i in range(2)},**{"LHandL_%d"%(i+1):(lambda i=i:LHand(i,-1)) for i in range(2)},**{"Soul_%d"%(i+1):(lambda i=i:Soul(i)) for i in range(3)},Stitch=Stitch)
S4=dict(Wheel=Wheel,ExSword=ExSword,Seven=Seven,Reel=Reel,Coin=Coin,ClawR=lambda:Claw(1),ClawL=lambda:Claw(-1),Crown=Crown,WRing=WRing,Skull=Skull,Shrine=Shrine,**{"RedCut_%d"%(i+1):(lambda i=i:RedCut(i)) for i in range(3)},**{"Orb%s_%d"%(c,i+1):(lambda i=i,c=c:Orb(c,i)) for c in "BRP" for i in range(4)},Lens=Lens,
 **{"FlameA_%d"%(i+1):(lambda i=i:Flame(0,i)) for i in range(6)},**{"FlameB_%d"%(i+1):(lambda i=i:Flame(1,i)) for i in range(6)},**{"ZBolt_%d"%(i+1):(lambda i=i:ZBolt(i)) for i in range(4)},Shard=Shard)
if __name__=="__main__":
    import time; t=time.time(); skip=("_3","_4","_5","_6"); board([(n,f()) for n,f in S3.items() if not n.endswith(skip) or n.startswith(("Flower","Insect"))],"out/s3.jpg",8,230,230); print(time.time()-t); board([(n,f()) for n,f in S4.items() if not n.endswith(skip) or n.startswith("RedCut")],"out/s4.jpg",8,230,230); print(time.time()-t)
