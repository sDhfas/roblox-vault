import numpy as np, random, math, json, cv2
W,H,OX,OY=600,280,200,30     # cells; cell (0,0) = menu layout origin
R=random.Random(7)
pal=[]; pi={}
def c(h):
    if h not in pi: pi[h]=len(pal); pal.append(h)
    return pi[h]
CMDS=[0]
class L:
    def __init__(s): s.g=np.full((H,W),-1,int)
    def r(s,x,y,w,h,col):
        x=int(round(x))+OX;y=int(round(y))+OY;w=int(round(w));h=int(round(h))
        x2=min(W,x+w);y2=min(H,y+h);x=max(0,x);y=max(0,y)
        CMDS[0]+=1
        if x2>x and y2>y: s.g[y:y2,x:x2]=c(col) if col else -1
names=["sky","moon","far","mid","ground","front"]
S={n:L() for n in names}; glow=[]
def light(x,y,r,col="FF7B37"): glow.append([round(x),round(y),r,col])
X0,X1=-OX,W-OX
# ---------- sky
bands=[(-30,"07060D"),(6,"0B0812"),(24,"110A18"),(40,"190C1D"),(54,"230E20"),(66,"2F1122"),(78,"3D1524"),(90,"4E1925"),(101,"621E26")]
s=S["sky"]
for i,(y,col) in enumerate(bands):
    s.r(X0,y,W,150-y,col)
    if i:
        for k in range(9):  # broken edge between bands
            w=R.randint(5,20); x=R.randint(X0,X1); s.r(x,y-R.choice([2,2,4]),w,1,col); s.r(R.randint(X0,X1),y+1,w,1,bands[i-1][1])
for k in range(70):
    x=R.randint(X0,X1);y=int(R.triangular(-28,62,-10)); b=R.random()
    s.r(x,y,1,1,"83909B" if b>.75 else "4D5667" if b>.35 else "54232B")
    if b>.95:
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)): s.r(x+dx,y+dy,1,1,"4D5667")
# ---------- moon
m=S["moon"]; mx,my,mr=100,57,54
def disc(l,cx,cy,r,col,clip=None):
    for y in range(-r,r+1):
        w=int(math.sqrt(max(0,r*r+r*.6-y*y)))
        l.r(cx-w,cy+y,2*w+1,1,col)
disc(m,mx,my,mr+7,"34111F"); disc(m,mx,my,mr+3,"4A1622")
disc(m,mx,my,mr,"C5422F"); disc(m,mx+1,my+2,mr-2,"84222A"); disc(m,mx+4,my+7,mr-9,"5E1822")
for x,y,r in((68,28,7),(88,16,4),(128,24,8),(140,46,6),(60,52,6),(106,10,3),(118,38,3),(78,40,3),(145,66,5),(55,70,4)):
    disc(m,x,y,r,"4C1420"); disc(m,x+1,y+1,r-1,"6C1D27") if r>3 else None
def cloud(l,x,y,w,col,hi=None):
    n=R.randint(3,5); 
    for i in range(n):
        ww=w*(1-.2*i)*R.uniform(.75,1); l.r(x+R.uniform(-.12,.12)*w-ww/2,y-i*2,ww,2,col)
    if hi: l.r(x-w*.2,y-n*2,w*.35,1,hi)
    l.r(x-w*.75,y+2,w*.6,1,col); l.r(x+w*.2,y+3,w*.5,1,col)
for x,y,w in((38,72,70),(168,66,74),(150,18,44),(48,20,36)): cloud(m,x,y,w,"3D1524","6E2129")
for x,y,w in((-60,40,90),(-140,22,70),(-120,66,100),(262,34,96),(340,58,90),(330,14,60),(-20,8,46),(225,8,50)): cloud(m,x,y,w,"2B1021","4A1824")
# ---------- mountains
def ridge(l,base,amp,step,col,hi,seed,peaks):
    rr=random.Random(seed); x=X0
    while x<X1:
        t=sum(a*max(0,1-abs(x-p)/w) for p,a,w in peaks)
        h=t+rr.uniform(0,amp); w=step
        l.r(x,base-h,w,150-(base-h),col)
        if hi and rr.random()<.55: l.r(x,base-h,w,1,hi)
        x+=w
f=S["far"]
ridge(f,104,4,5,"2C1020","54202A",3,[(-150,46,90),(-60,30,70),(10,20,60),(195,24,60),(270,34,80),(355,48,95)])
ridge(f,110,4,5,"1E0C1A","3A1522",5,[(-190,40,60),(-100,32,50),(-20,16,50),(225,18,50),(310,34,56),(390,42,60)])
for y,x,w in((101,-150,80),(105,-60,60),(98,300,80),(104,230,60),(107,-190,50),(107,350,60)): f.r(x,y,w,2,"4A1A27"); f.r(x+10,y+2,w*.7,1,"4A1A27")
# ---------- buildings
def roof(l,cx,y,hw,h,edge="4D5667",top="30344A",body="1C1D30"):
    for i in range(h):
        w=hw*(.42+.58*((i+1)/h)**1.5); l.r(cx-w,y+i,2*w,1,top if i<h*.45 else body)
    l.r(cx-hw,y+h-1,2*hw,1,edge)
    l.r(cx-hw-2,y+h-3,3,2,edge); l.r(cx+hw-1,y+h-3,3,2,edge); l.r(cx-hw-3,y+h-5,2,2,edge); l.r(cx+hw+1,y+h-5,2,2,edge)
    l.r(cx-hw+3,y+h,2*hw-6,1,"110B16")
def pagoda(l,cx,base,n,hw,th):
    y=base
    for i in range(n):
        w=hw*(1-.12*i); wall=round(w*.62); h=th-(i>2)
        l.r(cx-wall,y-h,2*wall,h,"391420")
        for k in range(-wall,wall+1,max(4,wall//2)): l.r(cx+k-(k>=wall),y-h,1,h,"80262A")
        for k in range(-wall+2,wall-2,5):
            l.r(cx+k,y-h+2,3,h-4,"FFBD60"); l.r(cx+k,y-h+2,3,1,"FF7B37"); l.r(cx+k+1,y-h+2,1,h-4,"E57030")
        l.r(cx-wall-2,y-1,2*wall+4,1,"622B27")
        if abs(cx-100)<200: light(cx,y-h/2,round(w*.9))
        y-=h; roof(l,cx,y-6,round(w),6); y-=6
    l.r(cx-1,y-12,2,12,"9A7455"); 
    for k in range(3): l.r(cx-2,y-10+k*3,4,1,"CCA473")
    l.r(cx-1,y-14,2,2,"FFBD60")
def torii(l,cx,base,h,hw,t=3,far=False):
    a,b,d=("80262A","54232B","391420") if far else ("D03A3A","A8282A","701828")
    for sx in(-1,1):
        x=cx+sx*hw-(t if sx>0 else 0)
        l.r(x,base-h,t,h,b); l.r(x,base-h,1,h,a); l.r(x+t-1,base-h,1,h,d)
        l.r(x-1,base-round(h*.1),t+2,round(h*.1),"1C1D30"); l.r(x-1,base-round(h*.1),t+2,1,"4D5667")
    y=base-h
    l.r(cx-hw-t,y+round(h*.24),2*hw+2*t,t,b); l.r(cx-hw-t,y+round(h*.24),2*hw+2*t,1,a)
    l.r(cx-t/2,y,t,round(h*.24),b)
    e=hw+2*t+2
    l.r(cx-e+2,y-1,2*e-4,t,b); l.r(cx-e+2,y-1,2*e-4,1,a)
    l.r(cx-e,y-1-t//2-1,2*e,t//2+1,"30344A"); l.r(cx-e,y-2-t//2,2*e,1,"83909B" if not far else "4D5667")
    for sx in(-1,1):
        for k in(0,1): l.r(cx+sx*(e+k*2)-1,y-3-t//2-k,3,2,"30344A" if k==0 else "4D5667")
    if not far: # rope + paper streamers
        yy=y+round(h*.24)+t+1
        for k in range(-hw+t+1,hw-t-1):
            sag=round(3.5*(1-(k/(hw-t))**2)); l.r(cx+k,yy+sag,1,2,"CCA473" if k%3 else "9A7455")
        for k in range(-hw+t+5,hw-t-4,8):
            sag=round(3.5*(1-(k/(hw-t))**2)); y2=yy+sag+2
            l.r(cx+k,y2,2,2,"FFEDD0"); l.r(cx+k+1,y2+2,2,2,"BFC1B1"); l.r(cx+k,y2+4,2,2,"FFEDD0")
def cedar(l,x,base,h,col,hi):
    l.r(x-1,base-6,2,6,"110308")
    n=max(4,h//7)
    for i in range(n):
        w=1+(h*.24)*(i+1)/n; y=base-h+i*(h-4)/n
        l.r(x-w,y+2,2*w,h/n,col); l.r(x-w*.6,y,1.2*w,3,col); l.r(x-w*.6,y,w*.5,1,hi)
d=S["mid"]
rr=random.Random(11)
for x in range(X0,X1,13):
    if 12<x<190: continue
    cedar(d,x+rr.randint(-2,2),118,rr.randint(26,42),"180B18","341422")
pagoda(d,-62,117,5,24,11); pagoda(d,262,117,5,24,11)
pagoda(d,-150,117,3,20,9); pagoda(d,350,117,3,20,9)
def hall(cx,base,hw):
    d.r(cx-hw+4,base-15,2*hw-8,15,"391420")
    for k in range(-hw+5,hw-6,7):
        d.r(cx+k,base-12,5,9,"FFBD60"); d.r(cx+k+2,base-12,1,9,"A75236"); d.r(cx+k,base-8,5,1,"A75236"); d.r(cx+k,base-12,5,1,"FF7B37")
    for k in(-hw+4,-hw//3,hw//3,hw-6): d.r(cx+k,base-15,2,15,"A8282A")
    d.r(cx-hw,base-2,2*hw,2,"622B27"); roof(d,cx,base-26,hw+3,11); light(cx,base-7,round(hw*.9))
hall(-105,119,22); hall(305,119,22)
# red fence between buildings
for x in list(range(X0,8,6))+list(range(194,X1,6)):
    d.r(x,113,1,8,"80262A"); 
for a,b in((X0,8),(194,X1)): d.r(a,114,b-a,1,"A8282A"); d.r(a,117,b-a,1,"701828")
torii(d,-22,124,44,17,4); torii(d,222,124,44,17,4)
# ---------- ground
g=S["ground"]
gb=[(119,"2A1420"),(124,"22111D"),(134,"1B0E19"),(150,"150B15"),(172,"100911"),(198,"0B070D")]
for i,(y,col) in enumerate(gb):
    g.r(X0,y,W,250-y,col)
    if i:
        for k in range(7): g.r(R.randint(X0,X1),y-R.choice([1,2]),R.randint(6,26),1,col)
g.r(X0,119,W,1,"4A1D28")
# paving: rows of slabs in perspective
for y,step,col in((127,16,"301823"),(134,20,"2A1520"),(143,26,"24121D"),(154,33,"1F101A"),(168,42,"1A0E17"),(185,54,"160C14")):
    off=R.randint(0,step)
    g.r(X0,y,W,1,col)
    for x in range(X0+off,X1,step): g.r(x,y+1,1,step*.36,col)
# steps down from the shrine
y=122;i=0;hw=40
while y<250:
    h=3+round(i*.62); hw=40+i*4.2
    g.r(100-hw,y,2*hw,h,"1A111D"); g.r(100-hw,y,2*hw,1,"3A2B3A" if i<4 else "30222F"); g.r(100-hw,y+1,2*hw,1,"261A28"); g.r(100-hw,y+h-1,2*hw,1,"0D0810")
    for sx in(-1,1): # stone border
        x=100+sx*hw-(0 if sx>0 else 4); g.r(x,y-1,4,h+1,"30344A"); g.r(x,y-1,4,1,"83909B" if i<5 else "4D5667"); g.r(x+(3 if sx>0 else 0),y,1,h,"1C1D30")
    # red carpet glow down the middle
    g.r(100-9-i*1.2,y,18+i*2.4,1,"5A1A24"); g.r(100-9-i*1.2,y+1,18+i*2.4,h-1,"2E0F19")
    y+=h;i+=1
# ---------- lanterns (x, base, scale)
def lantern(l,x,b,k):
    A,B,C2,D="83909B","4D5667","30344A","1C1D30"
    def q(dx,dy,w,h,col): l.r(x+dx*k,b+dy*k,w*k,h*k,col)
    q(-4,-2,8,2,C2); l.r(x-4*k,b-2*k,8*k,1,A); q(-3,-3,6,1,B)
    q(-1.5,-10,3,7,B); l.r(x-1.5*k,b-10*k,1,7*k,A); l.r(x+1.5*k-1,b-10*k,1,7*k,D)
    q(-3.5,-11.5,7,1.5,C2); l.r(x-3.5*k,b-11.5*k,7*k,1,A)
    q(-2.5,-16,5,4.5,D); q(-1.5,-15.5,3,3.5,"FFBD60"); q(-1.5,-15.5,3,1,"FF7B37"); l.r(x,b-15.5*k,1,3.5*k,"FFE4A0")
    q(-5,-18,10,2,C2); l.r(x-5*k,b-18*k,10*k,1,A); q(-3.5,-19.5,7,1.5,B); q(-1.5,-21,3,1.5,C2); q(-.75,-22.5,1.5,1.5,A)
    l.r(x-5*k-1,b-19*k,2,2,A); l.r(x+5*k-1,b-19*k,2,2,A)
    light(x,b-13.8*k,round(11*k))
fr=S["front"]
for x,b,k in((14,148,1.6),(-76,194,3)):
    lantern(fr,x,b,k); lantern(fr,200-x,b,k)
# ---------- grave stones + fox statues
def grave(x,b,k,t):
    fr.r(x-4*k,b-2*k,8*k,2*k,"30344A"); fr.r(x-4*k,b-2*k,8*k,1,"4D5667")
    fr.r(x-2.5*k,b-t*k,5*k,(t-2)*k,"3A4056"); fr.r(x-2.5*k,b-t*k,5*k,1,"83909B"); fr.r(x-2.5*k,b-t*k,1,(t-2)*k,"4D5667"); fr.r(x+2.5*k-1,b-t*k,1,(t-2)*k,"1C1D30")
    for j in range(3): fr.r(x-.5*k,b-(t-2-j*2.2)*k,1*k,1.3*k,"1C1D30")
for x,b,k,t in((-86,134,1,10),(-100,137,1.1,8),(-116,134,1,11),(-132,140,1.2,9),(-56,140,1.3,9),(-108,156,1.7,9),(-160,150,1.5,11),(-178,160,1.8,9),(-150,176,2.2,9)):
    grave(x,b,k,t); grave(200-x+rr.randint(-4,4),b,k,t+rr.choice([-1,0,1]))
fox=["..........1..1..",".........11.11..",".........122221.",".........1222321",".........1222222","..11......122211",".1221.....4444..","12221....12444..","1222.....12224..","1222....122221..",".1222...122221..",".1222..1222221..","..122.12222221..","..12212222.221..","...1222222.221..","...1222222.221..","....122222.2221.","....1111111.1111"]
cm={"1":"BFC1B1","2":"83909B","3":"E54723","4":"D03A3A"}
def statue(x,b,flip,k=2):
    fr.r(x-9*k,b-5*k,18*k,5*k,"30344A"); fr.r(x-9*k,b-5*k,18*k,1,"83909B"); fr.r(x-10*k,b-2*k,20*k,2*k,"1C1D30"); fr.r(x-10*k,b-2*k,20*k,1,"4D5667")
    fr.r(x-4*k,b-4*k,8*k,1.5*k,"54232B")
    for j,row in enumerate(fox):
        row=row.ljust(16,".")[:16]
        if flip: row=row[::-1]
        for i,ch in enumerate(row):
            if ch in cm: fr.r(x-8*k+i*k,b-5*k-len(fox)*k+j*k,k,k,cm[ch])
statue(-30,178,True); statue(230,178,False)
# ---------- framing trees with red leaves
def tree(side):
    q=random.Random(21 if side<0 else 34)
    def X(x): return x if side<0 else 200-x
    def seg(x,y,x2,y2,w,w2):
        n=max(1,int(max(abs(y2-y),abs(x2-x))/2))
        for i in range(n+1):
            t=i/n; ww=w+(w2-w)*t; xx=x+(x2-x)*t; yy=y+(y2-y)*t
            fr.r(X(xx)-ww/2,yy,ww,3,"1A0D14"); 
            if ww>4: fr.r(X(xx)-ww/2 if side>0 else X(xx)+ww/2-2,yy,2,3,"4A2329")
    bx=-138
    seg(bx-2,212,bx+4,150,26,17); seg(bx+4,150,bx-4,96,17,13); seg(bx-4,96,bx+10,40,13,8)
    seg(bx,100,bx+44,52,9,4); seg(bx+44,52,bx+80,34,4,2); seg(bx-2,86,bx-34,40,8,4); seg(bx+10,40,bx+36,8,6,3); seg(bx+8,44,bx-12,2,6,3); seg(bx+20,79,bx+52,76,4,2)
    seg(bx-10,212,bx-34,222,12,6); seg(bx+8,212,bx+36,222,12,5)
    blobs=[]
    for x,y,r in((bx+46,46,17),(bx+100,26,9),(bx+40,8,20),(bx+66,8,14),(bx+8,4,22),(bx-28,34,20),(bx-24,6,22),(bx+14,26,17),(bx+56,74,9),(bx+88,12,10)):
        blobs.append((x,y,r))
    for col,dy,sc in(("3A0F1A",3,1.0),("701828",0,.92),("962428",-3,.72),("BC3A32",-5,.4)):
        for x,y,r in blobs:
            rr2=r*sc
            for yy in range(int(-rr2*.62),int(rr2*.62)+1,3):
                w=rr2*math.sqrt(max(0,1-(yy/(rr2*.64+.01))**2))
                w=w*q.uniform(.78,1.12)
                fr.r(X(x+q.uniform(-2,2))-w,y+dy+yy,2*w,3,col)
    for k in range(22):
        x,y,r=q.choice(blobs); fr.r(X(x+q.uniform(-r,r)*1.1),y+q.uniform(-r*.5,r*.9),q.choice([2,3]),2,q.choice(["701828","962428","BC3A32"]))
    for k in range(40): fr.r(X(bx+q.uniform(-50,110)),q.uniform(196,216),q.choice([2,3,4]),1,q.choice(["701828","A8282A","54232B"]))
tree(-1);tree(1)
# foreground grass + stones along the bottom
q=random.Random(5)
for x in range(X0,X1,5):
    e=abs(x-100)
    if e<118: continue
    h=q.randint(3,9)+min(8,(e-118)*.05); fr.r(x,216-h,5,60,"0A060B"); fr.r(x+q.randint(0,3),216-h-3,1,4,"0A060B"); 
    if q.random()<.3: fr.r(x,216-h,3,1,"391420")
# ---------- encode: painter's rectangles; a colour may run under any colour painted later
def encode(gr,free):
    vals=[int(v) for v in np.unique(gr[(gr>=0)&~free])]
    ext={}
    for v in vals:
        ys,xs=np.where((gr==v)&~free); ext[v]=(np.ptp(ys)+1)*(np.ptp(xs)+1)*.02+len(ys)
    order=sorted(vals,key=lambda v:-ext[v]); out=[]
    rank=np.full(gr.shape,-1,int)
    for i,v in enumerate(order): rank[gr==v]=i
    rank[free]=10**6
    for i,v in enumerate(order):
        ok=rank>=i; need=(rank==i)
        cs=lambda a:np.pad(np.cumsum(np.cumsum(a,0),1),((1,0),(1,0)))
        run=np.zeros(gr.shape,int); run[:,-1]=ok[:,-1]
        for x in range(W-2,-1,-1): run[:,x]=np.where(ok[:,x],run[:,x+1]+1,0)
        lef=np.zeros(gr.shape,int); lef[:,0]=ok[:,0]
        for x in range(1,W): lef[:,x]=np.where(ok[:,x],lef[:,x-1]+1,0)
        for y,x in zip(*np.where(need)):
            if not need[y,x]: continue
            best=(0,)
            # widest span through (y,x), growing downward
            l=lef[y,x]-1; r=run[y,x]; yy=y
            while yy<H and ok[yy,x]:
                l=min(l,lef[yy,x]-1); r=min(r,run[yy,x])
                n=need[y:yy+1,x-l:x+r].sum()
                if n>best[0]: best=(n,x-l,l+r,yy-y+1)
                yy+=1
            _,xa,w,h=best; sub=need[y:y+h,xa:xa+w]
            ys,xs=np.where(sub); xa2=xa+xs.min(); w=np.ptp(xs)+1; h=ys.max()+1
            need[y:y+h,xa2:xa2+w]=False
            out.append([int(xa2)-OX,int(y)-OY,int(w),int(h),v])
    return out
def flat(ns):
    g=np.full((H,W),-1,int)
    for n in ns: k=S[n].g>=0; g[k]=S[n].g[k]
    return g
if __name__=="__main__":
    F=flat(["ground","front"]); B=flat(["sky","moon","far","mid"])
    enc={"back":encode(B,F>=0),"front":encode(F,np.zeros_like(F,bool))}
    # prove the encoding: repaint and compare
    chk=np.full((H,W),-1,int)
    for k in("back","front"):
        for x,y,w,h,v in enc[k]: chk[y+OY:y+OY+h,x+OX:x+OX+w]=v
    want=np.where(F>=0,F,B); print("mismatch",(chk!=want).sum())
    print({n:len(v) for n,v in enc.items()},sum(map(len,enc.values())),"glow",len(glow),"pal",len(pal))
    img=np.zeros((H,W,3),np.uint8); rgb=np.array([[int(h[i:i+2],16) for i in(4,2,0)] for h in pal],np.uint8)
    for n in names:
        gmask=S[n].g>=0; img[gmask]=rgb[S[n].g[gmask]]
    # shrine silhouette stand-in
    im=img.copy()
    for a,b,x0,x1 in((8,16,45,51),(8,16,125,131),(13,30,62,114),(30,37,10,166),(37,45,30,146),(45,60,48,128),(60,90,46,130),(90,103,20,157)):
        im[OY+20+a:OY+20+b,OX+12+x0:OX+12+x1]=(74,52,48)
    f=im.astype(np.float32)
    big=cv2.resize(im[OY:OY+215],None,fx=4,fy=4,interpolation=cv2.INTER_NEAREST)
    ov=big.astype(np.float32)
    for x,y,r,col in glow:
        cc=np.array([int(col[i:i+2],16) for i in(4,2,0)],np.float32)
        for u,v in((1,.45),(.8,.8),(.45,1),(.5,.5)):
            a,b=(x+OX-r*u)*4,(y-r*v)*4; a2,b2=(x+OX+r*u)*4,(y+r*v)*4
            sl=ov[max(0,int(b)):max(0,int(b2)),max(0,int(a)):max(0,int(a2))]; sl+= (cc-sl)*.05
    big=ov.astype(np.uint8)
    cx=(OX+100)*4; hw=1032
    cv2.putText(big,"P  L  A  Y",(cx-85,618),0,1.1,(235,243,246),2); cv2.putText(big,"C  R  E  D  I  T  S",(cx-100,715),0,.7,(178,176,176),1)
    cv2.imwrite("prev.jpg",big[:,cx-hw:cx+hw],[1,90])
    json.dump({"pal":pal,"enc":enc,"glow":glow},open("scene.json","w"),separators=(",",":"))

    print("draw commands",CMDS[0])
