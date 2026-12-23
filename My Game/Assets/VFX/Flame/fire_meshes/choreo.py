"""the whole formation as it will run in game. every transform here is ported 1:1 to Luau"""
from previs import *
from strand import parts_of, C, TAU
import a_hand,a_arrow,a_rest,a_whip,a_burst3,a_wcs,math,cv2
fr=F.build(); LH=[np.array(F.hands(p)[0]) for p in fr]; RH=[np.array(F.hands(p)[1]) for p in fr]
cache={}
def fl(key,fn):
    if key not in cache: cache[key]=fn()
    return cache[key]
def yup(up,ref=(1,0,0)):
    y=np.array(up,float); y/=np.linalg.norm(y); x=np.array(ref,float); x=x-y*x.dot(y); x/=np.linalg.norm(x); return np.stack([x,y,np.cross(x,y)],1)
def rotm(parts): # +x forward -> -z forward (same as export)
    return [(np.stack([p[:,2],p[:,1],-p[:,0]],-1),f,c,v) for p,f,c,v in parts]
def roll(R,a):
    c,s=math.cos(a),math.sin(a); return np.array(R)@np.array([[c,-s,0],[s,c,0],[0,0,1]])
I=lambda f,xs,ys:float(np.interp(f,xs,ys))
def scene(f):
    i=int(round(f)); t=f/60; L,R=LH[i],RH[i]; v=(LH[min(i+1,159)]-LH[max(i-1,0)])/2*60; out=[]
    k=I(f,[5,14,19.5,20,22,26,35,45,53,66,73,76,79],[0,.30,.38,.60,.98,.80,.74,.66,.46,.42,.70,.9,0])
    if k>.03:
        up=np.array([0,1,0])-v*.045; Rm=yup(up); fi=int(t*14)%8; out+=put(fl(("h",fi),lambda:parts_of(a_hand.hand(fi/8))),L-Rm[:,1]*.45*k,Rm,k)
    if 20<=f<40: 
        fi=int((f-20)/60*24)
        if fi<8: out+=put(fl(("b",fi),lambda:parts_of(a_burst3.burst((.04,.11,.19,.29,.41,.55,.70,.85)[fi]))),L,np.eye(3),2.7)
    if 20<=f<62:
        n=[j for j,q in enumerate(a_whip.FR) if q<=f+1.6]; j=n[-1] if n else 0; out+=fl(("w",j),lambda:parts_of(a_whip.whip(a_whip.FR[j])))
    if 50<=f<76: 
        a=R-L; d=np.linalg.norm(a); kk=I(f,[50,54,62,70,76],[.3,1.25,1.15,1.05,.4]); fi=int(t*14)%6; out+=put(fl(("r",fi),lambda:parts_of(a_rest.braid(fi/6))),L-a/d*.12,yup(a),(kk,(d+.15)/2.6,kk))
    if 70<=f<78: 
        a=L-R; d=np.linalg.norm(a); fi=int(t*14)%6; out+=put(rotm(fl(("s",fi),lambda:parts_of(a_rest.stream(fi/6)))),L,axes(a),(.20,.20,d*1.1/11))
    if 75<=f<95:
        fi=int((f-75)/60*24)
        if fi<8: out+=put(fl(("b",fi),lambda:parts_of(a_burst3.burst((.04,.11,.19,.29,.41,.55,.70,.85)[fi]))),L+np.array([0,0,-.8]),yup((0,.75,-.65)),2.0)
    if 77<=f<=126:
        k=I(f,[77,80,85,100,126],[.2,1.0,.74,.82,1.04])*(1+.03*math.sin(t*40)); fi=int(t*13)%6; Rm=axes((0,0,-1)); o=L+np.array([0,.05,-1.55*k])
        pr=rotm(fl(("a",fi),lambda:parts_of(a_arrow.arrow(fi/6)))); out+=put(pr,o,roll(Rm,.12),k); out+=put(rotm(fl(("a",(fi+3)%6),lambda:parts_of(a_arrow.arrow(((fi+3)%6)/6)))),o+np.array([0,0,.12]),roll(Rm,np.pi/2+.12),k*.92)
        a=L-R; d=np.linalg.norm(a); fi=int(t*15)%6; g=I(f,[77,84,126],[.4,1,1.25]); out+=put(rotm(fl(("s",fi),lambda:parts_of(a_rest.stream(fi/6)))),L+a/d*.2,axes(a),(.30,.30,(d+3.6*g)/11))
        for j,(x,z,q) in enumerate(((-2.6,.6,.62),(2.5,1.2,.7),(-1.3,2.7,.55),(1.4,-2.6,.6),(3.2,-1.0,.45),(-3.3,-1.4,.5))):
            g=np.clip((f-77-j*1.7)/6,0,1); fi=(int(t*12)+j*3)%8
            if g>0: out+=put(fl(("g",fi),lambda:parts_of(a_rest.ground(fi/8))),(x,-.05,z),np.array([[math.cos(j*2),0,math.sin(j*2)],[0,1,0],[-math.sin(j*2),0,math.cos(j*2)]]),q*g*(1.15-.15*g))
    return out
def warm(f): return I(f,[0,5,19,20,24,40,75,78,126],[.42,.45,.5,1.1,.8,.62,.7,1.,.9])
def shot(f,yaw,pitch,sc,W_=370,H_=330,cen=(0,3.1,0),bg=(18,12,16)):
    w=warm(f); im=render(floor(6)+body(fr[int(round(f))],w,(1.25,.92,.72))+scene(f),W=W_,H=H_,scale=sc,yaw=yaw,pitch=pitch,center=cen,bg=bg); cv2.putText(im,"f%d %.2fs"%(f,f/60),(8,20),cv2.FONT_HERSHEY_SIMPLEX,.5,(255,230,120),1,cv2.LINE_AA); return im
if __name__=="__main__":
    P=(10,18,21,24,30,36,44,50,56,62,68,73,76,79,84,96,112,125)
    for n,(yaw,pitch,sc) in dict(front=(np.pi+.5,.16,36),side=(np.pi*1.5,.1,36),back=(.0,.24,33),shoulder=(-.30,.24,33)).items():
        ims=[shot(f,yaw,pitch,sc) for f in P]; save("ch_%s.jpg"%n,np.vstack([np.hstack(ims[i:i+6]) for i in (0,6,12)]))
