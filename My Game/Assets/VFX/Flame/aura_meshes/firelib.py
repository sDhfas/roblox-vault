import ctypes, numpy as np, cv2, math, os, struct, json
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter, map_coordinates
L=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),"libsim.so"))
f=ctypes.c_float; fp=np.ctypeslib.ndpointer(np.float32,flags="C"); ip=np.ctypeslib.ndpointer(np.int32,flags="C")
L.step.argtypes=[f]*6+[ctypes.c_int]+[f]*3
L.source.argtypes=[fp]*5+[ctypes.c_int]
L.getT.argtypes=[fp]; L.maxv.restype=f
L.raster.argtypes=[fp,ip,ip,ctypes.c_int,ctypes.c_int,ctypes.c_int,fp,ip]
# displayed anime palette, outside -> inside (measured from the reference frames)
PAL=[(140,24,6),(206,36,6),(238,92,12),(250,140,24),(250,190,58),(253,240,140)]
class Sim:
    def __init__(s,x,y,z): s.d=(x,y,z); L.init(x,y,z)
    def step(s,dt=.5,buoy=.5,vort=.3,cool=.02,coolp=1.,drag=.0,iters=40,wx=0.,wz=0.,swirl=0.): L.step(dt,buoy,vort,cool,coolp,drag,iters,wx,wz,swirl)
    def source(s,m,t,u,v,w): # arrays [z,y,x], y up to ymax
        L.source(*[np.ascontiguousarray(a,np.float32) for a in (m,t,u,v,w)],m.shape[1])
    def T(s):
        x,y,z=s.d; a=np.empty((z,y,x),np.float32); L.getT(a); return a
def shell(vol,iso,smooth=.8,ds=1.0,spacing=1.0):
    """isosurface of vol[z,y,x]; returns verts (x,y,z) in grid units, faces CCW from outside"""
    v=np.pad(gaussian_filter(vol,smooth) if smooth else vol,2)
    if ds!=1.0:
        n=[max(4,int(round(d*ds))) for d in v.shape]; g=np.meshgrid(*[np.linspace(0,d-1,m) for d,m in zip(v.shape,n)],indexing="ij")
        v2=map_coordinates(v,g,order=1); sc=np.array([(d-1)/(m-1) for d,m in zip(v.shape,n)])
    else: v2,sc=v,np.ones(3)
    v2[0]=v2[-1]=0; v2[:,0]=v2[:,-1]=0; v2[:,:,0]=v2[:,:,-1]=0
    if v2.max()<=iso: return np.zeros((0,3),np.float32),np.zeros((0,3),np.int32)
    p,fa,_,_=marching_cubes(v2,iso,allow_degenerate=False); p=p*sc-2+.5
    p=p[:,::-1].astype(np.float32); fa=fa.astype(np.int32)
    a,b,c=p[fa[:,0]],p[fa[:,1]],p[fa[:,2]]
    if np.einsum("ij,ij->",a,np.cross(b,c))<0: fa=fa[:,::-1].copy()
    return p,fa
def render(parts,W=360,H=480,scale=4.,yaw=0.,pitch=0.,center=(0,0,0),bg=(10,6,14),glow=True):
    """parts: list of (verts, faces(CCW outside), rgb displayed, inverted)"""
    zb=np.full(W*H,-1e9,np.float32); ib=np.full(W*H,-1,np.int32); cols=[]
    cy,sy=math.cos(yaw),math.sin(yaw); cp,sp=math.cos(pitch),math.sin(pitch)
    R=np.array([[1,0,0],[0,cp,-sp],[0,sp,cp]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])
    for n,(p,fa,c,inv) in enumerate(parts):
        cols.append(c)
        if len(fa)==0: continue
        q=((p-np.array(center))@R.T*scale).astype(np.float32); q[:,0]+=W/2; q[:,1]+=H/2
        t=fa[:,::-1] if inv else fa
        L.raster(np.ascontiguousarray(q),np.ascontiguousarray(t.astype(np.int32)),np.full(len(t),n,np.int32),len(t),W,H,zb,ib)
    im=np.zeros((H,W,3),np.uint8); im[:]=bg; ib=ib.reshape(H,W); cols=np.array(cols,np.uint8) if cols else np.zeros((1,3),np.uint8)
    im[ib>=0]=cols[ib[ib>=0]]
    if glow:
        g=np.where((ib>=0)[...,None],im,0).astype(np.uint8); g=cv2.addWeighted(cv2.GaussianBlur(g,(0,0),W/40),.55,cv2.GaussianBlur(g,(0,0),W/12),.45,0); im=cv2.add(im,(g*.6).astype(np.uint8))
    return im
def tris(parts): return sum(len(p[1]) for p in parts)
def save(path,im): cv2.imwrite(path,cv2.cvtColor(im,cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,90])
Lq=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),"libqem.so")); Lq.simplify.argtypes=[fp,ctypes.c_int,ip,ctypes.c_int,ctypes.c_int,ctypes.c_double,ctypes.POINTER(ctypes.c_int)]
def drop_small(p,fa,mintri=24):
    """remove tiny floating specks"""
    if len(fa)==0: return p,fa
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    n=len(p); e=np.vstack([fa[:,[0,1]],fa[:,[1,2]]]); _,lab=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(n,n)),directed=False)
    cnt=np.bincount(lab[fa[:,0]],minlength=lab.max()+1); keep=cnt[lab[fa[:,0]]]>=mintri; fa=fa[keep]
    u,inv=np.unique(fa,return_inverse=True); return p[u],inv.reshape(-1,3).astype(np.int32)
def simplify(p,fa,target,ag=7.):
    if len(fa)<=target or len(fa)==0: return p.astype(np.float32),fa.astype(np.int32)
    P=np.ascontiguousarray(p,np.float32).copy(); Fa=np.ascontiguousarray(fa,np.int32).copy(); nv=ctypes.c_int()
    k=Lq.simplify(P,len(P),Fa,len(Fa),int(target),ag,ctypes.byref(nv)); return P[:nv.value].copy(),Fa[:k].copy()
def normals(p,fa):
    n=np.zeros_like(p); c=np.cross(p[fa[:,1]]-p[fa[:,0]],p[fa[:,2]]-p[fa[:,0]])
    for i in range(3): np.add.at(n,fa[:,i],c)
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
def glb(path,meshes):
    """meshes: list of dict(name,p,f[,uv][,color (n,3|4) 0..1])  y-up, right-handed, CCW front"""
    bufs=[];views=[];acc=[];ms=[];nodes=[];off=0
    def add(a,target,typ,ct,mm=False):
        nonlocal off
        b=a.tobytes(); b+=b"\0"*((4-len(b)%4)%4); views.append(dict(buffer=0,byteOffset=off,byteLength=len(a.tobytes()),target=target)); bufs.append(b); off+=len(b)
        d=dict(bufferView=len(views)-1,componentType=ct,count=len(a) if a.ndim>1 else a.size,type=typ)
        if mm: d["min"]=a.min(0).tolist(); d["max"]=a.max(0).tolist()
        acc.append(d); return len(acc)-1
    for m in meshes:
        p=m["p"].astype(np.float32); fa=m["f"].astype(np.uint32); at={"POSITION":add(p,34962,"VEC3",5126,True),"NORMAL":add(m.get("n",normals(p,fa)).astype(np.float32),34962,"VEC3",5126)}
        uv=m.get("uv"); at["TEXCOORD_0"]=add((uv if uv is not None else np.zeros((len(p),2))).astype(np.float32),34962,"VEC2",5126)
        if m.get("color") is not None:
            c=np.asarray(m["color"],np.float32); c=np.hstack([c,np.ones((len(c),1),np.float32)]) if c.shape[1]==3 else c; at["COLOR_0"]=add(c.astype(np.float32),34962,"VEC4",5126)
        ms.append(dict(name=m["name"],primitives=[dict(attributes=at,indices=add(fa.reshape(-1),34963,"SCALAR",5125),material=0)])); nodes.append(dict(name=m["name"],mesh=len(ms)-1))
    j=dict(asset=dict(version="2.0",generator="fuga fire sim"),scene=0,scenes=[dict(nodes=list(range(len(nodes))))],nodes=nodes,meshes=ms,accessors=acc,bufferViews=views,buffers=[dict(byteLength=off)],materials=[dict(name="M",pbrMetallicRoughness=dict(baseColorFactor=[1,1,1,1],metallicFactor=0,roughnessFactor=1))])
    js=json.dumps(j,separators=(",",":")).encode(); js+=b" "*((4-len(js)%4)%4); bb=b"".join(bufs)
    open(path,"wb").write(struct.pack("<4sII",b"glTF",2,12+8+len(js)+8+len(bb))+struct.pack("<I4s",len(js),b"JSON")+js+struct.pack("<I4s",len(bb),b"BIN\0")+bb)
L.opts.argtypes=[ctypes.c_int,f]; L.fillv.argtypes=[f]
L.setexp.argtypes=[f]; L.setT.argtypes=[fp]
