# lobby crate stations without the four invented chests: pads, pedestals, gold rings and lights stay (from lobby3_Stations.glb).
# The lights and rings get the colours of the real crates (Shared.Aura.Crates). glb = world coordinates with x and z turned round
import json,struct,numpy as np,sys
SRC="/mnt/user-data/uploads/roblox-vault/My Game/Assets/ReggieStar/lobby3_Stations.glb"
b=open(SRC,"rb").read()
n=struct.unpack("<I",b[12:16])[0]; j=json.loads(b[20:20+n]); bin_=b[20+n+8:]
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}; NC={"SCALAR":1,"VEC2":2,"VEC3":3,"VEC4":4}
def acc(i):
    a=j["accessors"][i]; v=j["bufferViews"][a["bufferView"]]; t=CT[a["componentType"]]; c=NC[a["type"]]
    off=v.get("byteOffset",0)+a.get("byteOffset",0); st=v.get("byteStride",0) or np.dtype(t).itemsize*c
    out=np.empty((a["count"],c),t)
    raw=np.frombuffer(bin_,np.uint8)
    idx=off+np.arange(a["count"])[:,None]*st+np.arange(np.dtype(t).itemsize*c)[None]
    return raw[idx].copy().view(t).reshape(a["count"],c), a
node={nd["name"]:j["meshes"][nd["mesh"]]["primitives"][0] for nd in j["nodes"] if "mesh" in nd}
COL={402:(214,150,86),418:(110,200,255),434:(255,96,20),450:(178,96,255)}
def srgb2lin(c):
    c=np.array(c)/255.0
    return np.where(c<=0.04045,c/12.92,((c+0.055)/1.055)**2.4)
out=[]
for name,top in (("Crates_Stone",3.95),("Crates_Gold",3.95),("Crates_Rune",3.95)):
    p=node[name]; P,_=acc(p["attributes"]["POSITION"]); N,_=acc(p["attributes"]["NORMAL"]); U,_=acc(p["attributes"]["TEXCOORD_0"]); C,ca=acc(p["attributes"]["COLOR_0"]); I,_=acc(p["indices"])
    I=I.reshape(-1,3).astype(np.int64)
    keep=(P[I][:,:,1].max(1)<=top)
    print(name,"tris",len(I),"kept",keep.sum(),"y",P[:,1].min(),P[:,1].max(),"col",C.dtype,ca.get("normalized"),C[0])
    I=I[keep]; used=np.unique(I); remap=-np.ones(len(P),int); remap[used]=np.arange(len(used)); I=remap[I]
    P,N,U,C=P[used],N[used],U[used],C[used]
    z=P[:,2]
    if name=="Crates_Rune":
        mx=np.iinfo(C.dtype).max if C.dtype!=np.float32 else 1.0
        for zz,c in COL.items():
            m=np.abs(z-zz)<8
            v=np.array(c)/255.0  # same convention as the original file: see print
            C[m,:3]=(v*mx) if C.dtype!=np.float32 else v
    print("   bounds",P.min(0),P.max(0),"verts",len(P))
    out.append((name.replace("Crates_","CratePads"),P,N,U,C,I))
def glb(path,meshes):
    J={"asset":{"version":"2.0"},"scene":0,"scenes":[{"nodes":list(range(len(meshes)))}],"nodes":[],"meshes":[],"accessors":[],"bufferViews":[],"materials":[{"name":"M","pbrMetallicRoughness":{"baseColorFactor":[1,1,1,1],"metallicFactor":0,"roughnessFactor":1}}]}
    blob=bytearray()
    def add(arr,typ,target,mm=False,norm=False):
        while len(blob)%4: blob.append(0)
        off=len(blob); blob.extend(arr.tobytes())
        J["bufferViews"].append({"buffer":0,"byteOffset":off,"byteLength":arr.nbytes,"target":target})
        ct={np.dtype(np.float32):5126,np.dtype(np.uint32):5125,np.dtype(np.uint8):5121,np.dtype(np.uint16):5123}[arr.dtype]
        a={"bufferView":len(J["bufferViews"])-1,"componentType":ct,"count":len(arr) if typ!="SCALAR" else arr.size,"type":typ}
        if mm: a["min"],a["max"]=[float(x) for x in arr.min(0)],[float(x) for x in arr.max(0)]
        if norm: a["normalized"]=True
        J["accessors"].append(a); return len(J["accessors"])-1
    for name,P,N,U,C,I in meshes:
        pr={"attributes":{"POSITION":add(P.astype(np.float32),"VEC3",34962,True),"NORMAL":add(N.astype(np.float32),"VEC3",34962),"TEXCOORD_0":add(U.astype(np.float32),"VEC2",34962),"COLOR_0":add(C,"VEC%d"%C.shape[1],34962,norm=C.dtype!=np.float32)},"indices":add(I.reshape(-1).astype(np.uint32),"SCALAR",34963),"material":0}
        J["meshes"].append({"name":name,"primitives":[pr]}); J["nodes"].append({"name":name,"mesh":len(J["meshes"])-1})
    while len(blob)%4: blob.append(0)
    J["buffers"]=[{"byteLength":len(blob)}]
    js=json.dumps(J,separators=(",",":")).encode(); js+=b" "*((4-len(js)%4)%4)
    open(path,"wb").write(b"glTF"+struct.pack("<II",2,12+8+len(js)+8+len(blob))+struct.pack("<I",len(js))+b"JSON"+js+struct.pack("<I",len(blob))+b"BIN\0"+bytes(blob))
if __name__=="__main__":
    import os
    d="/mnt/user-data/outputs/vault/Assets/VFX/Flame/overhaul/"; os.makedirs(d,exist_ok=True)
    glb(d+"CratePads.glb",out); print(os.path.getsize(d+"CratePads.glb"))
    for n_,P,*_ in out:
        lo,hi=P.min(0),P.max(0); c=(lo+hi)/2; print(n_,"place at",(-c[0],c[1],-c[2]),"size",hi-lo)
