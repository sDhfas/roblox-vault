# the face of the daily wheel: 12 slices with the pixel icons of the shop (the amounts are written by the game from Shared.Daily). ORDER must match Shared.Daily.Wheel
import re,math,cv2,numpy as np,sys
S=960; C=S/2; R=476
ORDER=["Jackpot","Spin","Gold","Spin","Gold","Crate","Gold","Spin","Gold","Spin","Gold","Lucky"]
ICON=dict(Gold="Coin",Spin="Ticket",Crate="Crate",Lucky="Lucky",Jackpot="Cash3")
COL=dict(Gold=(150,94,26),Spin=(44,58,150),Crate=(120,60,34),Lucky=(158,34,96),Jackpot=(186,34,40))      # rgb
src=open('/home/claude/game/src/RS.Shared.Shop.Icons.lua').read()
def icon(n):
    m=re.search(r'\b'+n+r' = \{ "([0-9A-F]+)", "([0-9a-z]+)" \}',src); pal=[tuple(int(m.group(1)[i+j:i+j+2],16) for j in(0,2,4)) for i in range(0,len(m.group(1)),6)]
    d=lambda c:ord(c)-87 if ord(c)>=97 else ord(c)-48; q=m.group(2); return [(d(q[i]),d(q[i+1]),d(q[i+2]),d(q[i+3]),pal[d(q[i+4])]) for i in range(0,len(q),5)]
img=np.zeros((S,S,4),np.uint8)
def bgr(c,k=1.0): return tuple(int(max(0,min(255,x*k))) for x in (c[2],c[1],c[0]))+(255,)
def pt(a,r): a=math.radians(a); return (C+math.sin(a)*r,C-math.cos(a)*r)
def poly(p,c): cv2.fillPoly(img,[np.round(np.array(p)*16).astype(np.int32)],c,cv2.LINE_AA,4)
def ring(a0,a1,r0,r1,c):
    n=10; poly([pt(a0+(a1-a0)*i/n,r1) for i in range(n+1)]+[pt(a1-(a1-a0)*i/n,r0) for i in range(n+1)],c)
cv2.circle(img,(S//2,S//2),R,bgr((20,12,18)),-1,cv2.LINE_AA)
for i,k in enumerate(ORDER):
    a=i*30; c=COL[k]; f=1.0 if i%2==0 else .80
    for r0,r1,m in ((96,210,.46),(210,300,.62),(300,380,.80),(380,440,1.0),(440,456,1.35)): ring(a-15,a+15,r0,r1,bgr(c,m*f))
    # a lighter edge on the left of each slice, a darker one on the right: the slices look like plates
    for s,m in ((-1,1.5),(1,.35)):
        p=[pt(a+s*15,96),pt(a+s*15,440),pt(a+s*(15-1.0),440),pt(a+s*(15-3.4),96)]; poly(p,bgr(c,m*f*.7))
for i in range(12):                                              # gold bars between the slices
    a=i*30+15; ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a))
    for w,c in ((5,(26,14,10)),(2.4,(236,186,74))):
        p0,p1=pt(a,92),pt(a,452); poly([(p0[0]-ca*w,p0[1]-sa*w),(p1[0]-ca*w,p1[1]-sa*w),(p1[0]+ca*w,p1[1]+sa*w),(p0[0]+ca*w,p0[1]+sa*w)],bgr(c))
for r,w,c in ((464,18,(66,16,20)),(456,5,(236,186,74)),(474,4,(236,186,74))): cv2.circle(img,(S//2,S//2),r,bgr(c),w,cv2.LINE_AA)
for i in range(60):
    if i%5: p0,p1=pt(i*6,459),pt(i*6,470); cv2.line(img,tuple(int(x) for x in p0),tuple(int(x) for x in p1),bgr((255,226,140)),3,cv2.LINE_AA)
for i,k in enumerate(ORDER):                                     # the icons, upright when their slice is on top
    a=math.radians(i*30); q=(6.4 if k=="Jackpot" else 5.6); r=262
    for x,y,w,h,c in icon(ICON[k]):
        p=[]
        for u,v in ((x,y),(x+w,y),(x+w,y+h),(x,y+h)):
            dx,dy=(u-12)*q,(v-12)*q-r; p.append((C+dx*math.cos(a)-dy*math.sin(a),C+dx*math.sin(a)+dy*math.cos(a)))
        poly(p,bgr(c))
for r,c in ((98,(20,12,18)),(92,(236,186,74)),(82,(30,16,24)),(76,(92,20,28)),(64,(24,12,20))): cv2.circle(img,(S//2,S//2),r,bgr(c),-1,cv2.LINE_AA)
for a in range(0,360,45):                                        # the star in the middle
    r=52 if a%90==0 else 30; poly([pt(a,r),pt(a+22,13),pt(a,0),pt(a-22,13)],bgr((236,186,74)) if a%90==0 else bgr((214,60,60)))
cv2.circle(img,(S//2,S//2),9,bgr((255,240,190)),-1,cv2.LINE_AA)
o='/mnt/user-data/outputs/vault/Assets/VFX/Flame/overhaul/'; cv2.imwrite(o+'WheelFace.png',img)
bg=np.full((S,S,3),(60,40,50),np.uint8); al=img[...,3:]/255.; cv2.imwrite('/tmp/wf.jpg',cv2.resize((img[...,:3]*al+bg*(1-al)).astype(np.uint8),(520,520),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,85])
