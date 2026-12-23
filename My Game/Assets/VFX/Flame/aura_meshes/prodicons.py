"""Icons of the four Robux products: the crate itself on rays in its own colours. Roblox cuts product icons to a circle, so everything stays inside it."""
from auralib import *
import art3
S=1024; OUT="/mnt/user-data/outputs/vault/aura_meshes/product_icons"; os.makedirs(OUT,exist_ok=True)
CR=[("Zenin Clan",(214,150,86),(44,24,20),14),("Grade 1 Sorcerers",(150,226,255),(14,22,58),16),("Disaster Curses",(255,110,24),(52,10,18),18),("Special Grade",(196,120,255),(26,10,56),22)]
yy,xx=np.mgrid[0:S,0:S].astype(np.float32); X=(xx-S/2)/(S/2); Y=(yy-S/2)/(S/2); rr=np.sqrt(X*X+Y*Y); an=np.arctan2(Y,X)
for i,(n,c,d,k) in enumerate(CR):
    a=art3.whole(i); c=np.array(c,np.float32); d=np.array(d,np.float32); ray=((an/TAU*k)%1.0<.5).astype(np.float32)
    ray=cv2.GaussianBlur(ray,(0,0),1.2); m=np.clip(1.12-rr,0,1)**1.3*(.42+.5*ray); bg=d+(c-d)*m[...,None]*.8; bg=np.clip(bg,0,255).astype(np.uint8)
    key=(1,2,3); im=look(a,S,S,yaw=2.72,pitch=.24,bg=key,fit=.66); mask=(np.abs(im.astype(int)-np.array(key)).sum(-1)>0).astype(np.uint8)*255
    glow=cv2.GaussianBlur(cv2.dilate(mask,np.ones((25,25),np.uint8)),(0,0),26).astype(np.float32)/255; bg=np.clip(bg+(np.array([255,255,255],np.float32)*.55+c*.45-bg)*glow[...,None]*.55,0,255).astype(np.uint8)
    edge=cv2.dilate(mask,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19)))>0; bg[edge]=(12,8,18); out=bg.copy(); out[mask>0]=im[mask>0]
    out=cv2.resize(out,(512,512),interpolation=cv2.INTER_AREA); cv2.imwrite("%s/%d %s Crate.png"%(OUT,i+1,n),cv2.cvtColor(out,cv2.COLOR_RGB2BGR))
import glob; f=sorted(glob.glob(OUT+"/*.png")); cv2.imwrite("out/prodicons.jpg",np.hstack([cv2.imread(x) for x in f])); print(f,[os.path.getsize(x) for x in f])
