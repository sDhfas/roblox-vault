"""fltest11.py [film]: builds the flight, checks it, contact sheets as the film sees it"""
import sys, os, pickle, math, numpy as np, cv2
sys.path[:0]=["/home/claude/anim10","/mnt/user-data/outputs/inkview"]; os.chdir('/home/claude/anim10')
import r6lib as A, flight11 as F, jolt
os.makedirs("/tmp/w/fly2",exist_ok=True); O="/tmp/w/fly2/"
t,cuts,hits,exits,names,poses=F.flight(); raw=A.rows(t.end); rows=F.post("SpinFlight",raw); pickle.dump((rows,dict(zip(names,hits))),open("/tmp/w/em/flight11.pkl","wb"))
A.save("clips/SpinFlight.blend",t,cuts,hits,exits,names); jolt.report(rows,"flight")
import emview as E
def body(r): return np.array((r[3],r[4]+3,r[5]))          # roblox axes
import inkdraw as D
SEA=lambda R:[(*E.ring(R,60,-1,0),(60,190,190)),(*E.disc(R,.05),(12,10,18)),(*E.ring(R-.05,R+.5,-1,.06),(235,245,245))]
def shot(row,p,q,fov,W,H,roll=0,top=None,R=6.6,label=""):
    c=D.Cam(W,H,fov,p,q); up=np.array(top or (0,1,0),float); r=np.cross(c.f,up); c.r=r/np.linalg.norm(r); c.u=np.cross(c.r,c.f)
    if roll: c.r,c.u=-c.r,-c.u
    c.M=np.stack([c.r,c.u,c.f],1); zb=np.zeros((H,W),np.float32); img=np.empty((H,W,3),np.float32); img[:]=(70,110,215); glow=np.zeros_like(img)
    for V,F_,col0 in SEA(R): col=E.shade(V,F_,col0); D.R.tris(c(V),F_,col,len(F_),W,H,c.k,zb,img,glow,1.,1,0.)
    for V,F_,col in E.body(row): D.R.tris(c(V),F_,col,len(F_),W,H,c.k,zb,img,glow,1.,1,0.)
    im=np.clip(img,0,255).astype(np.uint8).copy()
    if label: cv2.putText(im,label,(6,16),cv2.FONT_HERSHEY_SIMPLEX,.45,(255,255,255),1,cv2.LINE_AA)
    return im
sm=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
CUT=2.72
def film(f):
    T=f/60; b=body(rows[f]); M=np.array((0,.11,5.35)); n=len(rows)-1; bs=np.mean([body(rows[min(n,max(0,f+i))]) for i in (-6,-4,-2,0,2,4,6)],0)
    if T<1.45: u=sm((T-.15)/1.1); p=M+np.array((0,.7,-7.5-.6*T))*(1-u)+np.array((0,1.7,-19))*u; return dict(p=p,q=(0,max(2.5,.72*b[1]),5.35),fov=58-11*u,roll=1)
    if T<CUT: a=-.30+.45*(T-1.45)/(CUT-1.45); return dict(p=M+(.4,26-2*(T-1.45)/1.4,-1.5),q=b+(0,.6,0),fov=52,top=(math.sin(a),0,math.cos(a)))
    v=sm((T-CUT)/1.95); w=sm((T-CUT-.9)/1.35); p=np.array((11.5,10.2,-7.5))*(1-v)+np.array((0,4.3,-15.6))*v; q=(bs+(0,.35,0))*(1-w)+np.array((0,3.45,.8))*w
    return dict(p=p,q=q,fov=50,R=4.05)
def movie(out,W=640,H=360):
    import subprocess
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","%dx%d"%(W,H),"-r","60","-i","-","-pix_fmt","yuv420p","-crf","20",out],stdin=subprocess.PIPE)
    for f in range(len(rows)): p.stdin.write(shot(rows[f],W=W,H=H,**film(f)).tobytes())
    p.stdin.close(); p.wait()
def sheet(out,FR,cam,cols=10,s=250):
    L=[(shot(rows[f],W=int(s*1.4),H=s,label=str(f),**cam(f)) if cam is film else E.draw(rows[f],cam(f) if callable(cam) else cam,s,s,str(f))) for f in FR]
    while len(L)%cols: L.append(np.zeros_like(L[0]))
    cv2.imwrite(out,np.vstack([np.hstack(L[i:i+cols]) for i in range(0,len(L),cols)])[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,86])
import emtest; emtest.gaps(rows); emtest.slide(rows,dict(zip(names,hits)))
if __name__=="__main__":
    n=len(rows)
    sheet(O+"film.jpg",range(4,n,6),film,cols=8,s=230)
    follow=lambda dx,dy,dz,fov: (lambda f: (tuple(body(rows[f])+(dx,dy,dz)),tuple(body(rows[f])),fov))
    sheet(O+"sidef.jpg",range(100,n,5),follow(-12,1,-1,36)); sheet(O+"frontf.jpg",range(100,n,5),follow(1,1,-12,36))
    if "film" in sys.argv: movie(O+"film.mp4")
