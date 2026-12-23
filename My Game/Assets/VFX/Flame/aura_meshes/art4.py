"""Body shells: the energy that stands round a whole body. Real studs, feet at y=0, radius about 2, height about 6.
Most faces look INWARDS only: the half that is nearest to a camera is culled, so a shell never covers the body it belongs to.
From every side you see the energy standing BEHIND the body, like the auras in the anime."""
from auralib import *
import art1
A=Art; G=np.random.default_rng
N1,N2,N3,N4=(255,255,255),(178,178,178),(112,112,112),(44,44,44)
def inward(p,f):
    a,b,c=p[f[:,0]],p[f[:,1]],p[f[:,2]]; n=np.cross(b-a,c-a); m=(a+b+c)/3; f=f.copy(); k=(n[:,0]*m[:,0]+n[:,2]*m[:,2])>0; f[k]=f[k][:,::-1]; return p,f
def both(p,f): return p,np.vstack([f,f[:,::-1]])
def barrel(s,R,mid=.3,top=.45): return R*(1+mid*np.sin(np.clip(s,0,1)*np.pi*.85))*(1-top*np.clip(s,0,1)**2.2)
def strips(cols):
    """cols: list of (n,3) lines side by side -> quads between neighbours"""
    out=[]
    for a,b in zip(cols[:-1],cols[1:]):
        n=len(a); p=np.empty((2*n,3)); p[0::2]=a; p[1::2]=b; i=np.arange(n-1)*2; out.append((p,np.concatenate([np.stack([i,i+1,i+3],-1),np.stack([i,i+3,i+2],-1)])))
    return out
def tongue(a,th0,H,R,W,t,ph,col,m=15,sway=.3,lean=0.,freq=1.15,y0=0.,ink=.085,core=.5,mid=.3,top=.45,HR=6.5,hook=0.,zig=0.,peak=.16,power=.85):
    s=np.linspace(0,1,m); h=H*(1+.07*math.sin(TAU*t+ph)); y=y0+h*s; r=barrel(y/HR,R,mid,top)
    lat=sway*s**1.15*np.sin(TAU*(freq*s-t)+ph)+lean*s**1.3
    if zig: lat=lat+zig*np.where(np.arange(m)%2==0,1,-1)*np.clip(s*3,0,1)*(1-s)**.3
    w=W*np.where(s<peak,.86+.14*s/peak,((1-s)/(1-peak))**power)*(1+.2*np.sin(TAU*(1.5*s-t)+ph*1.7)); w=np.maximum(w,0.)
    if hook: lat=lat+hook*np.clip((s-.7)/.3,0,1)**2
    wm=np.maximum(w-ink*(1.15-.5*s),0); wc=np.maximum(w*core-ink*.55,0)*np.clip((.86-s)/.2,0,1); sh=.22*w*np.sin(TAU*(1.1*s-t)+ph+1.) # the bright part wanders inside the tongue
    sh=np.clip(sh,-(wm-wc),(wm-wc))
    def line(u,dr=0.): th=th0+(lat+u)/np.maximum(r,.4); return np.stack([(r+dr)*np.cos(th),y,(r+dr)*np.sin(th)],-1)
    L=[line(-w),line(-wm),line(sh-wc),line(sh+wc),line(wm),line(w)]
    for q,c in zip(strips(L),(col[0],col[1],col[2],col[1],col[0])): a.raw(inward(*q),c)
def spark(a,th,y,r,k,col,tall=1.7):
    if k<.02: return
    q=np.array([[0,tall,0],[.62,0,0],[0,-tall*.8,0],[-.62,0,0]])*k; c,s=np.cos(th),np.sin(th); p=np.stack([r*c-s*q[:,0],y+q[:,1],r*s+c*q[:,0]],-1); a.raw(both(p,np.array([[0,1,2],[0,2,3]])),col)
# ------------------------------------------------------------ flipbooks
def Flare(k,n=6):
    """cursed energy at its purest: tall sharp tongues with a slow turn in them, white inside"""
    a=A(); g=G(21); t=k/n; NAVY,BLUE,SKY,ICE=(10,18,84),(26,84,250),(104,196,255),(236,252,255)
    for j in range(12):
        an=j*TAU/12+g.uniform(-.1,.1); big=j%3==0; tongue(a,an,g.uniform(6.2,7.6) if big else g.uniform(3.4,5.4),2.08,g.uniform(.74,.92) if big else g.uniform(.62,.8),t,g.uniform(0,TAU),(NAVY,BLUE,SKY),sway=.36,lean=.6,hook=.35*(1 if j%2 else -.4),ink=.1,core=.5)
    for j in range(11):
        an=(j+.5)*TAU/11+g.uniform(-.1,.1); tongue(a,an,g.uniform(1.7,3.9),1.84,g.uniform(.4,.54),t,g.uniform(0,TAU),(BLUE,SKY,ICE),sway=.24,lean=.45,ink=.08,core=.62,m=11)
    for j in range(12):
        o=(g.uniform()+t)%1.; an=g.uniform(0,TAU)+.5*o; spark(a,an,3.6+4.4*o,2.1-.7*o,.21*math.sin(o*math.pi),(ICE,SKY,BLUE)[j%3])
    return a
def scroll(a,th0,L,R,W,t,ph,sg,turn,col,s0=.5,m=22,lean=.15,ink=.12,core=.5,x0=0.):
    """a tongue that rolls over: the heading turns faster and faster, so the end is a spiral"""
    s=np.linspace(0,1,m); z=np.clip((s-s0)/(1-s0),0,1); A=math.radians(turn)*(1+.1*math.sin(TAU*t+ph)); phi=np.pi/2-sg*(lean*np.sin(s*np.pi)+A*z**1.7)+.16*np.sin(TAU*(s-t)+ph)*s*(1-z); ds=L*(1+.05*math.sin(TAU*t+ph))/(m-1)
    X=x0+np.concatenate([[0],np.cumsum(np.cos(phi[1:])*ds)]); Y=np.concatenate([[0],np.cumsum(np.sin(phi[1:])*ds)]); nx,ny=-np.sin(phi),np.cos(phi); w=W*np.clip(1-s,0,1)**.55*(1+.12*np.sin(TAU*(1.3*s-t)+ph))*(1-.35*z); w[-1]=0
    wm=np.maximum(w-ink*(1.1-.5*s),0); wc=np.maximum(w*core-ink*.5,0)*np.clip((.95-s)/.2,0,1); sh=-sg*.18*w; sh=np.clip(sh,-(wm-wc),(wm-wc))
    def line(u): x,y=X+nx*u,Y+ny*u; r=np.maximum(barrel(np.clip(y,0,9)/6.5,R,.3,.3),1.); th=th0+x/r; return np.stack([r*np.cos(th),np.maximum(y,0),r*np.sin(th)],-1)
    M=[line(-w),line(-wm),line(sh-wc),line(sh+wc),line(wm),line(w)]
    for q,c in zip(strips(M),(col[0],col[1],col[2],col[1],col[0])): a.raw(inward(*q),c)
def Curl(k,n=6):
    """heavy energy that rolls over at the tips, like the clouds in old prints"""
    a=A(); g=G(45); t=k/n; WINE,ROSE,PINK,SNOW=(58,14,48),(206,70,146),(255,166,214),(255,246,252)
    for j in range(8):
        an=j*TAU/8+g.uniform(-.08,.08); big=j%2==0; sg=1 if j%4<2 else -1; scroll(a,an,(g.uniform(7.4,8.8) if big else g.uniform(5.,6.)),2.12,.62 if big else .5,t,g.uniform(0,TAU),sg,g.uniform(300,350),(WINE,ROSE,PINK),s0=.44)
    for j in range(8):
        an=(j+.5)*TAU/8+g.uniform(-.08,.08); sg=-1 if j%4<2 else 1; scroll(a,an,g.uniform(3.,4.2),1.88,.42,t,g.uniform(0,TAU),sg,g.uniform(260,320),(ROSE,PINK,SNOW),s0=.4,m=16,ink=.09,core=.6)
    for j in range(8):
        o=(g.uniform()+t)%1.; an=g.uniform(0,TAU); spark(a,an,2.4+4.6*o,2.15-.6*o,.2*math.sin(o*math.pi),(SNOW,PINK)[j%2],1.)
    return a
def Blaze(k,n=6):
    """a real fire: two rows, the inner one shorter and hotter"""
    a=A(); g=G(5); t=k/n
    for j in range(11):
        an=j*TAU/11+g.uniform(-.1,.1); tongue(a,an,g.uniform(3.4,6.4),1.95,g.uniform(.72,.98),t,g.uniform(0,TAU),((104,14,8),(214,52,8),(246,120,16)),sway=.3,lean=-.3,ink=.12,core=.55)
    for j in range(12):
        an=(j+.5)*TAU/12+g.uniform(-.1,.1); tongue(a,an,g.uniform(1.5,3.3),1.7,g.uniform(.5,.66),t,g.uniform(0,TAU),((238,96,12),(252,178,48),(255,242,160)),sway=.2,lean=-.2,ink=.1,core=.6,m=11)
    for j in range(12):
        o=(g.uniform()+t)%1.; an=g.uniform(0,TAU); spark(a,an,2.6+4.4*o,1.9-.5*o,.17*math.sin(o*math.pi),((246,120,16),(252,196,60),(214,52,8))[j%3],1.4)
    return a
def Shade(k,n=5):
    """black smoke with a lit edge. All puffs lie on one wavy sheath, all lit edges on a second sheath just behind it:
    so only the outline of the whole cloud is lit. The waves run upwards"""
    a=A(); g=G(9); t=k/n; J=14; c8=np.arange(10)/10*TAU
    def field(th,y): y=np.asarray(y,float); return barrel(np.clip(y/6.6,0,1.2),2.0,.2,.42)*(1+.085*np.sin(2.3*y-TAU*t+2*th)*np.clip(y,0,1)+.05*np.sin(4.1*y-2*TAU*t-3*th))
    def disc(th,y,off,q,col):
        x=np.cos(c8)*q; z=y+np.sin(c8)*q*1.12; tt=th+x/2.3; r=field(tt,z)+off; r0=float(field(th,y))+off; p=np.vstack([np.stack([r*np.cos(tt),z,r*np.sin(tt)],-1),[[r0*math.cos(th),y,r0*math.sin(th)]]]); i=np.arange(10); a.raw(inward(p,np.stack([i,(i+1)%10,np.full(10,10)],-1)),col)
    for j in range(J):
        an=j*TAU/J+g.uniform(-.12,.12); big=j%2==0; H=g.uniform(5.2,6.8) if big else g.uniform(3.,4.6); ph=g.uniform(0,TAU); M=8
        for i in range(M):
            s=((i+t)/M); y=.15+H*s; q=(.86*(1-s)**.7+.05)*(1+.13*math.sin(ph+i*2.1))*min(1,s*9+.3); th=an+(.3*s*math.sin(TAU*(s*1.1)+ph)+.35*s)/2.3
            disc(th,y,.075,q+.08,N1); disc(th,y,.012*(j%2),q,(9,5,15))
        s=np.linspace(0,1,9); y=H*(.8+.44*s); th=an+(.32*np.sin(TAU*(s*.6+.9-t)+ph)*(1-.3*s)+.35)/2.3; w=.32*(1-s)**.8
        for off,ww,c in ((.075,w+.08*(1-s),N1),(0,w,(9,5,15))): L=[(lambda tt: np.stack([(field(tt,y)+off)*np.cos(tt),y,(field(tt,y)+off)*np.sin(tt)],-1))(th+u*ww/2.3) for u in (-1,0,1)]; [a.raw(inward(*q),c) for q in strips(L)]
    return a
def Chunk(k,n=4):
    """energy that is as hard as stone: flat slabs with broken corners, lit from inside"""
    a=A(); g=G(31); t=k/n; J=10; DARK,SLATE,STEEL,PALE=(16,20,38),(64,84,130),(120,160,226),(222,238,255)
    for j in range(J):
        an=j*TAU/J+g.uniform(-.1,.1); big=j%2==0; H=(g.uniform(5.,6.6) if big else g.uniform(2.6,3.8))*(1+.1*math.sin(TAU*t+j*2.4)); W=g.uniform(.8,1.) if big else g.uniform(.7,.85); r0=2.5 if big else 2.2; f=G(100+j*7+k*31); lean=g.uniform(-.12,.12)
        base=np.array([[-1,0],[-.92,.34],[-1.05,.5],[-.6,.72],[-.42,.74],[.12,1.],[.36,.8],[.62,.76],[.8,.42],[1.02,.36],[1,0]]); q=base+f.uniform(-.05,.05,base.shape); q[0,1]=q[-1,1]=0; q=q*np.array([(-1)**j,1]); o=np.array([math.cos(an),0,math.sin(an)]); e=np.array([-math.sin(an),0,math.cos(an)])
        def put(poly,d,c): T=earclip(poly); y=poly[:,1]*H; a.raw(inward(o*(r0-.16*(y/6)[:,None]**2*2-d)+e*(poly[:,0]*W+lean*y)[:,None]+np.array([0,1.,0])*y[:,None],T),c)
        put(q,0,DARK); put(q*np.array([.86,.955]),.03,SLATE if j%2 else STEEL); put(q*np.array([.5,.8])+np.array([.12*(1 if j%2 else -1),0]),.06,STEEL if j%2 else PALE)
    for j in range(9):
        o=(g.uniform()+t)%1.; an=g.uniform(0,TAU); spark(a,an,1.2+5.4*o,2.2,.22*math.sin(o*math.pi),(PALE,STEEL)[j%2],1.)
    return a
def Volt(k):
    """a cage of black lightning, another one every frame"""
    a=A(); g=G(60+k)
    def bolt(P,w):
        for add,c in ((0,(6,2,8)),(.05,(255,30,42)),(.085,(255,206,206))):
            q,f=tube(P,w+add*np.clip(w*12,.12,1),5); a.raw((q,f if add==0 else f[:,::-1]),c)
    for j in range(6):
        an=j*TAU/6+g.uniform(-.3,.3); m=9; H=g.uniform(4.6,7.6); s=np.linspace(0,1,m); y=H*s+np.concatenate([[0],g.uniform(-.22,.22,m-2),[0]]); r=barrel(s,2.15,.22,.3)+np.concatenate([[.5],g.normal(size=m-1)*.13]); th=an+np.cumsum(np.concatenate([[0],g.normal(size=m-1)*.24]))
        P=np.stack([r*np.cos(th),y,r*np.sin(th)],-1); w=np.array([.03,.085,.1,.075,.09,.07,.055,.035,.004])*g.uniform(.8,1.25); bolt(P,w)
        for i in (2,4,6):
            if g.uniform()<.25: continue
            d=nrm(np.array([-math.sin(th[i]),g.uniform(-.2,.9),math.cos(th[i])])*np.array([g.choice([-1,1])]*3)*np.array([1,1,1])); d[1]=abs(d[1])*.7; L=g.uniform(.8,1.9); q=P[i]+d*L*np.linspace(0,1,5)[:,None]; q[1:-1]+=g.normal(size=(3,3))*.13; bolt(q,np.array([.05,.05,.036,.022,.003]))
    return a
def Wisp(k,n=5):
    """souls: soft tadpoles that swim upwards round the body"""
    a=A(); g=G(77); t=k/n
    for j in range(9):
        an=j*TAU/9+g.uniform(-.1,.1); tongue(a,an,g.uniform(1.7,3.2),2.2,g.uniform(.66,.86),t,g.uniform(0,TAU),(N4,N3,N2),sway=.26,lean=.5,ink=.09,m=11)
    for j in range(20):
        o=(j/20*2.+g.uniform(0,.1)+t)%1.; an=j*TAU/20*7+g.uniform(-.2,.2); m=13; q=np.linspace(0,1,m); L=g.uniform(2.2,3.2); e=math.sin(np.clip(o,0,1)*math.pi)**.55; big=j%2==0
        y=-.6+6.6*o+L*q*.9; s=np.clip(y/6.6,0,1.1); r=barrel(s,2.15,.22,.4); th=an+(1.1*o+.42*q*L/2+.13*np.sin(TAU*(q*1.1-t*2)+j))
        w=(.6 if big else .36)*e*np.where(q<.78,(q/.78)**1.5,np.sqrt(np.clip(1-((q-.78)/.22)**2,0,1)))+.001
        def line(u,dr): tt=th+u/r; return np.stack([(r+dr)*np.cos(tt),y,(r+dr)*np.sin(tt)],-1)
        for off,ww,c in ((.06,w+.09*np.clip(w*9,0,1),N4),(.03,w,N2),(0.,np.maximum(w*.62-.02,0)*np.clip((q-.3)*3,0,1),N1)): [a.raw(inward(*qq),c) for qq in strips([line(ww*u,off) for u in (-1,-.5,0,.5,1)])]
        if big and e>.6:
            for sx in (-1,1): # two hollow eyes
                i=9; tt=th[i]+sx*.19/r[i]; spark2=np.array([[0,.19],[.1,0],[0,-.19],[-.1,0]])*e; p=np.stack([(r[i]-.02)*np.cos(tt+spark2[:,0]/r[i]),y[i]+spark2[:,1],(r[i]-.02)*np.sin(tt+spark2[:,0]/r[i])],-1); a.raw(inward(p,np.array([[0,1,2],[0,2,3]])),(24,20,40))
    return a
GREEN,YEL,PINK=((20,120,66),(60,255,150)),((150,110,10),(255,226,70)),((130,16,80),(255,80,180))
def Dance(k,n=6):
    """a ring of lamps that jumps to the music: green, yellow, pink on top"""
    a=A(); J=26; r=2.2; t=k/n
    for j in range(J):
        an=j*TAU/J; v=.5+.5*math.sin(TAU*(2*t)+j*TAU/J*3)*math.sin(TAU*t+j*1.7); lv=int(round(2+8*v*(1 if j%2 else .72)))
        for i in range(lv):
            c=(GREEN if i<5 else YEL if i<8 else PINK); y=.12+i*.56; w=.2/r; rr=float(barrel(np.array([y/6.5]),r,.12,.1)[0])
            for off,wx,h,cc in ((.03,w*1.25,.23,c[0]),(0,w,.17,c[1])):
                tt=np.array([an-wx,an+wx,an+wx,an-wx]); yy=np.array([y-h,y-h,y+h,y+h])+.2; a.raw(inward(np.stack([(rr+off)*np.cos(tt),yy,(rr+off)*np.sin(tt)],-1),np.array([[0,1,2],[0,2,3]])),cc)
    return a
def CutCage(k):
    """dismantle: thin cuts that cross each other in the air all around"""
    a=A(); g=G(200+k)
    for j in range(13):
        d=nrm(np.array([g.normal(),g.normal()*.8,g.normal()])); c=np.array([math.cos(j*2.4),0,math.sin(j*2.4)])*g.uniform(2.1,2.7)+np.array([0,g.uniform(.6,5.8),0]); rad=nrm(c*np.array([1,0,1])); d=nrm(d-rad*(d@rad)); L=g.uniform(2.6,5.6); q=np.linspace(-.5,.5,11)
        P=c+d*(L*q)[:,None]-rad*(.5*(2*q)**2)[:,None]*.6; s=nrm(np.cross(d,rad)); w=lens(11,g.uniform(.05,.1),.9,g.uniform(.3,.7))
        for off,ww,col in ((0,w+.05*np.clip(w*20,.15,1),(255,40,46)),(.012,w,(16,4,10))):
            for sg in (-1,1): p,f=ribbon(P+rad*off*sg,s,ww,False); n=np.cross(p[f[0,1]]-p[f[0,0]],p[f[0,2]]-p[f[0,0]]); a.raw((p,f if (n@rad)*sg>0 else f[:,::-1]),col)
    return a
def Veil(k,n=3):
    """simple domain: a curtain of thin light, higher and lower like breath. Radius 1, scale x and z"""
    a=A(); g=G(3); J=44; t=k/n
    for j in range(J):
        an=j*TAU/J; h=(.7+2.6*(.5+.5*math.sin(j*TAU/J*3+TAU*t))*(.45+.55*g.uniform()))*(1.25 if j%4==0 else .8); w=(.022 if j%4==0 else .013); p=np.array([[math.cos(an-w),0,math.sin(an-w)],[math.cos(an+w),0,math.sin(an+w)],[math.cos(an),h,math.sin(an)]]); a.raw(inward(p,np.array([[0,1,2]])),(236,250,255) if j%4==0 else (130,196,236))
    return a
# ------------------------------------------------------------ single pieces
def Lattice():
    """a body drawn in light: the lines a thing is made along before it is real"""
    a=A(); J=9; MINT,PALE=(70,226,160),(214,255,236)
    def pt(j,y): r=barrel(np.array([y/6.4]),2.1,.16,.42)[0]; th=j*TAU/J; return np.array([r*math.cos(th),y,r*math.sin(th)])
    rows=9; H=6.6/rows; g=G(4)
    def seg(p,q,w,c): d=nrm(q-p); m=(p+q)/2; rad=nrm(m*np.array([1,0,1])); s=nrm(np.cross(d,rad)); a.raw(ribbon(np.stack([p,(p+q)/2,q]),s,w),c)
    for i in range(rows):
        for j in range(J):
            o=.5*(i%2); p=pt(j+o,i*H); q1=pt(j+o+.5,(i+1)*H); q2=pt(j+o-.5,(i+1)*H)
            if g.uniform()>.12+.05*i: seg(p,q1,.028,MINT)
            if g.uniform()>.12+.05*i: seg(p,q2,.028,MINT)
            if g.uniform()<.17: # a facet that is already solid
                c=(p+pt(j+o,(i+2)*H))/2; k=.72; V=np.array([p,q1,pt(j+o,(i+2)*H),q2])*k+c*(1-k); a.raw(inward(V,np.array([[0,1,2],[0,2,3]])),(30,120,92)); k=.4; V=np.array([p,q1,pt(j+o,(i+2)*H),q2])*k+c*(1-k); V[:,[0,2]]*=.99; a.raw(inward(V,np.array([[0,1,2],[0,2,3]])),MINT)
            if g.uniform()<.4: x=p; a.raw(tf(ball(.075,6),x),PALE)
    return a
def Film(cells=17,turns=1.9):
    """a strip of film wound round the body. The pictures are empty, so you look through it"""
    a=A(); AMB,DARK,CREAM=(236,150,44),(26,18,26),(255,226,150); n=cells*4+1; x=np.linspace(0,1,n); W=.62
    def fr(x): th=x*turns*TAU; y=.5+5.1*x; r=2.15-.35*x; c=np.stack([r*np.cos(th),y,r*np.sin(th)],-1); return c
    P=fr(x); T=nrm(np.gradient(P,axis=0)); rad=nrm(P*np.array([1,0,1])); U=nrm(np.cross(rad,T)); U=U*np.sign(U[:,1:2])
    def band(o0,o1,c,off=0.,i0=0,i1=None):
        i1=n if i1 is None else i1; p,f=strips([P[i0:i1]+U[i0:i1]*o0+rad[i0:i1]*off,P[i0:i1]+U[i0:i1]*o1+rad[i0:i1]*off])[0]; a.raw(both(p,f),c)
    for s in (-1,1): band(s*W,s*(W-.2),DARK); band(s*(W+.035),s*W,AMB); band(s*(W-.2),s*(W-.235),AMB)
    for i in range(cells*2):
        k=i*2+1
        for s in (-1,1):
            for off in (-.012,.012): c=P[k]+U[k]*s*(W-.1)+rad[k]*off; q=np.stack([c-T[k]*.075-U[k]*.05,c+T[k]*.075-U[k]*.05,c+T[k]*.075+U[k]*.05,c-T[k]*.075+U[k]*.05]); a.raw(both(q,np.array([[0,1,2],[0,2,3]])),CREAM)
    for i in range(cells+1):
        k=min(i*4,n-1); c=P[k]; q=np.stack([c-T[k]*.055-U[k]*(W-.2),c+T[k]*.055-U[k]*(W-.2),c+T[k]*.055+U[k]*(W-.2),c-T[k]*.055+U[k]*(W-.2)]); a.raw(both(q,np.array([[0,1,2],[0,2,3]])),AMB)
    return a
def feather(a,cf,L,ramp):
    t=np.linspace(0,1,9); w=.24*np.sin(np.clip(t*1.08+.04,0,1)*np.pi)**.6*(1-.25*t); y=(t-.5)*L; x=.14*np.sin(t*2.2)
    for off,k,c in ((0,1.34,ramp[0]),(.012,1.,ramp[1])):
        for sg in (-1,1): l=np.stack([x-w*k*L*.8,y,np.full(9,off*sg)],-1); r=np.stack([x+w*k*L*.62,y+.05*L,np.full(9,off*sg)],-1); p,f=strips([l,r])[0]; z=np.cross(p[f[0,1]]-p[f[0,0]],p[f[0,2]]-p[f[0,0]])[2]; f=f if z*sg>0 else f[:,::-1]; a.raw((p@cf[0].T+cf[1],f),c)
    for sg in (-1,1): p,f=strips([np.stack([x-.014,y-.07*L,np.full(9,.024*sg)],-1),np.stack([x+.014,y-.07*L,np.full(9,.024*sg)],-1)])[0]; z=np.cross(p[f[0,1]]-p[f[0,0]],p[f[0,2]]-p[f[0,0]])[2]; f=f if z*sg>0 else f[:,::-1]; a.raw((p@cf[0].T+cf[1],f),ramp[2])
def Plume(n=20):
    """black feathers in a double spiral"""
    a=A(); g=G(12)
    for j in range(n):
        u=j/(n-1); an=u*TAU*1.6+(j%2)*np.pi; y=.3+6.3*u; r=2.45-.7*u+g.uniform(-.15,.15); d=nrm(np.array([-math.sin(an),.55,math.cos(an)])); o=np.array([math.cos(an),0,math.sin(an)]); z=nrm(o-d*(o@d)); x=np.cross(d,z); M=np.stack([x,d,z],-1)@rot(0,g.uniform(-50,50),0); feather(a,(M,np.array([r*math.cos(an),y,r*math.sin(an)])),g.uniform(1.6,2.3)*(1-.22*u),((150,96,255),(16,12,26),(196,170,255)))
    return a
def RuleRing():
    """one mark of the measuring line, as a ring. Radius 1"""
    a=A(); a0,a1=.25,TAU-.25
    def arc(y0,y1,b0,b1,m,c): th=np.linspace(b0,b1,m); a.raw(both(*strips([np.stack([np.cos(th),np.full(m,y0),np.sin(th)],-1),np.stack([np.cos(th),np.full(m,y1),np.sin(th)],-1)])[0]),c)
    arc(-.028,.028,a0,a1,44,N1); arc(-.05,-.034,a0,a1,44,N3)
    for i in range(37): th=a0+(a1-a0)*i/36; big=i%6==0; arc(.03,.2 if big else .11,th-.009,th+.009,2,N1 if big else N2)
    for e in (a0,a1): arc(-.12,.26,e-.016,e+.016,2,N1)
    return a
def Bough():
    """boughs that rise behind the back and spread like antlers. Behind = +z, feet at y=0"""
    a=A(); g=G(8); BARK=R((150,104,72),.4,(40,18,30)); LEAF=R((90,170,96),.45,(10,40,40)); tips=[]
    def bough(P,r0,r1,ink=.035): n=len(P); a.solid(tube(P,np.linspace(r0,r1,n),6),BARK,INK,ink)
    def leaf(p,d,k): d=nrm(d); s=nrm(np.cross(d,(0,0,1.))+1e-3); u=nrm(np.cross(s,d)); v=np.array([p,p+d*k*.5+s*k*.26+u*.05,p+d*k,p+d*k*.5-s*k*.26+u*.05,p+d*k*.5+u*k*.14]); f=np.array([[0,1,4],[1,2,4],[2,3,4],[3,0,4]]); a.raw(both(v,f),LEAF[1]); a.raw(both(v*1.0+u*.012,f[:2]),LEAF[2])
    for i,(x,H,sp) in enumerate(((-.55,5.2,-2.7),(.6,5.6,2.6),(-.2,6.9,-1.2),(.35,6.5,1.35),(-1.,3.4,-2.9),(1.05,3.2,3.))):
        t=np.linspace(0,1,12); P=np.stack([x+sp*t**1.6+.16*np.sin(t*7+i),H*t**.85,1.25+.5*np.sin(t*2.4)-.45*t**2+.1*np.cos(t*8+i)],-1); bough(P,.25-.02*i*.5,.045)
        tips.append(P[-1])
        for k,s in ((5,1),(7,-1),(9,1)):
            d=nrm(np.array([s*(.9 if x>0 else -.9)+.2*sp/3,.9,g.uniform(-.3,.3)])); L=g.uniform(.6,1.25); q=np.linspace(0,1,6)[:,None]; B=P[k]+d*L*q+np.array([0,.3,0])*q**2; bough(B,.09,.02,.026); tips.append(B[-1])
            leaf(B[3],d+np.array([.5*s,-.1,.2]),.55); leaf(B[4],d+np.array([-.6*s,.2,.1]),.5)
        leaf(P[10],np.array([.6,.4,.1]),.6)
    Bough.tips=np.array(tips); return a
def WheelG():
    """the wheel, drawn in light. Flat, radius 1.6 without handles"""
    a=A(); a.raw(annulus(1.5,1.6,64),N1); a.raw(annulus(1.4,1.44,64),N2); a.raw(annulus(.42,.5,40),N1); a.raw(annulus(.2,.24,30),N2)
    for i in range(8):
        th=i*TAU/8; c,s=math.cos(th),math.sin(th); M=np.array([[c,-s],[s,c]])
        def put(poly,col): q=np.asarray(poly,float)@M.T; a.raw(sheet(q),col)
        put([(.5,-.03),(1.42,-.045),(1.42,.045),(.5,.03)],N1); put([(1.6,-.05),(1.86,-.03),(1.86,.03),(1.6,.05)],N1); put([(1.86,-.1),(2.0,-.13),(2.16,0),(2.0,.13),(1.86,.1)],N1); q=th+TAU/16
        a.raw(annulus(1.02,1.1,6,0.,q-.2,q+.2),N3)
    return a
def Twin():
    """a second you, only an outline, hands together. Feet at y=0, faces -z"""
    a=A(); parts=[box(2,2,1,(0,3,0)),box(1.16,1.16,1.16,(0,4.58,0)),box(1,2,1,(.5,1,.0)),box(1,2,1,(-.5,1,.0))]
    for sg in (1,-1): parts.append(tf(tf(box(1,2,1),(0,-.75,0)),(sg*1.35,3.55,-.1),(78,sg*34,0)))
    for p,f in parts: q=p+np.sign(p-p.mean(0))*0; h=tf((p-p.mean(0),f),(0,0,0),(0,0,0),1.); a.raw((p.mean(0)+(p-p.mean(0))+nrm(p-p.mean(0))*.13,f[:,::-1]),N1)
    for p,f in parts:
        n=nrm(np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]])); a.raw((p,f),np.where((n[:,1]>.6)[:,None],np.array([[30,30,30]]),np.where((n[:,2]<-.6)[:,None],np.array([[16,14,18]]),np.array([[8,6,10]]))))
    return a
S6=dict(**{"Flare_%d"%(i+1):(lambda i=i:Flare(i)) for i in range(6)},**{"Curl_%d"%(i+1):(lambda i=i:Curl(i)) for i in range(6)},**{"Blaze_%d"%(i+1):(lambda i=i:Blaze(i)) for i in range(6)},**{"Shade_%d"%(i+1):(lambda i=i:Shade(i)) for i in range(5)},**{"Chunk_%d"%(i+1):(lambda i=i:Chunk(i)) for i in range(4)},**{"Volt_%d"%(i+1):(lambda i=i:Volt(i)) for i in range(4)},
 **{"Wisp_%d"%(i+1):(lambda i=i:Wisp(i)) for i in range(5)},**{"Dance_%d"%(i+1):(lambda i=i:Dance(i)) for i in range(6)},**{"CutCage_%d"%(i+1):(lambda i=i:CutCage(i)) for i in range(4)},**{"Veil_%d"%(i+1):(lambda i=i:Veil(i)) for i in range(3)},
 Lattice=Lattice,Film=Film,Plume=Plume,RuleRing=RuleRing,Bough=Bough,WheelG=WheelG,Twin=Twin)
def dummy():
    a=A(); c=(70,66,88)
    for s,p in (((2,2,1),(0,3,0)),((1.16,1.16,1.16),(0,4.5,0)),((1,2,1),(1.5,3,0)),((1,2,1),(-1.5,3,0)),((1,2,1),(.5,1,0)),((1,2,1),(-.5,1,0))): a.solid(box(*s,p),[(40,38,54),(60,58,78),(84,80,104),(104,100,124)],None,0)
    return a
def over(x,col=None):
    """the piece on a body; col tints like Part.Color"""
    b=dummy(); n=len(b.P)
    for p,f,c in zip(x.P,x.F,x.C): b.raw((p,np.arange(len(p)).reshape(-1,3)),(c[0::3]*np.asarray(col)/255. if col is not None else c[0::3]))
    return b
TINT=dict(Shade=(170,130,255),Wisp=(180,160,255),Veil=None,RuleRing=(255,206,60),WheelG=(255,214,110))
if __name__=="__main__":
    import time,sys; t=time.time(); its=[]
    for n,f in S6.items():
        if "_" in n and int(n.split("_")[1]) not in (1,3): continue
        x=f(); k=n.split("_")[0]
        if k in("Veil","RuleRing"): x.P=[p*np.array([2.4,1,2.4]) for p in x.P]
        if k=="WheelG": x.P=[(p*1.5)@rot(90,0,0).T+np.array([0,4,1.9]) for p in x.P]
        its.append((n,over(x,TINT.get(k))))
        its[-1][1].T0=x.tris()
    board(its,"out/s6.jpg",8,300,330,yaw=2.75,pitch=.12); print(time.time()-t,[(n,a.T0) for n,a in its])
