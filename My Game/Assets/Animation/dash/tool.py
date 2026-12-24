# weapons in his hand: tracks of their own (direction + edge, seen from the HumanoidRootPart), the second hand on the grip, the staff that follows
import math
from fight_core import *
def frame(d,e):
    """d, e = (fwd, right, up): where the weapon points, where its edge looks -> matrix with -z along d, -y along e"""
    z=-wv(d); y=-wv(e); x=y.cross(z).normalized(); y=z.cross(x); return Matrix(((x.x,y.x,z.x),(x.y,y.y,z.y),(x.z,y.z,z.z)))
def ease(u,m):
    if m=="lin": return u
    if m=="in": return u*u
    if m=="in3": return u*u*u
    if m=="out": return 1-(1-u)**2
    if m=="out3": return 1-(1-u)**3
    return u*u*(3-2*u)
class Track:
    """keys (t, dir, edge, how it gets there). Turns run through rotations, long turns need keys in between"""
    def __init__(s,*k): s.k=[(q[0],frame(q[1],q[2]).to_quaternion(),q[3] if len(q)>3 else "s") for q in k]
    def at(s,t):
        k=s.k
        if t<=k[0][0]: return k[0][1]
        for a,b in zip(k,k[1:]):
            if t<=b[0]: return a[1].slerp(b[1],ease((t-a[0])/(b[0]-a[0]),b[2]))
        return k[-1][1]
def hand(row,side=1):
    M,o=parts(row)["rarm" if side>0 else "larm"]; return o+M@Vector((side*.5,-FIST,0))
def second(rows,tr,t0,t1,off,blend=.07):
    """the left hand on the grip, off studs behind the right one"""
    n=len(rows)
    for f in range(n):
        t=f/FPS; w=min(1,max(0,(t-t0)/blend+1e-9))*min(1,max(0,(t1-t)/blend))
        if w<=0: continue
        w=w*w*(3-2*w); r=rows[f]; q=tr.at(t).to_matrix(); tg=hand(r)+q.col(2)*off; Rr=R(*r[0:3]); S=Vector(r[3:6])+Rr@Vector((-1,.5,0)); d=(tg-S).normalized(); s=0
        for _ in range(30): o=Rr@(swing(d,Rr)@Vector((-.5,0,0))); v=tg-S-o; d=v.normalized(); s=v.length-FIST
        s=max(-.9,min(.62,s)); dl=(Rr.transposed()@d).normalized(); q1=DOWN.rotation_difference(dl); q0=R(*r[12:15]).to_quaternion(); q2=q0.slerp(q1,w); r[12:15]=list(eul(q2.to_matrix())); p1=dl*s
        for j in range(3): r[24+j]=r[24+j]*(1-w)+p1[j]*w
    return rows
def _rot(ax,deg):
    return Matrix.Rotation(math.radians(deg),3,ax)
def _sm(a,b,x): u=min(1,max(0,(x-a)/(b-a))); return u*u*(3-2*u)
def staff(rows,tr,L=2.25,tau=(.034,.074),op=((.27,.44),(.33,.50)),cl=((1.62,1.82),(1.56,1.74)),sag=((0,.0),(.30,.0),(.42,.30),(.50,.0),(1.40,.0),(1.62,.9),(1.9,.4)),floor=-2.84):
    """three sections, authored: 2 and 3 run on the path of the first one, a little later (that is the lag); they unfold when it is
    pulled out, lie down on the floor after the smash and fold up again. Returns per frame the directions of 2 and 3"""
    out=[]; D=lambda t:-tr.at(max(0,t)).to_matrix().col(2)
    def curve(t):
        if t<=sag[0][0]: return sag[0][1]
        for (t0,v0),(t1,v1) in zip(sag,sag[1:]):
            if t<=t1: return v0+(v1-v0)*_sm(t0,t1,t)
        return sag[-1][1]
    for f in range(len(rows)):
        t=f/FPS; m=tr.at(t).to_matrix(); d1=-m.col(2); h=hand(rows[f]); g=curve(t)
        b2=(D(t-tau[0])+Vector((0,-g*.6,0))).normalized(); b3=(D(t-tau[1])+Vector((0,-g,0))).normalized()
        A=180*(1-_sm(*op[0],t)+_sm(*cl[0],t)); Bn=180*(1-_sm(*op[1],t)+_sm(*cl[1],t))
        n=d1.cross(Vector((0,1,0))); n=n.normalized() if n.length>.2 else m.col(0)             # opens on the lower side
        d2=_rot(n,-A)@b2; d3=_rot(n,-(A-Bn))@b3
        a=h+d1*(L*.62)
        for i in range(2):
            d=d2 if i==0 else d3; e=a.y+d.y*L
            if e<floor:
                y=max(-1,min(1,(floor-a.y)/L)); k=Vector((d.x,0,d.z)); k=k.normalized() if k.length>.05 else Vector((0,0,-1)); s=math.sqrt(max(0,1-y*y)); d=Vector((k.x*s,y,k.z*s))
            if i==0: d2=d
            else: d3=d
            a=a+d*L
        out.append((d2,d3))
    return out
def poly_box(c,q,sz,col):
    x,y,z=[k/2 for k in sz]; V=[c+q@Vector((i*x,j*y,k*z)) for i in(-1,1) for j in(-1,1) for k in(-1,1)]; return [([V[i] for i in f],col,c) for f in F6]
