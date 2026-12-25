# Shop icons: drawn as flat shapes at 16x, brought down to 24 x 24 pixels by majority, dark outline, written as rectangles (same format as Shared.Aura.Icons)
import numpy as np, cv2, math, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
N,S=24,16
INK=(14,10,20)
def h(c): return tuple(int(c[i:i+2],16) for i in (0,2,4))
class I:
    def __init__(s): s.a=np.zeros((N*S,N*S,4),np.uint8)
    def poly(s,pts,c):
        m=np.zeros(s.a.shape[:2],np.uint8); cv2.fillPoly(m,[np.round(np.array(pts,float)*S).astype(np.int32)],255); s.a[m>0]=h(c)+(255,); return s
    def circ(s,x,y,r,c,ry=None,ang=0):
        m=np.zeros(s.a.shape[:2],np.uint8); cv2.ellipse(m,(int(x*S),int(y*S)),(int(r*S),int((ry or r)*S)),ang,0,360,255,-1); s.a[m>0]=h(c)+(255,); return s
    def rect(s,x,y,w,hh,c): return s.poly([(x,y),(x+w,y),(x+w,y+hh),(x,y+hh)],c)
    def line(s,pts,w,c):
        m=np.zeros(s.a.shape[:2],np.uint8); cv2.polylines(m,[np.round(np.array(pts,float)*S).astype(np.int32)],False,255,max(1,int(w*S)),cv2.LINE_8); s.a[m>0]=h(c)+(255,); return s
    def arc(s,x,y,r,a0,a1,w,c):
        m=np.zeros(s.a.shape[:2],np.uint8); cv2.ellipse(m,(int(x*S),int(y*S)),(int(r*S),int(r*S)),0,a0,a1,255,int(w*S)); s.a[m>0]=h(c)+(255,); return s
    def cut(s,pts):
        m=np.zeros(s.a.shape[:2],np.uint8); cv2.fillPoly(m,[np.round(np.array(pts,float)*S).astype(np.int32)],255); s.a[m>0]=0; return s
    def pix(s,x,y,rows,m):
        for j,r in enumerate(rows):
            for k,c in enumerate(r):
                if c in m: s.rect(x+k,y+j,1,1,m[c]) if m[c] else s.cut([(x+k,y+j),(x+k+1,y+j),(x+k+1,y+j+1),(x+k,y+j+1)])
        return s
    def px(s,ol=True):
        out=np.zeros((N,N,4),np.uint8)
        for y in range(N):
            for x in range(N):
                b=s.a[y*S:(y+1)*S,x*S:(x+1)*S].reshape(-1,4); k=(b.astype(np.int64)*np.array([1,256,65536,16777216])).sum(1); v,n=np.unique(k,return_counts=True); q=v[n.argmax()]
                out[y,x]=[q&255,(q>>8)&255,(q>>16)&255,(q>>24)&255]
        if ol:
            solid=out[...,3]>0; pad=np.pad(solid,1); near=pad[:-2,1:-1]|pad[2:,1:-1]|pad[1:-1,:-2]|pad[1:-1,2:]
            out[near&~solid]=INK+(255,)
        return out
G=("FFF0B0","FFC848","C87820","7A4210") # gold: light mid dark deep
def coin(i,x,y,r,ry=None):
    ry=ry or r; i.circ(x,y,r,G[2],ry); i.circ(x-r*.08,y-ry*.12,r*.86,G[1],ry*.84); i.circ(x-r*.05,y-ry*.1,r*.52,G[2],ry*.5); i.circ(x-r*.12,y-ry*.18,r*.4,G[1],ry*.38); i.rect(x-r*.62,y-ry*.62,r*.34,ry*.34,G[0]); return i
def skull(i,x,y,k=1,c=("FFF4E0","D8C4A8","948070")):
    i.circ(x,y,5.6*k,c[0],5.2*k); i.poly([(x-3.6*k,y+2*k),(x+3.6*k,y+2*k),(x+3*k,y+7*k),(x-3*k,y+7*k)],c[0]); i.poly([(x+1.5*k,y-5*k),(x+5.6*k,y-1*k),(x+4.4*k,y+3.6*k),(x+3*k,y+7*k),(x+1.6*k,y+7*k),(x+3*k,y+2*k)],c[1])
    i.circ(x-2.2*k,y+.6*k,1.5*k,"1A1018",1.7*k); i.circ(x+2.2*k,y+.6*k,1.5*k,"1A1018",1.7*k); i.rect(x-.5*k,y+2.6*k,1*k,1.3*k,"1A1018"); i.rect(x-1.5*k,y+5*k,.9*k,2*k,c[2]); i.rect(x+.6*k,y+5*k,.9*k,2*k,c[2]); return i
CL=["..gg..gg..",".glgg.lgg.",".gggg.ggg.","..ggdggg..",".....d....","..gggdgg..",".gggg.ggg.",".gggd.ggg.","..gg.d.g..",".....dd...","......d..."]
CS=[".gg.gg.","glgglgg","gggdggg",".gdddg.","gggdggg","gggdggg",".gg.dg.","....d.."]
def clover(i,x,y,k=1):
    r=CL if k>=1 else CS; m={"g":"3CD070","l":"C8FFC8","d":"14703C"}
    x0,y0=round(x-len(r[0])/2),round(y-len(r)/2)
    # a dark gap round it so the leaves read
    for j,row in enumerate(r):
        for q,c in enumerate(row):
            if c in m: i.rect(x0+q-1,y0+j,3,1,"0E0A14"); i.rect(x0+q,y0+j-1,1,3,"0E0A14")
    return i.pix(x0,y0,r,m)
def crown(i,x,y,k=1,red="E03048"):
    i.poly([(x-8*k,y-3*k),(x-4.2*k,y+1*k),(x,y-6*k),(x+4.2*k,y+1*k),(x+8*k,y-3*k),(x+6.4*k,y+6*k),(x-6.4*k,y+6*k)],G[1]); i.poly([(x+1*k,y-4*k),(x+4.2*k,y+1*k),(x+8*k,y-3*k),(x+6.4*k,y+6*k),(x+3*k,y+6*k)],G[2])
    i.rect(x-6.4*k,y+4*k,12.8*k,2.4*k,G[2]); i.rect(x-6*k,y+4*k,5*k,1*k,G[0]); i.circ(x,y-6*k,1.5*k,red); i.circ(x-8*k,y-3*k,1.2*k,G[0]); i.circ(x+8*k,y-3*k,1.2*k,G[0]); i.circ(x,y+2*k,1.5*k,red); return i
def flame(i,x,y,k=1,c=("FFF6C0","FFC040","FF7020","C02820")):
    i.poly([(x-6*k,y+4*k),(x-5.4*k,y-1*k),(x-3*k,y+1*k),(x-3.4*k,y-5*k),(x+.6*k,y-10*k),(x+1*k,y-4.6*k),(x+3.6*k,y-6.6*k),(x+3.6*k,y-1*k),(x+6*k,y-1.6*k),(x+5.6*k,y+5*k),(x+2.6*k,y+8.6*k),(x-2.8*k,y+8.6*k)],c[3])
    i.poly([(x-4.4*k,y+4.4*k),(x-2.4*k,y+1.6*k),(x-1.6*k,y-3.4*k),(x+.6*k,y-6.6*k),(x+1.2*k,y-1.6*k),(x+3.2*k,y-2.6*k),(x+4.2*k,y+3.6*k),(x+1.8*k,y+7.6*k),(x-2*k,y+7.6*k)],c[2])
    i.poly([(x-2.6*k,y+5*k),(x-.6*k,y+.4*k),(x+.6*k,y-1.8*k),(x+1.4*k,y+1.4*k),(x+2.8*k,y+4.4*k),(x+1*k,y+7.4*k),(x-1.4*k,y+7.4*k)],c[1]); i.circ(x+.2*k,y+5.4*k,1.3*k,c[0],1.9*k); return i
def bolt(i,x,y,k=1,c=("FFFFFF","A8D0FF","4868E8")):
    P=[(x+2.4*k,y-10*k),(x-5*k,y+1.4*k),(x-.8*k,y+1.4*k),(x-3*k,y+10*k),(x+5.4*k,y-2.4*k),(x+1*k,y-2.4*k),(x+4.6*k,y-10*k)]
    i.poly(P,c[2]); i.poly([(px-.6*k if n in(1,2,3) else px-1.2*k,py) for n,(px,py) in enumerate(P)],c[1]); i.line([(x+1.8*k,y-8.6*k),(x-2.6*k,y-.4*k)],1.1*k,c[0]); return i
def tali(i,x,y,k=1):
    i.poly([(x-4*k,y-9*k),(x+4*k,y-9*k),(x+4*k,y+9*k),(x-4*k,y+9*k)],"F8F0DC"); i.rect(x+2.4*k,y-9*k,1.6*k,18*k,"D4C4A4"); i.rect(x-2.6*k,y-7.6*k,5*k,1*k,"D02838"); i.line([(x-.2*k,y-6*k),(x-.2*k,y+5*k)],1.1*k,"D02838"); i.line([(x-2.4*k,y-3.6*k),(x+2*k,y-3.6*k)],1*k,"D02838"); i.line([(x-2*k,y-.4*k),(x+1.6*k,y-.4*k)],1*k,"D02838"); i.line([(x-2.4*k,y+2.6*k),(x+2*k,y+2.6*k)],1*k,"D02838"); i.circ(x-.2*k,y+6.2*k,1.3*k,"D02838"); return i
A={}
def new(n): A[n]=I(); return A[n]
i=new("License"); i.rect(2,5,20,14,G[2]); i.rect(2,5,19,13,G[1]); i.rect(3.5,6.5,16,10,"2A1830"); i.rect(5,8,5,7,"6A3A80"); i.circ(7.5,10.4,1.6,"FFD8B0"); i.poly([(5,15),(5.6,12.6),(9.4,12.6),(10,15)],"E03048"); i.rect(11.5,8.4,6.4,1.3,G[1]); i.rect(11.5,11,4,1.1,"9878A8"); i.circ(17,15.4,3.3,"D02838"); i.circ(17,15.4,1.8,"FF7078"); i.rect(2,5,6,1.2,G[0])
i=new("LuckSpins")
for q,c in enumerate(("FF3C82","18B8E8","FFC848","7040E0")):
    a=q*90-45; i.poly([(12,12)]+[(12+10.4*math.cos(math.radians(a+t)),12+10.4*math.sin(math.radians(a+t))) for t in range(0,91,10)],c)
i.circ(12,12,6.6,"1A1024"); clover(i,12,12.5,1.15); i.poly([(10,0.4),(14,0.4),(12,4.2)],"FFFFFF")
i=new("LuckCrates"); i.rect(3,12,18,9,"6A3A28"); i.rect(3,12,18,3,"A86838"); i.rect(3,15,18,1,"3A1E18"); i.rect(6,12,2,9,G[2]); i.rect(16,12,2,9,G[2]); i.rect(10.4,13.6,3.2,4,G[1]); i.rect(11.4,15,1.2,1.4,"3A1E18"); i.rect(3,12,18,1,"D89858"); i.poly([(3,12),(21,12),(19,9),(5,9)],"FFE890"); clover(i,12,5.5,1.1)
i=new("Finishers"); skull(i,12,10.4,1.25); i.poly([(1,21),(3,22.6),(23,3.4),(21.4,1.2)],"D01838"); i.poly([(3.4,20),(4.2,20.8),(21.6,3.6),(20.8,2.8)],"FFFFFF")
i=new("Candidate"); i.poly([(3,19),(21,19),(22,22),(2,22)],"8A1428"); i.rect(3,18,18,2,"D02840"); crown(i,12,11,1.12); 
i=new("Tribute"); i.rect(2.5,4,16,16.5,"F4ECE0"); i.rect(2.5,4,16,4.6,"D83048"); i.rect(5,2.4,1.8,3.6,"B8A8C0"); i.rect(14,2.4,1.8,3.6,"B8A8C0")
for a in range(3):
    for b in range(4): i.rect(4.4+b*3.4,10+a*3.1,2,1.8,"B8A8B8" if (a,b)!=(1,1) else "D83048")
coin(i,17.4,17.2,5.6)
i=new("Emotes"); i.poly([(3,4),(12,5.6),(21,4),(20.4,13),(16,19.6),(12,21.6),(8,19.6),(3.6,13)],"F8F0E4"); i.poly([(12,5.6),(21,4),(20.4,13),(16,19.6),(12,21.6)],"E04048"); i.poly([(5.6,9),(10,8.4),(10,11.6),(7,12)],"1A1018"); i.poly([(18.4,9),(14,8.4),(14,11.6),(17,12)],"1A1018"); i.poly([(6.4,14),(12,16),(17.6,14),(15,18),(12,19),(9,18)],"1A1018"); i.rect(5,5.4,4,1,"FFFFFF")
i=new("Names"); 
for y,c in ((3,"FFF0B0"),(6,"FFB040"),(9,"FF5068"),(12,"C050F0"),(15,"5880FF")):
    i.poly([(4,y),(8,y),(8,y+3),(4,y+3)],c); i.poly([(16,y),(20,y),(20,y+3),(16,y+3)],c); t=(y-3)/15; x0=8+t*8; i.poly([(max(8,x0-1.2),y),(min(16,x0+3.4),y),(min(16,x0+5),y+3),(max(8,x0+.4),y+3)],c)
i.rect(2.6,20,18.8,1.8,"F8F0F8")
i=new("Cards"); i.poly([(9,3),(21,5.6),(17.4,20.6),(5.6,18)],"7A1830"); i.poly([(10,4.4),(19.6,6.4),(16.6,19),(7,17)],"C02848"); i.poly([(2.4,5),(14.6,3),(16.8,19.4),(4.6,21.4)],"F4ECF4"); i.poly([(4.2,6.6),(13.4,5),(15,17.8),(6,19.4)],"241828"); i.circ(9.6,12.2,3.4,"F4ECF4",2.1); i.circ(9.6,12.2,1.5,"D02848")
i=new("Vault"); i.rect(2,3,20,18,"4A2E78"); i.rect(2,3,20,2,"8858D0"); i.rect(3.6,5.6,16.8,14,"1C1230")
for (x,y),c in zip(((8,9.4),(16,9.4),(8,15.8),(16,15.8)),(("FF5078","FFD0DC","A02048"),("30C8F0","E0FAFF","1870A8"),("60D868","E0FFE0","208848"),("FFC848","FFF6D0","B07018"))):
    i.poly([(x-3,y),(x,y-3),(x+3,y),(x,y+3)],c[2]); i.poly([(x-3,y),(x,y-3),(x+3,y)],c[0]); i.rect(x-1.4,y-1.4,1.4,1.2,c[1])
i=new("AutoRoll"); i.arc(12,12,8.6,200,350,3,"FF5A96"); i.arc(12,12,8.6,20,170,3,"FFB450"); i.poly([(17,8.4),(23.4,8.4),(20.6,13)],"FF5A96"); i.poly([(7,15.6),(.6,15.6),(3.4,11)],"FFB450"); i.poly([(12+ (4.6 if q%2==0 else 2)*math.sin(q*math.pi/5),12-(4.6 if q%2==0 else 2)*math.cos(q*math.pi/5)) for q in range(10)],"FFF4C0")
i=new("Forge"); i.rect(3,17,18,4.4,"8A7890"); i.rect(3,17,18,1.4,"D8C8E0"); i.line([(8,15),(17.6,5.4)],2.4,"8A4A28"); i.poly([(13,1.8),(21.8,10.4),(18.8,13.2),(10,4.6)],"5A5068"); i.poly([(13,1.8),(21.8,10.4),(20.6,11.4),(11.8,3)],"B8A8C8"); i.poly([(5,15.6),(3,10.6),(6.6,13),(7,8.6),(9,13.4),(12,12),(10.6,15.8)],"FFB040"); i.poly([(6,15.6),(5.6,13),(8,14.4),(9.6,14),(9,15.8)],"FFF4C0")
# ---- cash, six sizes
i=new("Cash1"); coin(i,9,14.6,5.4); coin(i,15.6,10.4,5.2)
i=new("Cash2")
def stack(i,x,y0,n,w=8):
    for q in range(n):
        y=y0-q*3; i.rect(x,y,w,3,G[1]); i.rect(x,y+2,w,1,G[3]); i.rect(x+w-2,y,2,2,G[2]); i.rect(x+1,y,2,1,G[0])
    y=y0-(n-1)*3-2; i.rect(x+1,y,w-2,2,G[0]); i.rect(x+2,y+1,w-4,1,G[1])
stack(i,3,19,3); stack(i,13,19,5)
i=new("Cash3"); i.poly([(8.6,3),(15.4,3),(14,7.4),(20,12),(20.6,18),(17,21.6),(7,21.6),(3.4,18),(4,12),(10,7.4)],"A06038"); i.poly([(14,7.4),(20,12),(20.6,18),(17,21.6),(13,21.6),(16.6,16),(14.6,10)],"74402A"); i.rect(9,7,6,1.8,"D83048"); i.poly([(5.6,12.6),(8,10),(8.6,11.4),(6.6,14)],"D89868"); coin(i,12,15.4,4)
i=new("Cash4"); i.rect(2.6,12,18.8,9.4,"7A3E24"); i.rect(2.6,12,18.8,1.4,"B86838"); i.poly([(2.6,8),(5,3),(19,3),(21.4,8),(21.4,10),(2.6,10)],"A85A30"); i.poly([(5,3),(19,3),(20,5),(4,5)],"D88848"); i.rect(6,3,2,18.4,G[2]); i.rect(16,3,2,18.4,G[2]); 
for x,y in((5,11),(8.6,10),(12.4,9.6),(16,10.2),(19.2,11)): coin(i,x,y,2.6)
i.rect(10.2,12.6,3.6,4.4,G[1]); i.rect(11.4,14,1.2,1.8,"3A1E18")
i=new("Cash5"); i.poly([(1.6,21.6),(5,15.4),(9,12.4),(15,12.4),(19,15.4),(22.4,21.6)],G[2])
i.poly([(3,20.6),(6,15.6),(9.4,13.4),(14.6,13.4),(17.6,15.6),(20,20.6)],G[1])
for x,y in((5,19.4),(8.6,16.6),(12.2,19.4),(15.8,16.8),(19,19.6),(12,15)): i.rect(x-1,y,3,1,G[3]); i.rect(x-1,y-1,2,1,G[0])
crown(i,12,8.4,.86)
i=new("Cash6"); i.poly([(1,22),(3.4,16),(8,12.6),(16,12.6),(20.6,16),(23,22)],G[2])
i.poly([(2.4,21),(4.6,16.4),(8.6,13.6),(15.4,13.6),(19.4,16.4),(21.4,21)],G[1])
for x,y in((4.6,19.8),(6.8,17),(9,20.2),(13.6,20),(17.6,17.2),(18.8,20)): i.rect(x-1,y,3,1,G[3]); i.rect(x-1,y-1,2,1,G[0])
i.poly([(5.4,6.6),(2.6,1.4),(8.4,4.4)],"3A2430"); i.poly([(18.6,6.6),(21.4,1.4),(15.6,4.4)],"3A2430"); skull(i,12,8.6,1.12,("FFE890","F0B038","A86018")); i.circ(9.5,9.3,1.2,"F02038"); i.circ(14.5,9.3,1.2,"F02038")
# ---- card motifs and items
i=new("Brush"); i.poly([(1.6,15),(5,9),(11,6.4),(18,7),(22.6,4),(20,10),(14.4,12.4),(8.6,13),(5,17.6)],"F0E8F0"); i.poly([(5,17.6),(8.6,13),(14.4,12.4),(20,10),(17.4,14),(10,16)],"9888A0"); i.rect(15,15.6,6,6,"D02838"); i.rect(16.6,17.2,2.8,2.8,"FFB0B0")
i=new("Flame"); flame(i,12,12.6,1.15)
i=new("Wave"); i.poly([(1,21.6),(1,13),(4,7),(9.6,3),(16,3.4),(20,7.4),(17,7),(14,8.6),(13.6,12),(16,15),(20,16.4),(23,16),(23,21.6)],"2878D8"); i.poly([(3,21),(3.4,13.6),(6,8.6),(10.4,5.6),(14,5.6),(11,8.6),(10.6,13),(13.4,17.4),(18,19),(23,19),(23,21.6),(3,21.6)],"58B8F8"); i.poly([(9.6,3),(16,3.4),(20,7.4),(17.4,6.4),(13,5),(8,5.4),(4.6,9)],"F4FCFF"); i.circ(20.4,11,1.1,"F4FCFF"); i.circ(18.4,13,.8,"F4FCFF")
i=new("Bolt"); bolt(i,12,12,1.05)
i=new("Lily")
for a in(-70,-35,0,35,70): 
    r=math.radians(a); e=(12+10*math.sin(r),13-10*math.cos(r)); m=(12+6*math.sin(r+.35),13-6*math.cos(r+.35)); n=(12+6*math.sin(r-.35),13-6*math.cos(r-.35)); i.poly([(12,13.6),m,e,n],"E02848"); i.line([(12,13),(12+7.6*math.sin(r),13-7.6*math.cos(r))],.9,"FF8898")
i.line([(12,13),(11.4,22.4)],1.5,"2A7A48"); i.poly([(11.6,18),(16.6,15.6),(14.6,19.4)],"3CA860"); i.circ(12,13,1.7,"FFD060")
i=new("Skull"); skull(i,12,10.6,1.35)
i=new("Crown"); crown(i,12,12,1.2)
i=new("Talisman"); tali(i,12,12,1.1)
i=new("Seal"); i.circ(12,12,9.4,"C02838"); i.circ(12,12,7.6,"F4E8DC"); i.circ(12,12,6.2,"C02838"); i.rect(8.6,8.4,6.8,1.5,"F4E8DC"); i.rect(11.2,8.4,1.6,7.6,"F4E8DC"); i.rect(8.6,14.6,6.8,1.5,"F4E8DC")
i=new("Throne"); i.poly([(5,2),(19,2),(20,14),(4,14)],"4A1420"); i.poly([(6.6,4),(17.4,4),(18,13),(6,13)],"A82838"); i.rect(3,13,18,3.4,"702030"); i.rect(3,13,18,1.2,"D84858"); i.rect(3.4,16.4,3,5.2,"4A1420"); i.rect(17.6,16.4,3,5.2,"4A1420"); skull(i,5,11,.44); skull(i,19,11,.44); skull(i,12,3.6,.5)
i=new("Dog"); i.poly([(4,9),(3.4,1.6),(9,6),(15,6),(20.6,1.6),(20,9),(19,14),(15.6,17),(14.6,21.4),(9.4,21.4),(8.4,17),(5,14)],"2C2038"); i.poly([(15,6),(20.6,1.6),(20,9),(19,14),(15.6,17),(14.6,21.4),(12,21.4),(12,8)],"1C1426"); i.poly([(5.4,4.6),(7.4,6.6),(5.6,8.6)],"8A5AB8"); i.poly([(6.4,10.4),(10.4,11.6),(9.6,13.2),(7,12.6)],"F0D8FF"); i.poly([(17.6,10.4),(13.6,11.6),(14.4,13.2),(17,12.6)],"F0D8FF"); i.poly([(10.2,18),(13.8,18),(12,20.4)],"C070E0")
i=new("Watch"); i.rect(9,1.4,6,5,"704028"); i.rect(9,17.6,6,5,"704028"); i.circ(12,12,7.4,G[2]); i.circ(12,12,6.4,G[1]); i.circ(12,12,5.2,"FFF8E8"); i.line([(12,12),(12,8.2)],1.1,"2A1830"); i.line([(12,12),(15,13.4)],1.1,"D02838"); i.rect(19,11,1.6,2.2,G[2])
i=new("Laugh"); i.circ(12,12,9.6,"F04858"); i.circ(11.4,11,8.4,"FF7070"); i.poly([(5,9.4),(9.6,6.8),(9.4,9.6)],"2A1018"); i.poly([(19,9.4),(14.4,6.8),(14.6,9.6)],"2A1018"); i.poly([(5.6,12),(18.4,12),(16.6,17.4),(12,19.6),(7.4,17.4)],"2A1018"); i.poly([(6.4,12),(17.6,12),(17,13.8),(7,13.8)],"FFF8F0"); i.circ(12,17.6,2.4,"F04858",1.3)
i=new("Hand"); i.poly([(6,22),(5.6,14),(3.6,10.6),(5.6,9),(8,12),(8,3.4),(10.6,3.4),(11,9.6),(11.6,2),(14.2,2),(14,9.8),(15.6,8.6),(18,9),(18.6,16),(16.4,22)],"FFD0A0"); i.poly([(14,9.8),(15.6,8.6),(18,9),(18.6,16),(16.4,22),(13,22),(15.4,16)],"D8946C"); i.line([(20.4,3.4),(22.4,6),(20.6,8.4)],1.2,"FF9850"); i.line([(3.4,2.6),(1.6,5),(3,7.2)],1.2,"FF9850")
i=new("Lotus"); i.circ(12,6,3,"FFD8B0"); i.poly([(7.4,16),(9,9.6),(15,9.6),(16.6,16)],"4868D8"); i.poly([(2.4,18.6),(8,14),(12,16.6),(16,14),(21.6,18.6),(16,20),(12,18.8),(8,20)],"88B8FF"); i.rect(5,21.4,3,1.4,"B0A8C0"); i.rect(10.6,22,3,1.2,"B0A8C0"); i.rect(16,21.4,3,1.4,"B0A8C0"); i.rect(9.2,3,5.6,1.6,"2A1830")
i=new("Crossed"); i.circ(12,6,3.4,"FFD8B0"); i.rect(8.6,2.4,6.8,2.2,"2A1830"); i.rect(9.6,6.4,1.8,.9,"2A1830"); i.rect(12.8,6.4,1.8,.9,"2A1830"); i.poly([(4,13),(7.4,10),(16.6,10),(20,13),(19,22),(5,22)],"5A5070"); i.poly([(3.6,14.4),(17,17.6),(16.4,20),(4,17.4)],"8A80A0"); i.poly([(20.4,14.4),(7,16),(7.6,18.6),(20,17.4)],"B0A4C4")
i=new("Bow"); i.poly([(9,21.8),(9.4,14),(14.6,14),(15,21.8),(12.6,21.8),(12,16.6),(11.4,21.8)],"3A3050"); i.poly([(13.6,15),(13.8,10),(8,6.4),(4,8.6),(5,11.6)],"58A878"); i.poly([(13.8,10),(8,6.4),(6,7.4),(12,12.6)],"90E0A8"); i.circ(4.6,11.4,2.9,"FFD8B0"); i.poly([(1.8,11),(4,8.4),(7,9.4),(5,11.4)],"2A1830")
i=new("Spark"); i.poly([(12+(11.4 if q%2==0 else 5.4)*math.sin(q*math.pi/7),12-(11.4 if q%2==0 else 5.4)*math.cos(q*math.pi/7)) for q in range(14)],"E01838"); i.circ(12,12,5.4,"181018"); i.line([(8.6,17),(12.4,12.6),(11,11),(15.8,6.6)],1.7,"FFFFFF")
i=new("Pyre"); i.poly([(6,21.6),(7,13),(5,8),(8.4,9.6),(9,2.6),(12.4,6.4),(14.6,1.2),(15.6,8.4),(19,6.6),(17,13),(18,21.6)],"C02820"); i.poly([(7.6,21.6),(8.8,13),(8.6,10),(10.6,11),(11.4,6.4),(13.6,8.6),(14.4,6),(14.6,11),(16.4,10.6),(15.4,14),(16.4,21.6)],"FF7820"); i.poly([(9.4,21.6),(10.6,14),(12.4,10),(13.6,14),(14.6,21.6)],"FFC848"); i.rect(11,16,2.2,5.6,"FFF6C8"); i.rect(3,20.6,18,1.6,"5A1418")
i=new("Bloom"); i.line([(3,22),(8,15),(13,11),(20,3.4)],2,"6A3A48"); i.line([(9.6,13.6),(5,8)],1.4,"6A3A48"); i.line([(13,11),(18.6,13)],1.4,"6A3A48")
for x,y,r in((4.4,6.6,3),(9.6,8.6,2.4),(13.4,5.6,2.8),(19.4,4,3),(19.6,13.4,2.8),(12.4,14.6,2.2)):
    for a in range(5): i.circ(x+r*.55*math.sin(a*1.257),y-r*.55*math.cos(a*1.257),r*.52,"FF98C0")
    i.circ(x,y,r*.32,"FFF0C0")
i=new("Soul"); i.poly([(12,1.4),(17.4,4),(19.6,10),(18,15.4),(20,21.8),(15,18.8),(12,22.4),(9,18.8),(4,21.8),(6,15.4),(4.4,10),(6.6,4)],"38B8B0"); i.poly([(11.4,2.6),(15.6,5),(17,10),(15,15),(12,18.6),(8.4,15),(6.4,10),(8,5)],"A0F8E8"); i.circ(9.4,10,1.5,"0E2A30",2); i.circ(14.4,10,1.5,"0E2A30",2); i.circ(12,14.6,1.3,"0E2A30",1.6)
i=new("Shrine"); i.poly([(1.4,5),(5,3.4),(19,3.4),(22.6,5),(21.4,7.4),(2.6,7.4)],"C82838"); i.rect(3,4,18,1.2,"FF6868"); i.rect(4,9.4,16,2,"A01828"); i.rect(5.4,7.4,2.8,14.4,"C82838"); i.rect(15.8,7.4,2.8,14.4,"8A1424"); i.rect(10.6,7.4,2.8,2,"1A1018"); skull(i,12,15,.62)
i=new("Rain")
for x,y,l in((4,3,8),(9,1.4,11),(14.4,4,9),(19.4,1.6,10),(7,13,7),(13,14.6,6.6),(18.6,13.4,7)): i.poly([(x+.4,y),(x+1.8,y+.6),(x-l*.34+.6,y+l),(x-l*.34,y+l)],"E02850"); i.line([(x+.8,y+1.4),(x-l*.2+.8,y+l*.66)],.55,"FFD0D8")
# ---- small signs
i=new("Coin"); coin(i,12,12,10)
i=new("Lock"); i.arc(12,9,5,180,360,2.4,"B0A4C0"); i.rect(5.8,9,2.4,3,"B0A4C0"); i.rect(15.8,9,2.4,3,"B0A4C0"); i.rect(4,11,16,10.6,"7A6C90"); i.rect(4,11,16,2,"B0A4C0"); i.circ(12,15.6,1.9,"1A1024"); i.rect(11.2,16,1.6,3.4,"1A1024")
i=new("Check"); i.poly([(3,12.6),(6,9.4),(10,13.6),(18.4,4),(21.4,7),(10,19.8)],"40D68C"); i.poly([(6,9.4),(10,13.6),(18.4,4),(19.6,5.2),(10,16)],"B0FFD0")
i=new("Ticket"); i.poly([(2,8),(22,8),(22,11),(20.4,12.4),(22,14),(22,17),(2,17),(2,14),(3.6,12.4),(2,11)],"4890F0"); i.rect(3,8,18,1.4,"A0D0FF"); i.poly([(12+(3.6 if q%2==0 else 1.6)*math.sin(q*math.pi/5),12.6-(3.6 if q%2==0 else 1.6)*math.cos(q*math.pi/5)) for q in range(10)],"FFFFFF")
i=new("Lucky"); i.poly([(2,8),(22,8),(22,11),(20.4,12.4),(22,14),(22,17),(2,17),(2,14),(3.6,12.4),(2,11)],G[1]); i.rect(3,8,18,1.4,G[0]); i.rect(3,15.8,18,1.2,G[2]); clover(i,12,12.4,.86)
i=new("Crate"); i.rect(3,9,18,12,"6A3A28"); i.rect(2.4,6,19.2,5,"A86838"); i.rect(2.4,6,19.2,1.2,"D89858"); i.rect(5.6,6,2,15,G[2]); i.rect(16.4,6,2,15,G[2]); i.rect(10,9.4,4,4.6,G[1]); i.rect(11.4,11,1.2,1.6,"3A1E18")
# ------------------------------------------------------------ rectangles
i=new("Slot"); i.rect(1,4,7,16,"40D68C"); i.rect(1,4,7,2,"A0FFD0"); i.rect(2.4,7.4,4.2,9.4,"124030"); i.rect(8.6,4,7,16,"FFC848"); i.rect(8.6,4,7,2,"FFF0B0"); i.rect(10,7.4,4.2,9.4,"5A3810"); i.rect(16.2,4,7,16,"A860FF"); i.rect(16.2,4,7,2,"E0C0FF"); i.rect(17.6,7.4,4.2,9.4,"2A1048"); i.rect(18.8,9,1.9,6,"FFFFFF"); i.rect(16.8,11,5.9,1.9,"FFFFFF")
# 2026-12-24, 23:48: the fourth style slot is a pass of its own, so it has a picture of its own: three slots with something in them, one with a plus
i=new("Slot4")
for q,(X,Y,c,l,d) in enumerate([(1,1,"40D68C","A0FFD0","124030"),(12,1,"FFC848","FFF0B0","5A3810"),(1,12,"50A0FF","B8DCFF","102C5A"),(12,12,"FF5AA8","FFC0E0","4A0C30")]):
    i.rect(X,Y,9.9,9.9,c); i.rect(X,Y,9.9,.9,l)
    if q<3: i.rect(X+2,Y+3,5.9,4.9,d)
    else: i.rect(X+1,Y+1,7.9,7.9,d)
i.rect(16,14,1.9,5.9,"FFFFFF"); i.rect(14,16,5.9,1.9,"FFFFFF")
D="0123456789abcdefghijklmnopqrstuvwxyz"
# 2026-12-24 (master overhaul): skip pass, Robux slot, free slot, AFK world
i=new("Skip"); i.poly([(2,4),(11,12),(2,20)],"FF5A96"); i.poly([(2,4),(11,12),(2,12)],"FF9AC0"); i.poly([(10,4),(19,12),(10,20)],"FFB450"); i.poly([(10,4),(19,12),(10,12)],"FFE0A0"); i.rect(19,4,3,16,"FFF4C0"); i.rect(21,4,1,16,"E0B060")
i=new("Gem"); i.poly([(12,1.4),(21.4,6.8),(21.4,17.2),(12,22.6),(2.6,17.2),(2.6,6.8)],"8A3CF0"); i.poly([(12,1.4),(21.4,6.8),(12,12),(2.6,6.8)],"C890FF"); i.poly([(2.6,6.8),(12,12),(12,22.6),(2.6,17.2)],"A860FF"); i.poly([(12,5.4),(17.6,8.6),(17.6,15.4),(12,18.6),(6.4,15.4),(6.4,8.6)],"2A1048"); i.poly([(12,7.2),(16,9.6),(16,14.4),(12,16.8),(8,14.4),(8,9.6)],"E8C8FF"); i.rect(10,10,4,4,"FFFFFF")
i=new("Gift"); i.rect(3,10,18,11,"2A9A68"); i.rect(3,10,18,2,"1C6A48"); i.rect(2,6.6,20,4,"40D68C"); i.rect(2,6.6,20,1.2,"A0FFD0"); i.rect(10,6.6,4,14.4,"FFE8A0"); i.rect(12.6,6.6,1.4,14.4,"E0A848"); i.poly([(12,7),(5.4,5.6),(6,1.8),(9.4,1.8)],"FFC848"); i.poly([(12,7),(18.6,5.6),(18,1.8),(14.6,1.8)],"E89830"); i.rect(10.6,4.4,2.8,2.8,"FFF0B0")
i=new("Rest"); i.circ(10.6,12,9.4,"F8E8A8"); i.circ(9.8,11.2,8,"FFF8D8"); i.cut([(15.0+7.6*math.cos(q*math.pi/16),9.0+7.6*math.sin(q*math.pi/16)) for q in range(32)]); i.pix(14.6,3,["aaaa","..a.",".a..","aaaa"],{"a":"70C8FF",".":None} if False else {"a":"70C8FF"}); i.pix(19.4,8.4,["aaa",".a.","aaa"],{"a":"A8E0FF"})
def rects(p):
    pal=[]; g=-np.ones((N,N),int)
    for y in range(N):
        for x in range(N):
            if p[y,x,3]:
                c="%02X%02X%02X"%tuple(p[y,x,:3]); 
                if c not in pal: pal.append(c)
                g[y,x]=pal.index(c)
    out=[]; used=np.zeros((N,N),bool)
    for y in range(N):
        for x in range(N):
            if g[y,x]<0 or used[y,x]: continue
            best=None; w=N
            for hh in range(1,N-y+1):
                row=0
                while x+row<N and row<w and g[y+hh-1,x+row]==g[y,x] and not used[y+hh-1,x+row]: row+=1
                if row==0: break
                w=min(w,row)
                if best is None or w*hh>best[0]*best[1]: best=(w,hh)
            used[y:y+best[1],x:x+best[0]]=True; out.append(D[x]+D[y]+D[best[0]]+D[best[1]]+D[g[y,x]])
    return "".join(pal),"".join(out),len(out)
if __name__=="__main__":
    lines=[]; tot=0; tiles=[]
    for n,ic in A.items():
        p=ic.px(); a,b,k=rects(p); assert len(a)//6<=36; tot+=k; lines.append('\t%s = { "%s", "%s" },'%(n,a,b))
        t=np.full((N+4,N+4,3),(26,18,34),np.uint8); m=p[...,3]>0; t[2:-2,2:-2][m]=p[...,:3][m]; t=cv2.resize(t,None,fx=6,fy=6,interpolation=cv2.INTER_NEAREST); cv2.putText(t,n,(4,162),cv2.FONT_HERSHEY_SIMPLEX,.42,(230,220,240),1); tiles.append(t)
    while len(tiles)%9: tiles.append(np.full_like(tiles[0],20))
    sheet=np.vstack([np.hstack(tiles[r:r+9]) for r in range(0,len(tiles),9)]); cv2.imwrite(os.path.join(HERE,"icons.png"),sheet[...,::-1])
    open(os.path.join(HERE,"icons.lua"),"w").write("\n".join(lines)); print(len(A),"icons",tot,"rects",sum(map(len,lines)),"chars")
