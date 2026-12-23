# streakgen.py - the Fuga column's streak texture (ref: Roblox Fuga recreation). For BEAMS: image X runs ALONG the
# beam (up the column), image Y runs across it, so world-vertical streaks are horizontal bands here. Tiles along X.
import numpy as np, cv2, sys, os
W,H=512,256
rng=np.random.default_rng(9)
x=np.arange(W)/W
img=np.zeros((H,W,3),np.float32); a=np.zeros((H,W),np.float32)
def periodic(freqs,amps,ph):  # tileable along X
    return sum(am*np.sin(2*np.pi*(f*x)+p) for f,am,p in zip(freqs,amps,ph))
y=0
while y<H:
    w=int(rng.integers(3,22))
    kind=rng.choice(["orange","orange","orange","deep","white","gap"],p=[.28,.2,.12,.14,.2,.06])
    col={"orange":(255,int(rng.integers(135,200)),int(rng.integers(25,60))),"deep":(int(rng.integers(170,215)),int(rng.integers(30,60)),20),
         "white":(255,int(rng.integers(225,250)),int(rng.integers(170,215))),"gap":(255,150,40)}[kind]
    alpha={"orange":1,"deep":.95,"white":1,"gap":.25}[kind]
    # each streak breaks up / thins along its length (scrolls up the column)
    mod=0.85+0.15*periodic([1,2,3],[.6,.3,.2],rng.uniform(0,6.28,3))
    yy=np.arange(y,min(H,y+w))
    prof=np.sin(np.pi*(yy-y+.5)/w)**.6
    for i,row in enumerate(yy):
        img[row]=np.array(col[::-1],np.float32)  # BGR
        a[row]=alpha*prof[i]*np.clip(mod,0,1)
    y+=w
# thin dark red seams between streaks (the darker lines in the reference)
for _ in range(10):
    r=int(rng.integers(0,H)); img[r:r+1]=(20,30,150); a[r:r+1]=.95
img=cv2.GaussianBlur(img,(1,3),0); a=cv2.GaussianBlur(a,(1,3),0)
out=np.dstack([img,a*255]).clip(0,255).astype(np.uint8)
cv2.imwrite(os.path.join(sys.argv[1] if len(sys.argv)>1 else ".","FugaStreaks.png"),out)
print("ok")
