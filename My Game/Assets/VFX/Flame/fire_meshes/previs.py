"""offline previs: R6 body boxes + the real flame meshes, same transforms as in game. character space: y up from the ground, forward -z"""
import sys; sys.path.insert(0,__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"..","..","..","Animation"))
import numpy as np, walk_core as W, flame_core as F
from firelib import render, save
COLB={"Torso":(214,214,220),"Head":(226,190,166),"Right Arm":(206,172,150),"Left Arm":(206,172,150),"Right Leg":(236,236,240),"Left Leg":(236,236,240)}
BOXF=np.array([[0,1,3],[0,3,2],[4,6,7],[4,7,5],[0,4,5],[0,5,1],[2,3,7],[2,7,6],[0,2,6],[0,6,4],[1,5,7],[1,7,3]])
LIGHT=np.array([.35,.8,-.5]); LIGHT/=np.linalg.norm(LIGHT)
def body(pose,lum=1.,warm=(1,1,1)):
    out=[]
    for n,(R,C) in W.pose_parts(pose).items():
        R=np.array(R); C=np.array(C); s=np.array(W.PART_SIZE[n])/2; v=np.array([[a,b,c] for a in (-1,1) for b in (-1,1) for c in (-1,1)],float)*s; p=v@R.T+C
        for k in range(0,12,2):
            f=BOXF[k:k+2]; a,b,c=p[f[0]]; nn=np.cross(b-a,c-a); nn/=np.linalg.norm(nn)
            if nn.dot(p[f[0]].mean(0)-C)<0: f=f[:,::-1]; nn=-nn
            sh=(.42+.58*max(0,nn.dot(LIGHT)))*lum; out.append((p.astype(np.float32),f.astype(np.int32),tuple(int(min(255,x*sh*w)) for x,w in zip(COLB[n],warm)),False))
        if n=="Head": # face: two eyes and the front
            fv=np.array([[-.36,.12,-.615],[-.12,.12,-.615],[-.12,-.02,-.615],[-.36,-.02,-.615],[.12,.12,-.615],[.36,.12,-.615],[.36,-.02,-.615],[.12,-.02,-.615]])@R.T+C; ff=np.array([[0,1,2],[0,2,3],[4,5,6],[4,6,7]]); out.append((fv.astype(np.float32),np.vstack([ff,ff[:,::-1]]).astype(np.int32),(140,16,16),False))
    return out
def floor(r=9,c=(46,44,50)):
    out=[]; g=np.arange(-r,r+1,2.)
    for i,x in enumerate(g[:-1]):
        for j,z in enumerate(g[:-1]):
            p=np.array([[x,0,z],[x+1.96,0,z],[x+1.96,0,z+1.96],[x,0,z+1.96]],np.float32); f=np.array([[0,2,1],[0,3,2]],np.int32); out.append((p,f,tuple(int(q*(1+.12*((i+j)%2))) for q in c),False))
    return out
def put(parts,origin,R=np.eye(3),k=1.):
    k=np.broadcast_to(np.array(k,float),(3,)); return [(((p*k)@np.array(R).T+np.array(origin)).astype(np.float32),f,c,v) for p,f,c,v in parts]
def axes(fwd,up=(0,1,0)):
    """columns x,y,z with -z = fwd"""
    z=-np.array(fwd,float); z/=np.linalg.norm(z); x=np.cross(up,z); x/=np.linalg.norm(x); y=np.cross(z,x); return np.stack([x,y,z],1)
if __name__=="__main__":
    fr=F.build(); picks=(0,8,15,20,24,26,28,31,35,45,54,60,66,74,77,83,104,118,124,126,131,143)
    rows=[]
    for yaw,pitch in ((np.pi+.35,.22),(np.pi*1.5,.12),(.2,.25)):   # front three quarter / from his left side / from behind
        ims=[]
        for k in picks:
            im=render(floor(5)+body(fr[k]),W=200,H=230,scale=30,yaw=yaw,pitch=pitch,center=(0,2.6,0),bg=(24,22,28),glow=False); import cv2; cv2.putText(im,str(k),(6,18),cv2.FONT_HERSHEY_SIMPLEX,.5,(255,230,90),1,cv2.LINE_AA); ims.append(im)
        rows.append(np.hstack(ims[:11])); rows.append(np.hstack(ims[11:]))
    save("previs_pose.jpg",np.vstack(rows))
