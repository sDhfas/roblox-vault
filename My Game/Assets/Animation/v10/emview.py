"""emview.py clip.jpg|clip.mp4 cam [f0 f1 step cols]: a clip of the class spin on the mirror, floor and rim hide what is below. cam = front low close side back top film"""
import sys, math, ctypes, numpy as np, cv2, os, subprocess
sys.path[:0]=["/home/claude/anim10","/mnt/user-data/outputs/inkview"]
import r6lib as A; from fight_core import parts
import inkdraw as D
MIR=5.35          # roblox: forward = -z, so the mirror's middle is at z = +5.35. floor y = 0
def ring(r0,r1,y0,y1,n=64):
    a=np.linspace(0,2*math.pi,n+1)[:-1]; c,s=np.cos(a),np.sin(a); L=[np.stack([r*c,np.full(n,y),r*s+MIR],-1) for r,y in ((r0,y0),(r0,y1),(r1,y1),(r1,y0))]; V=np.vstack(L); F=[]
    for q in range(3):
        for i in range(n): j=(i+1)%n; a0,a1,b0,b1=q*n+i,q*n+j,(q+1)*n+i,(q+1)*n+j; F+=[(a0,a1,b0),(a1,b1,b0)]
    return V,np.array(F,np.int32)
def disc(r,y,n=64): a=np.linspace(0,2*math.pi,n+1)[:-1]; V=np.vstack([[(0,y,MIR)],np.stack([r*np.cos(a),np.full(n,y),r*np.sin(a)+MIR],-1)]); return V,np.array([(0,1+(i+1)%n,1+i) for i in range(n)],np.int32)
SUN=np.array((-.45,.8,-.5)); SUN/=np.linalg.norm(SUN)
CORN=D.CORN; COL=dict(torso=(70,96,170),head=(226,190,150),rarm=(214,178,140),larm=(214,178,140),rleg=(62,66,84),lleg=(62,66,84))
BOX=dict(torso=((2,2,1),(0,0,0)),rarm=((1,2,1),(.5,-.5,0)),larm=((1,2,1),(-.5,-.5,0)),rleg=((1,2,1),(-.5,-1,0)),lleg=((1,2,1),(.5,-1,0)))
def shade(V,F,c): n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9; return np.ascontiguousarray(np.array(c,np.float32)*(.45+.6*np.maximum(0,n@SUN))[:,None],np.float32)
def body(row):
    out=[]
    for k,(M,o) in parts(row).items():
        M=np.array(M); o=np.array(o)+(0,3,0)
        if k=="head":
            n=20; a=np.linspace(0,2*math.pi,n+1)[:-1]; P=[(.40,0),(.61,.14),(.61,1.06),(.40,1.22)]; V=np.vstack([np.stack([r*np.cos(a),np.full(n,h),r*np.sin(a)],-1) for r,h in P]+[[(0,0,0),(0,1.22,0)]]); F=[]
            for q in range(3):
                for i in range(n): j=(i+1)%n; F+=[(q*n+i,(q+1)*n+i,q*n+j),(q*n+j,(q+1)*n+i,(q+1)*n+j)]
            F+=[(4*n+1,3*n+(i+1)%n,3*n+i) for i in range(n)]; F=np.array(F,np.int32); V=V@M.T+o; out.append((V,F,shade(V,F,COL[k])))
            for x,y,w,h in ((-.2,.72,.12,.24),(.2,.72,.12,.24),(0,.36,.5,.07),(-.26,.42,.07,.10),(.26,.42,.07,.10)): V=(CORN*(w,h,.1)+(x,y,-.585 if abs(x)<.1 else -.56))@M.T+o; out.append((V,D.BF,np.full((12,3),18,np.float32)))
        else: s,c=BOX[k]; V=(CORN*s+c)@M.T+o; out.append((V,D.BF,shade(V,D.BF,COL[k])))
    return out
STAGE=[(*ring(4.45,9.3,-1,0),(92,88,104)),(*ring(4.05,4.45,-1,.30),(204,156,70)),(*disc(4.06,.11),(10,8,16)),(*ring(9.6,16.4,-1,-.65),(70,66,80)),(*ring(16.6,60,-2,-2.4,48),(104,100,112))]
CAMS=dict(front=((0,3.4,-13),(0,2.2,2),42),low=((2.6,1.1,-6.6),(0,1.3,2.4),50),close=((1.6,1.7,-3.4),(.3,.9,2.6),46),side=((-12.5,2.6,.6),(0,1.8,1.4),42),right=((12.5,2.6,.6),(0,1.8,1.4),42),back=((3,5,14),(0,1.6,1),46),top=((0,15,-3),(0,0,2),42),q=((-7,3.4,-8),(0,1.8,1.6),44))
def draw(row,cam,W=360,H=360,label=""):
    c,l,f=CAMS[cam] if isinstance(cam,str) else cam; cam=D.Cam(W,H,f,c,l); zb=np.zeros((H,W),np.float32); img=np.empty((H,W,3),np.float32); img[:]=(58,50,84); glow=np.zeros_like(img)
    for V,F,c in STAGE: col=shade(V,F,c); D.R.tris(cam(V),F,col,len(F),W,H,cam.k,zb,img,glow,1.,1,0.)
    for V,F,col in body(row): D.R.tris(cam(V),F,col,len(F),W,H,cam.k,zb,img,glow,1.,1,0.)
    im=np.clip(img,0,255).astype(np.uint8)
    if label: cv2.putText(im,label,(6,16),cv2.FONT_HERSHEY_SIMPLEX,.45,(255,255,255),1,cv2.LINE_AA)
    return im
if __name__=="__main__":
    clip,out,cams=sys.argv[1:4]; n,rows,info=A.load("/home/claude/anim10/clips/%s.blend"%clip); import emerge10; rows=emerge10.post(n,rows); a=[int(x) for x in sys.argv[4:]]; 
    if out.endswith(".mp4"):
        W,H=int(os.environ.get("W","640")),int(os.environ.get("H","480")); p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","%dx%d"%(W*len(cams.split(",")),H),"-r","60","-i","-","-pix_fmt","yuv420p","-crf","20",out],stdin=subprocess.PIPE)
        for f,r in enumerate(rows): p.stdin.write(np.hstack([draw(r,c,W,H,str(f)) for c in cams.split(",")]).tobytes())
        p.stdin.close(); p.wait(); sys.exit()
    F=list(range(a[0],a[1]+1,a[2])) if a else [q for q in info["hits"]]; cols=a[3] if len(a)>3 else 8; ims=[]
    for c in cams.split(","):
        L=[draw(rows[min(f,len(rows)-1)],c,300,300,"%s %d"%(c,f)) for f in F]
        while len(L)%cols: L.append(np.zeros((300,300,3),np.uint8))
        ims+=[np.hstack(L[i:i+cols]) for i in range(0,len(L),cols)]
    cv2.imwrite(out,np.vstack(ims)[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,88])
