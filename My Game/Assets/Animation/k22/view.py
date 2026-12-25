"""view.py (2026-12-24 evening): plain R6 figures with the real things of the two of them on them, in any row of a clip.
who = "kag": brown arms, dark clothes, white hair, sheath + hilt on her back, the short blade in her hand, the head she carries.   who = "kuro": the creature, his weapons.
Seen like kuroview: floor y = 0, the figure looks to -z. weapons are given as lists of (triangles in the room, colour)."""
import sys, math, json, numpy as np, cv2
sys.path[:0]=["/home/claude/kuro","/home/claude/anim10","/mnt/user-data/outputs/inkview","/home/claude/court","/home/claude/kagari"]
from fight_core import parts, R as ROT
import inkdraw as D, kuroview as Q
A=np.array; CTR=Q.CTR; SIZE=Q.SIZE; SUN=Q.SUN
CAMS=dict(Q.CAMS); CAMS.update(fr=((9.6,4.8,-10.4),(0,2.6,-1.4),50),pl=((2.0,6.6,12.5),(0,3.0,-3),52),fl=((-9.6,4.8,-10.4),(0,2.6,-1.4),50),near=((-3.4,4.2,-6.2),(0,3.4,0),40),nearr=((3.8,4.4,-6.0),(0,3.6,0),40),bk=((4.8,5.4,6.8),(0,3.4,0),40),bl=((-4.8,5.4,6.8),(0,3.4,0),40),up=((0.2,9.5,-3.0),(0,3.6,0),40))
COL=dict(kag=dict(torso=(66,58,74),rarm=(214,170,136),larm=(196,154,122),rleg=(52,48,62),lleg=(44,40,54),head=(234,190,154)),
         kuro=dict(torso=(226,222,218),rarm=(238,210,188),larm=(222,196,176),rleg=(52,50,64),lleg=(44,42,56),head=(240,204,181)))
def cf(p,m): return (A(m,float).reshape(3,3),A(p,float))
def frames_of(row):
    """part -> (M, centre) with the floor at 0"""
    return {k:(A(M),A(o)+A(M)@A(CTR[k])+(0,3,0)) for k,(M,o) in parts(row).items()}
def box(size,M,c): return (D.CORN*A(size))[D.BF]@A(M).T+A(c)
def lathe(prof,M,c,n=14):          # closed round body round its own y: [(r, y)]
    a=np.arange(n)/n*math.tau; T=[]
    P=[np.stack([r*np.cos(a),np.full(n,y),r*np.sin(a)],-1) for r,y in prof]
    for u,v in zip(P,P[1:]):
        for i in range(n):
            j=(i+1)%n; T+=[(u[i],v[i],v[j]),(u[i],v[j],u[j])]
    return A(T)@A(M).T+A(c)
# ---- her things (sizes and places as they are in ReplicatedStorage.Characters.Kagari)
SH_P=A((0.167630941,0.336697012,0.658416867)); SH_M=A([0.0311855804,-0.782823205,-0.621462166,0.0392334685,0.62224412,-0.78183943,0.998743296,0,0.0501179174]).reshape(3,3)
HI_P=A((-0.00923400093,0.0462240055,-1.029024)); HI_M=A([-0.999800026,0.0198999997,0,-0.00197999994,-0.0994800031,0.995039999,0.0197999999,0.994840026,0.0995000005]).reshape(3,3)
def sword(M,c,blade=True,long=2.543,k=1.):          # frame of the fist: y along the blade, -z the edge
    c=A(c); at=lambda p:c+M@(A(p)*k); L=[(box(A((.130,.883,.197))*k,M,at((.004,-.112,-.016))),(40,34,52)),(box(A((.30,.09,.36))*k,M,at((0,.27,.01))),(190,150,70)),(box(A((.42,.36,.50))*k,M,at((0,.40,-.02))),(236,232,240))]
    if blade: a=.454; L.append((box(A((.067,long,.34))*k,M,at((0,a+long/2,.06))),(228,232,244)))
    return L
def saya(Mt,ct,down=0.): M=Mt@SH_M; c=ct+Mt@(SH_P+SH_M[:,2]*down); return [(box((.22,.40,2.588),M,c+M@A((.012,-.06,.7016))),(58,40,62)),(box((.24,.44,.10),M,c+M@A((.012,-.03,-.56))),(200,160,80))]
def in_saya(Mt,ct): M=Mt@SH_M; c=ct+Mt@SH_P; return M@HI_M,c+M@HI_P
def trophy(M,c): return [(lathe([(0,-.61),(.42,-.61),(.60,-.48),(.60,.48),(.42,.61),(0,.61)],M,c),(226,206,196)),(lathe([(0,.1),(.68,.1),(.72,.5),(.45,.82),(0,.9)],M,c),(60,50,84))]
def hair(M,c): return [(lathe([(0,-.1),(.70,-.1),(.74,.34),(.60,.70),(0,.84)],M,c+M@A((0,0,.06))),(236,236,244))]
def scene(row,who="kag",extra=None,creature=None,face=True,down=0.):
    P=frames_of(row); L=[]
    for k,(M,c) in P.items():
        if k=="head":
            L.append((lathe([(0,-.61),(.42,-.61),(.60,-.48),(.60,.48),(.42,.61),(0,.61)],M,c),COL[who]["head"]))
            if face: L.append((box((.5,.09,.05),M,c+M@A((0,.08,-.60))),(40,30,40)))
            if who=="kag": L+=hair(M,c)
        else: L.append((box(SIZE[k],M,c),COL[who][k]))
    if who=="kag": L+=saya(*P["torso"],down)
    if who=="kuro": L+=worm(P,creature)
    return P,L+(extra or [])
def worm(P,pet=None):
    Mt,ct=P["torso"]; pet=pet or (Q.HEAD,Q.FORTH,0.); q=np.vstack([Q.ON,[A(pet[0])-A(pet[1])*.55]]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
    return [(Q.ball([np.interp(u,s,q[:,i]) for i in range(3)],.33)@Mt.T+ct,(112,78,118)) for u in np.arange(0,s[-1],.44)]+[(Q.ball(pet[0],.49)@Mt.T+ct,(128,90,134)),(Q.ball(Q.mouth(pet[0],pet[1])-A(pet[1])*.10,.12+.12*pet[2])@Mt.T+ct,(60,16,30))]
def render(L,cam,W=300,H=300,label="",shift=(0,0,0),bg=(74,70,92),trail=None,floor=True):
    c,l,f=CAMS[cam] if isinstance(cam,str) else cam; cam=D.Cam(W,H,f,tuple(A(c)+shift),tuple(A(l)+shift)); zb=np.zeros((H,W),np.float32); img=np.empty((H,W,3),np.float32); img[:]=bg; glow=np.zeros_like(img)
    if floor:
        gx=(np.arange(W)+.5-W/2)/cam.k; gy=-(np.arange(H)+.5-H/2)/cam.k; d=cam.f+gx[None,:,None]*cam.r+gy[:,None,None]*cam.u; t=-cam.c[1]/np.minimum(d[...,1],-1e-6); ok=(d[...,1]<-1e-3)&(t<60); X=cam.c[0]+d[...,0]*t; Z=cam.c[2]+d[...,2]*t; ch=((np.floor(X/2)+np.floor(Z/2))%2); img[ok]=(A([92,88,108])*(1+.10*ch)[...,None])[ok]; zb[ok]=(1/t)[ok]
    for V,col in L:
        V=np.asarray(V,np.float32)
        if not len(V): continue
        n=np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0]); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9; q=np.broadcast_to(np.asarray(col,np.float32),(len(V),3))*(.52+.62*np.maximum(0,n@SUN))[:,None]
        D.R.tris(cam(V.reshape(-1,3)),np.arange(len(V)*3,dtype=np.int32).reshape(-1,3),np.ascontiguousarray(np.clip(q,0,255),np.float32),len(V),W,H,cam.k,zb,img,glow,1.,1,0.)
    im=np.clip(img,0,255).astype(np.uint8)
    if trail is not None and len(trail):
        for x,y,z in cam(A(trail)):
            if z>.3: cv2.circle(im,(int(W/2+x*cam.k/z),int(H/2-y*cam.k/z)),2,(255,90,150),-1,cv2.LINE_AA)
    if label: cv2.putText(im,label,(5,14),cv2.FONT_HERSHEY_SIMPLEX,.42,(255,255,255),1,cv2.LINE_AA)
    return im
def fist(P,arm="rarm"): M,c=P[arm]; return M,c+M@A((0,-.92,0))
def blade_in_hand(P,b): M,h=fist(P); return M@A(ROT(*b)),h
def kag(row,b=None,drawn=True,cam="q",W=300,H=300,label="",head=None,trail=None,shift=(0,0,0),down=0.):
    """b = rotation of the blade seen from the arm; drawn = False: hilt in the sheath. head = (M, c) of the thing she carries"""
    P=frames_of(row); ex=sword(*blade_in_hand(P,b)) if drawn and b is not None else sword(*in_saya(*P["torso"]),blade=False)
    if head is not None: ex=ex+trophy(*head)
    _,L=scene(row,"kag",ex,down=down); return render(L,cam,W,H,label,shift,trail=trail)
def sheet(draws,path,cols=9,quality=86):
    """draws = list of rows of pictures"""
    out=[]
    for r in draws:
        for i in range(0,len(r),cols):
            l=list(r[i:i+cols])
            while len(l)<min(cols,max(len(x) for x in draws)): l.append(np.full_like(l[0],40))
            out.append(np.hstack(l))
    w=max(x.shape[1] for x in out); out=[np.pad(x,((0,0),(0,w-x.shape[1]),(0,0)),constant_values=40) for x in out]; cv2.imwrite(path,np.vstack(out)[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,quality])
