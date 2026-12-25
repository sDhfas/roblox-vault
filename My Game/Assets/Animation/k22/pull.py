"""pull.py: a weapon on its way out of the creature and back in, as Shared.KuroFX does it now (2026-12-24 evening). The part of a weapon that is still in the mouth is simply not there: everything is cut off at the lips.
  blades: they lie on the line fist - lips. As long as the point is inside, the blade is exactly as long as the way to the lips; when it is out it gets its whole length back within the swing
  staff:  three rods on two chains, a real rope: the length that is out of the mouth grows rod by rod (L), the rest hangs, swings, and never goes through him"""
import sys, math, numpy as np; sys.path[:0]=["/home/claude/k22","/home/claude/kuro"]
import kuroview as Q, view as V
A=np.array; nrm=Q.nrm; sm=Q.smooth
LONG={"Arc":5.55,"Dagger":3.1}; ROOT={"Arc":.84,"Dagger":.5}; REAR={"Arc":1.21,"Dagger":.69,"Staff":1.5}
ROD,SPAN,GRIP=2.1,.84,.60; S_=[GRIP,GRIP+SPAN,GRIP+SPAN+ROD,GRIP+2*SPAN+ROD,GRIP+2*SPAN+2*ROD]; ALL=S_[-1]          # nodes of the rope, studs from the fist: end 1, start 2, end 2, start 3, end 3
EARLY=.14
class Pet:
    """the head of the creature: a spring, numbers of Shared.CurseWorm"""
    def __init__(s): s.p=Q.HEAD.copy(); s.v=np.zeros(3); s.d=Q.FORTH.copy(); s.o=0.
    def step(s,want,dt):          # want = hand in torso space, lean | None
        goal,face,k,z,o=Q.HEAD,Q.FORTH,12,.6,.05
        if want is not None:
            h,lean=want; e=h-Q.OFFER; goal=Q.OFFER+nrm(e)*(min(.22,max(0,(np.linalg.norm(e)-1.1)*.25))*(1-lean)-.42*lean); q=goal-Q.SKULL; goal=Q.SKULL+nrm(q)*1.08 if np.linalg.norm(q)<1.08 else goal; face=h-s.p; k,z,o=30,.8,1.
        for _ in range(2): s.v+=((goal-s.p)*k*k-s.v*2*z*k)*dt/2; s.p+=s.v*dt/2
        s.d=nrm(s.d+(nrm(face)-s.d)*(1-math.exp(-dt*26))); s.o+=(o-s.o)*(1-math.exp(-dt*26))
    def lips(s): return Q.mouth(s.p,s.d)+s.d*.06
def push(P,pts,r=.17):
    """points of a rod out of his body"""
    out=pts.copy()
    for k,(M,c) in P.items():
        if k in("rarm",): continue
        h=A({"torso":(1,1,.5),"head":(.60,.66,.60),"larm":(.5,1,.5),"rleg":(.5,1,.5),"lleg":(.5,1,.5)}[k])+r
        for i in range(len(out)):
            q=(out[i]-c)@M; d=h-np.abs(q)
            if (d>0).all(): j=int(np.argmin(d)); q[j]=math.copysign(h[j],q[j]); out[i]=c+M@q
    return out
class Rope:
    def __init__(s): s.x=None
    def step(s,h,m,inward,L,P,dt,d1=None,tight=0.,g=GRIP,tail=False):
        """h fist, m lips, L = so much of it is out (from the fist on). d1 = where the wrist holds the first rod (weight tight). tail: the creature has the END of it (stowing), else the beginning"""
        n=len(S_); off=g-GRIP; S=[q+off for q in S_]; T=S[-1]
        ins=[m+inward*(q-L) for q in S]
        if s.x is None: s.x=[p.copy() for p in ins]; s.y=[p.copy() for p in ins]
        sub=max(1,int(round(dt*240))); e=dt/sub
        for _ in range(sub):
            for i in range(n):
                if S[i]>L and L<T: s.y[i]=ins[i].copy() if s.y[i] is None else ins[i]; s.x[i]=ins[i].copy(); continue
                v=(s.x[i]-s.y[i])*math.exp(-1.6*e); sp=np.linalg.norm(v)
                if sp>70*e: v*=70*e/sp
                s.y[i]=s.x[i].copy(); s.x[i]=s.x[i]+v+A((0,-60*e*e,0))
            last=max([i for i in range(n) if S[i]<=L],default=-1)
            for _ in range(10):
                pr=[h]+s.x
                def tie(i,j,l,rigid):          # nodes i < j (0 = fist)
                    a=h if i==0 else s.x[i-1]; b=s.x[j-1]; d=b-a; q=np.linalg.norm(d)
                    if q<1e-6 or (not rigid and q<=l): return
                    c=d*(1-l/q)
                    if i==0: s.x[j-1]=b-c
                    else: s.x[i-1]=a+c*.5; s.x[j-1]=b-c*.5
                if last>=0:
                    tie(0,1,g,True)
                    if last>=1: tie(1,2,SPAN,False)
                    if last>=2: tie(2,3,ROD,True)
                    if last>=3: tie(3,4,SPAN,False)
                    if last>=4: tie(4,5,ROD,True)
                    if d1 is not None and tight>0: s.x[0]=s.x[0]*(1-tight)+(h+d1*g)*tight
                    if L<T or tail and L<T:
                        rigid=last in(1,3); l=max(L-S[last],0.); d=s.x[last]-m; q=np.linalg.norm(d)
                        if q>1e-6 and (rigid or q>l): s.x[last]=m+d*(l/q)
                k=[i for i in range(n) if i<=last]
                if k:
                    z=push(P,A([s.x[i] for i in k]))
                    for i,p in zip(k,z): s.x[i]=p
                    for a_,b_ in ((1,2),(3,4)):          # and the middle of the rods
                        if b_<=last:
                            c_=(s.x[a_]+s.x[b_])/2; q=push(P,A([c_]))[0]-c_; s.x[a_]=s.x[a_]+q; s.x[b_]=s.x[b_]+q
        return S
def track(rows,blade,ev,kind,dt=1/60):
    """-> per frame dict(P, h, M, rods=[(a, b)] or blade=(axis, visible from, to), lips, open, pet, parts=[(a, b, radius)])"""
    F=[V.frames_of(r) for r in rows]; pet=Pet(); rope=Rope(); out=[]; n=len(rows); Le=None
    for f in range(n):
        t=f/60; P=F[f]; Mt,ct=P["torso"]; Ma,h=V.fist(P); loc=lambda p:Mt.T@(p-ct); held=Ma@A(V.ROT(*blade[f])); want=None
        G,O,B,X=ev.get("grab"),ev.get("out"),ev.get("back"),ev.get("gone")
        if G is not None and G-.45<=t<O: a=sm((t-G)/(O-G)); want=(loc(h),a)
        if B is not None and B-.30<=t<X: want=(loc(h),1-sm((t-B)/(X-B)))
        for _ in range(1 if f else 60): pet.step(want if f else None,dt)
        m=ct+Mt@pet.lips(); inward=-(Mt@pet.d); r=dict(P=P,h=h,held=held,lips=m,pet=(pet.p.copy(),pet.d.copy(),pet.o),L=0.)
        way=h-m; D=np.linalg.norm(way); d=nrm(way)          # from the lips to the fist
        if kind!="Staff":
            full=LONG[kind]; vis=None
            if G is not None and t<O:
                if t>=G-EARLY:
                    u=sm((t-G+EARLY)/EARLY) if t<G else 1.; grip=m+d*((D+REAR[kind])*u-REAR[kind]); vis=(grip,-d,min(full,np.linalg.norm(grip-m)+.0) if t>=G else full)
                Le=min(full,D)
            elif B is not None and t>=B-.16:
                if t<X:
                    u=sm((t-B+.16)/.16); ax=nrm(held[:,1]*(1-u)+(-d)*u); e=sm((t-X+.13)/.13); grip=h-d*(REAR[kind]+D)*e; l=full+(min(full,D)-full)*u; vis=(grip,ax,l)
            else:
                if G is not None and t<O+.15: u=sm((t-O)/.15); ax=nrm(-d*(1-u)+held[:,1]*u) if t<O+.06 else held[:,1]; a=sm((t-O)/.10); ax=nrm(-r0*(1-a)+held[:,1]*a); vis=(h,ax,Le+(full-Le)*u)
                else: vis=(h,held[:,1],full)
            r0=d if G is not None and t<O else locals().get("r0",d)
            r["vis"]=vis; r["m"]=(m,d) if (G is not None and G-EARLY<=t<O) or (B is not None and B-.0<=t<X) else None
        else:
            if G is not None and t<O:
                T1,T2=ev["tug1"],ev["tug2"]; g=GRIP+1.15*(1-sm((t-G)/.30)); off=g-GRIP; k=[g,g+SPAN*.55,g+SPAN+ROD+SPAN*.5,ALL+off]
                if t<G: L=0.
                elif t<T1: L=(D if t<G+.0 else k[0]*.0+D)          # the hand sets the pace: straight line
                elif t<T2: L=k[1]+(k[2]-k[1])*sm((t-T1)/.30)**1.2
                else: L=k[2]+(k[3]-k[2])*sm((t-T2)/(O-T2))**1.3
                if t<T1: L=min(max(D,0.),k[1]) if t>=G else 0.
                L=max(L,D) if t>=G else 0.; r["L"]=L; r["g"]=g
                if t>=G: r["S"]=rope.step(h,m,inward,L,P,dt,g=g)
                elif t>=G-EARLY: r["peek"]=sm((t-G+EARLY)/EARLY)
            elif B is not None and t>=B-.0:
                if t<X:
                    U1,U2=ev["gulp1"],ev["gulp2"]; k=[ALL,GRIP+SPAN+ROD+SPAN*.5,GRIP+SPAN*.55,.0]
                    L=k[0]+(k[1]-k[0])*sm((t-B-.10)/(U1-B-.16)) if t<U1 else k[1]+(k[2]-k[1])*sm((t-U1)/(U2-U1-.08)) if t<U2 else k[2]+(k[3]-k[2])*sm((t-U2)/(X-U2))
                    L=max(L,D); r["L"]=L; r["g"]=GRIP; r["S"]=rope.step(h,m,inward,min(L,ALL-1e-3),P,dt)
            else:
                a=1. if G is None else sm((t-O)/.35); r["L"]=ALL; r["g"]=GRIP; pull=B is not None and t>B-.22
                if pull:          # the creature snatches the end out of the air
                    u=sm((t-B+.22)/.22); 
                r["S"]=rope.step(h,m,inward,ALL,P,dt,d1=held[:,1],tight=a)
                if pull: d_=m-rope.x[4]; rope.x[4]=rope.x[4]+d_*min(1,.30+.7*u)
            if "S" in r: r["x"]=[p.copy() for p in rope.x]
        out.append(r)
    return out
def pieces(r,kind):
    """-> [(a, b, radius, colour)] of what one sees of the weapon in this frame"""
    L=[]
    if kind=="Staff":
        red,dark=(214,26,40),(200,186,168)
        if "peek" in r: d=nrm(r["h"]-r["lips"]); u=r["peek"]; a=r["lips"]; L.append((a,a+d*max(.05,(np.linalg.norm(r["h"]-a)+.35)*u),.16,red)); return L
        if "x" not in r: return L
        x=r["x"]; h=r["h"]; T=r["L"]; S=r["S"]; m=r["lips"]; g=r["g"]
        def seg(a,b,s0,s1,rad,c):          # piece of the rope from s0 to s1, cut off at the lips
            if s0>=T: return
            if s1>T: b=a+nrm(m-a)*max(T-s0,.02) if rad>.1 else m
            L.append((a,b,rad,c))
        d1=nrm(x[0]-h); L.append((h-d1*(ROD-g),x[0] if S[0]<=T else m,.16,red))
        seg(x[0],x[1],S[0],S[1],.06,dark); seg(x[1],x[2],S[1],S[2],.16,red); seg(x[2],x[3],S[2],S[3],.06,dark); seg(x[3],x[4],S[3],S[4],.16,red)
        return L
    if r.get("vis") is None: return L
    grip,ax,l=r["vis"]; col=((206,210,226),(150,40,56)); m=r.get("m"); lim=1e9
    if m is not None: lim=max(0.,(m[0]-grip)@ax)
    for y0,y1,rad,c in ((-REAR[kind],ROOT[kind],.13,(70,40,60)),(ROOT[kind]-.12,ROOT[kind]+.04,.30,(60,56,66)),(ROOT[kind],l,.17 if kind=="Arc" else .20,(208,212,228))):
        y1=min(y1,lim)
        if y1-y0>.02: L.append((grip+ax*y0,grip+ax*y1,rad,c))
    return L
def tri(a,b,rad,c):
    d=nrm(b-a); x=nrm(np.cross(d,(0,1,0) if abs(d[1])<.9 else (1,0,0))); M=np.stack([x,d,np.cross(x,d)],-1); return (V.box((rad*2,np.linalg.norm(b-a),rad*(2 if rad<.165 and rad>.14 or rad<.1 else .5)),M,(a+b)/2),c)
