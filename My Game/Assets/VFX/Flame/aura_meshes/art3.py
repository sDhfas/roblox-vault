from auralib import *
from art1 import G,GOLD
from art2 import BONE,LAVA,BARK,FIRE
A=lambda:Art()
def rbox(w,h,d,r,c=(0,0,0)):
    P=[]; 
    for sx in (-1,1):
        for sy in (-1,1):
            for sz in (-1,1):
                for a,b,e in ((r,0,0),(0,r,0),(0,0,r)): P.append([sx*(w/2-a),sy*(h/2-b),sz*(d/2-e)])
    p,f=hull_of(np.array(P)); return p+np.array(c),f
WOOD=R((150,96,60),.42,(30,12,30)); IRON=R((112,118,140),.55,(16,12,34)); INDI=R((74,70,150),.45,(12,8,34))
def barrel(w,h,d,n=8,open_=True):
    t=np.linspace(0,np.pi,n+1); o=np.stack([np.cos(t)*d/2,np.sin(t)*h],-1); g=prism(o,w); return tf(g,r=(0,90,0))
def tag(a,x,y,z,ry=0,c=(240,228,196),ink=(200,30,40)):
    a.solid(tf(box(.34,.62,.03),(x,y,z),(0,ry,-4)),R(c,.5,(120,80,70)),INK,.018)
    for i,(dx,dy,w,h) in enumerate(((0,.17,.2,.03),(0,.05,.03,.24),(-.05,-.06,.13,.03),(.05,-.16,.12,.03))): a.raw(tf(tf(sheet([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],-.02,"xy"),(dx,dy,0)),(x,y,z),(0,ry,-4)),ink)
def C1b():
    a=A(); w,h,d=2.5,1.15,1.6
    for i in range(4): a.solid(rbox(w,.27,d,.04,(0,.15+.285*i,0)),WOOD if i%2 else R((134,82,52),.4,(30,12,30)),INK,.024)
    for x in (-.98,.98): a.solid(rbox(.2,h+.1,d+.1,.03,(x,.57,0)),IRON,INK,.022)
    for x in (-.98,.98):
        for y in (.18,.57,.96): a.solid(ball(.05,7,(x,y,-d/2-.06)),IRON,INK,.012)
    a.solid(rbox(w+.12,.13,d+.12,.03,(0,.05,0)),IRON,INK,.024); return a
def C1l():
    a=A(); w,h,d=2.5,.62,1.6; a.solid(barrel(w,h,d),WOOD,INK,.03)
    for x in (-.98,.98): g=barrel(.2,h+.05,d+.1); a.solid(tf(g,(x,0,0)),IRON,INK,.022)
    a.solid(rbox(w+.08,.1,d+.08,.03,(0,.03,0)),IRON,INK,.022)
    for x,y in ((0,.27),(0,.03),(-.12,.15),(.12,.15)): a.solid(tf(prism([(0,-.1),(.1,0),(0,.1),(-.1,0)],.05),(x,y,-.84),(0,0,0)),GOLD,INK,.016)
    P=np.array([[-1.2,.16,-.62],[-.75,-.02,-.94],[-.3,-.1,-.96],[.0,-.14,-.98],[.3,-.1,-.96],[.75,-.02,-.94],[1.2,.16,-.62]]); a.solid(tube(P,.055,6),R((226,206,160),.5,(90,60,50)),INK,.02)
    for x in (-.55,.55): tag(a,x,-.36,-.95)
    return a
NAVY2=R((44,62,128),.4,(8,8,34)); STL=R((196,206,226),.65,(40,46,90)); IC=(150,226,255)
def C2b():
    a=A(); w,h,d=2.7,1.25,1.75; a.solid(rbox(w,h,d,.1,(0,h/2+.08,0)),NAVY2,INK,.03); a.raw(box(w+.02,.07,d+.02,(0,1.29,0)),IC)
    for x in (-1,1):
        for z in (-1,1): a.solid(rbox(.34,h+.12,.34,.06,(x*(w/2-.1),h/2+.08,z*(d/2-.1))),STL,INK,.024)
    a.solid(rbox(w+.16,.16,d+.16,.05,(0,.08,0)),STL,INK,.026)
    for x in (-.62,.62):
        a.solid(rbox(.62,.7,.08,.04,(x,.68,-d/2-.02)),R((30,42,96),.4,(6,6,26)),INK,.018); a.raw(box(.4,.045,.1,(x,.9,-d/2-.03)),IC); a.raw(box(.4,.045,.1,(x,.46,-d/2-.03)),IC); a.raw(box(.28,.045,.1,(x,.68,-d/2-.03)),IC)
    return a
def C2l():
    a=A(); w,h,d=2.7,.5,1.75; P=np.array([[sx*(w/2),0,sz*(d/2)] for sx in(-1,1) for sz in (-1,1)]+[[sx*(w/2),.22,sz*(d/2)] for sx in(-1,1) for sz in (-1,1)]+[[sx*(w/2-.3),h,sz*(d/2-.3)] for sx in(-1,1) for sz in (-1,1)]); a.solid(hull_of(P),NAVY2,INK,.03)
    for x in (-1,1):
        for z in (-1,1): a.solid(hull_of(np.array([[x*(w/2+.05),-.02,z*(d/2+.05)],[x*(w/2-.3),-.02,z*(d/2+.05)],[x*(w/2+.05),-.02,z*(d/2-.3)],[x*(w/2+.05),.24,z*(d/2+.05)],[x*(w/2-.3),.24,z*(d/2+.05)],[x*(w/2+.05),.24,z*(d/2-.3)],[x*(w/2-.32),h+.04,z*(d/2-.32)]])),STL,INK,.022)
    a.solid(tf(lathe([(0,-.05),(.4,-.05),(.44,0),(.4,.05),(0,.05)],20),(0,.06,-d/2-.06),(90,0,0)),GOLD,INK,.026); q=np.linspace(.1,1,30); th=q*2.6*TAU; a.raw(tube(np.stack([.31*q*np.cos(th),.06+.31*q*np.sin(th),np.full(30,-d/2-.13)],-1),.022,4),INK)
    a.raw(box(1.5,.05,.06,(0,h+.02,0)),IC); a.raw(box(.06,.05,.8,(0,h+.02,0)),IC); return a
FLSH=[(24,8,22),(58,18,38),(104,34,52),(170,72,74)]
def C3b():
    a=A(); g=G(4); w,h,d=2.8,1.25,1.8
    def f(P): return SU(.16,bx(P,(0,.72,0),(w/2,h/2,d/2),.3),*[ell(P,(x,.3+.1*(i%2),-.82+.06*(i%3)),(.34,.3,.2)) for i,x in enumerate((-1.1,-.55,0,.55,1.1))])
    def pt(p,n,b,c): v=np.sin(p[:,0]*3.1+1.2*np.sin(p[:,1]*4))+np.sin(p[:,1]*3.7+1.3*np.sin(p[:,0]*2.2))+.5*np.sin(p[:,2]*6); c[np.abs(v)<.16]=(255,110,24); c[np.abs(v)<.055]=(255,226,110); return c
    a.solid(sdf(f,(-1.8,-.1,-1.3),(1.8,1.55,1.3),.065,1700),FLSH,INK,.034,pt); a.solid(rbox(2.5,.08,1.5,.03,(0,1.34,0)),[(20,4,10)]*4,None)
    for i in range(11): x=-1.2+.24*i; a.solid(tf(cone(.105,.36+.12*(i%2),6),(x,1.28,-.82),(-14,0,0)),BONE,INK,.022)
    for s in (-1,1):
        for i in range(4): a.solid(tf(cone(.095,.36,6),(s*1.32,1.28,-.5+.36*i),(0,0,-s*14)),BONE,INK,.02)
        for z in (-.7,.7): P=np.array([[s*1.2,.5,z*.8],[s*1.62,.44,z*1.05],[s*1.74,.12,z*1.2],[s*1.95,.02,z*1.3]]); a.solid(tube(P,[.2,.16,.12,.02],7),BARK,INK,.03)
    return a
def C3l():
    a=A(); w,d=2.8,1.8
    f=lambda P:np.maximum(SU(.14,ell(P,(0,.0,0),(1.46,.78,.98)),ell(P,(0,.45,-.55),(.52,.42,.42))),-P[:,1])
    def pt(p,n,b,c): v=np.sin(p[:,0]*3.4+1.2*np.sin(p[:,2]*4))+np.sin(p[:,2]*3.9+1.3*np.sin(p[:,0]*2.4))+.5*np.sin(p[:,1]*6); c[np.abs(v)<.16]=(255,110,24); c[np.abs(v)<.055]=(255,226,110); return c
    a.solid(sdf(f,(-1.7,-.05,-1.3),(1.7,1.1,1.3),.065,1400),FLSH,INK,.034,pt)
    a.solid(tf(ball(1,16),(0,.44,-.92),(0,0,0),(.33,.27,.16)),[(214,190,150),(244,230,196),(255,250,226),WHITE],INK,.03); a.raw(tf(ball(1,12),(0,.44,-1.03),(0,0,0),(.15,.2,.08)),(226,40,30)); a.raw(tf(ball(1,8),(0,.44,-1.09),(0,0,0),(.045,.17,.05)),INK)
    for i in range(11): x=-1.2+.24*i; a.solid(tf(cone(.1,.34+.12*((i+1)%2),6),(x+.02,.05,-.86+.12*abs(x)**2*.4),(194,0,0)),BONE,INK,.022)
    for s in (-1,1): a.solid(tube([[s*.75,.55,0],[s*1.15,.85,.02],[s*1.35,1.25,-.1],[s*1.2,1.6,-.3]],[.2,.16,.1,.012],7),BONE,INK,.03)
    return a
OBS=[(10,6,26),(26,16,62),(54,34,116),(128,96,220)]; VIO=R((186,110,255),.7,(40,0,90))
def hexp(r,y,r0=0): t=np.arange(6)*TAU/6+TAU/12; return np.stack([r*np.cos(t),np.full(6,y),r*np.sin(t)],-1)
def C4b():
    a=A(); a.solid(hull_of(np.vstack([hexp(.7,-.5),hexp(1.34,.25),hexp(1.42,1.),hexp(1.3,1.25)])),OBS,INK,.034); a.raw(hull_of(np.vstack([hexp(1.36,1.2),hexp(1.36,1.3)])),(255,226,255))
    for i in range(6):
        t=i*TAU/6+TAU/12; c,s=math.cos(t),math.sin(t); P=np.array([[.72*c,-.52,.72*s],[1.37*c,.25,1.37*s],[1.46*c,1.,1.46*s],[1.36*c,1.27,1.36*s]]); a.solid(tube(P,[.05,.075,.08,.06],6),GOLD,INK,.024)
        u=t+TAU/12; c,s=math.cos(u),math.sin(u); k=1.42*math.cos(math.pi/6); col=(R((70,150,255),.7,(8,20,110)),R((255,70,80),.65,(100,0,30)),VIO)[i%3]; m=np.array([k*c*.99,.66,k*s*.99]); g=hull_of(np.array([[0,.3,0],[0,-.3,0],[.19,0,0],[-.19,0,0],[0,0,.12],[0,0,-.12]])); a.solid(tf(g,m,(0,90-math.degrees(u),0)),col,INK,.022); a.solid(tf(ring(.27,.03,14,5,"z"),m,(0,90-math.degrees(u),0),(.85,1.25,1)),GOLD,INK,.014)
    a.solid(tf(lathe([(0,0),(.16,.1),(.24,.36),(0,.5)],6),(0,-.95,0)),VIO,INK,.026); return a
def C4l():
    a=A(); a.solid(hull_of(np.vstack([hexp(1.34,0),hexp(1.4,.14),hexp(.72,.72),hexp(.4,.86)])),OBS,INK,.034)
    for i in range(6):
        t=i*TAU/6+TAU/12; c,s=math.cos(t),math.sin(t); a.solid(tube([[1.4*c,.0,1.4*s],[1.45*c,.16,1.45*s],[.76*c,.76,.76*s],[.4*c,.92,.4*s]],[.06,.075,.06,.045],6),GOLD,INK,.024); q=np.array([1.42*c,.12,1.42*s]); a.solid(tube([q,q+np.array([.22*c,.3,.22*s]),q+np.array([.16*c,.72,.16*s])],[.075,.06,.004],5),GOLD,INK,.022)
    a.solid(tf(ring(.44,.05,18,6),(0,.9,0)),GOLD,INK,.02); a.solid(tf(hull_of(np.array([[0,.95,0],[0,-.2,0]]+[[.3*math.cos(i*TAU/6),.3,.3*math.sin(i*TAU/6)] for i in range(6)])),(0,1.,0)),VIO,INK,.028)
    for i in range(3): t=i*TAU/3+.5; a.solid(tf(hull_of(np.array([[0,.5,0],[0,-.1,0],[.12,.12,0],[-.12,.12,0],[0,.12,.12],[0,.12,-.12]])),(.34*math.cos(t),.92,.34*math.sin(t)),(math.sin(t)*-24,0,-math.cos(t)*24)),VIO,INK,.022)
    return a
S5=dict(Crate1B=C1b,Crate1L=C1l,Crate2B=C2b,Crate2L=C2l,Crate3B=C3b,Crate3L=C3l,Crate4B=C4b,Crate4L=C4l)
LIDY=(1.16,1.33,1.3,1.27)
def whole(i,open_=0.):
    b=S5["Crate%dB"%(i+1)](); l=S5["Crate%dL"%(i+1)](); a=Art(); 
    for P,F,C in zip(b.P,b.F,b.C): a.P.append(P);a.F.append(F+0);a.C.append(C)
    n=b.n; 
    for P,F,C in zip(l.P,l.F,l.C): a.P.append(P+np.array([0,LIDY[i],0]));a.F.append(F+n);a.C.append(C)
    a.n=b.n+l.n; return a
if __name__=="__main__":
    import art1,art2
    board([("crate%d"%(i+1),whole(i)) for i in range(4)]+[(n,f()) for n,f in S5.items()],"out/s5.jpg",4,420,340); board([(n,(art1.S1|art1.S2|art2.S3|art2.S4)[n]()) for n in ("ExSword","Seven","Feather","Fish_1","Insect_1","Crow_1","DogB","Steam_2")],"out/s6.jpg",8,220,220)
