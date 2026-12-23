from strand import *
from a_blaze2 import quick
from scipy.interpolate import CubicSpline
# the ribbon's road, character space (x right, y up from the ground, -z forward). 3..7 = his left fist from ignition to the end of the sweep
ROAD=np.array([(3.7,7.6,-.1),(3.0,5.9,-1.2),(1.75,4.35,-1.95),(.58,3.42,-1.72),(.12,2.52,-1.90),(-1.0,2.02,-1.75),(-1.98,2.42,-1.05),(-2.45,2.80,-.30),(-3.35,3.25,.85),(-2.75,3.75,2.45),(-.35,4.0,3.35),(2.25,3.6,2.65),(3.6,3.05,.7),(3.2,2.5,-1.6),(1.35,2.2,-3.15),(-1.1,2.4,-3.2),(-2.25,3.0,-2.1),(-1.1,3.35,-1.35),(0,3.0,-1.30)])
_s=CubicSpline(np.arange(len(ROAD)),ROAD); _q=np.linspace(0,len(ROAD)-1,900); _p=_s(_q); _l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(_p,axis=0),axis=1))])
road=lambda l:np.stack([np.interp(l,_l,_p[:,i]) for i in range(3)],-1); at=lambda q:np.interp(q,_q,_l)
HF=[20,24,26,28,31,35,40,45,50,55,60]; HQ=[3.0,4.05,5.05,6.05,7.1,9.0,11.2,13.3,15.3,17.3,18.0]
TF=[20,23,27,36,41,45,49,53,58,62]; TQ=[1.4,.4,0.,0.,1.6,4.6,8.6,12.6,16.4,17.8]
def whip(f,seed=31,R=.29):
    """the ribbon of fire at animation frame f (60 fps, 20..62): lens-shaped links with pinched knots, gold at the head, dark red at the tail"""
    m=Mesh(); lh=at(np.interp(f,HF,HQ)); lt=at(np.interp(f,TF,TQ)); tot=max(lh-lt,.2); n=10; s=np.linspace(0,1,n); w=2.3; K=int((lh-lt)/w)+2; tt=f/11.
    for k in range(-1,K):
        g=np.random.default_rng(seed+k*7+500); L=w*g.uniform(1.15,1.55); c=lh-(k+.55)*w; a,b=c-L/2,c+L/2
        for br in range(3): # main strand, a thinner one winding round it, a stray lick
            if br==2 and k%2: continue
            a2,b2=(a,b) if br==0 else (a+g.uniform(.2,.5),b+g.uniform(-.2,.3)) if br==1 else (c-L*.25,c+L*.22); a2=max(a2,lt); b2=min(b2,lh+.25)
            if b2-a2<.25: continue
            l=a2+(b2-a2)*s; P=road(l); T=nrm(np.gradient(P,axis=0)); N=nrm(np.cross(T,np.array([0,1.,0]))); B=np.cross(N,T); u=np.clip((c-lt)/tot,0,1); age=(lh-c)
            ph=l*1.55-tt*TAU+(br*2.2); amp=(.05+.030*min(age,7)) if br==0 else (.20+.028*min(age,7)); P=P+N*(amp*np.sin(ph))[:,None]+B*(amp*np.cos(ph*(.9 if br==0 else 1.1)))[:,None]
            if br==2: P=P+B*(.55*s**1.8)[:,None]*g.uniform(.6,1.2)-T*(.5*s**2)[:,None]
            r=R*(1.18 if br==0 else .56 if br==1 else .40)*g.uniform(.85,1.25)*(.45+.55*min(1,u*2.2+.15))*min(1,(b2-a2)/L+.15)
            prof=np.sin(np.clip(s**(.80 if br<2 else .5),.02,.985)*np.pi)**.85; prof[-1]=prof[0]=.004
            if k<=0 and br<2: prof=prof*np.clip((1-s)*1.9,0,1)**.9; prof[-1]=.003       # the leading end runs out to a point
            hot=u+g.uniform(-.13,.13); body=("gold","amber")[k%2] if hot>.78 else ("amber","orange")[k%2] if hot>.52 else ("orange","ember")[k%2] if hot>.30 else ("red","ember")[k%2]
            if br==1: body={"gold":"cream","amber":"gold","orange":"amber","ember":"orange","red":"red"}[body]
            quick(m,Tongue(P,r*prof*1.25,r*prof*.8,side=N[0]),0.,r,body,"cream" if hot>.22 else "gold",("deep" if hot<.6 else "red"),seed*13+k*5+br,nu=6,rimw=.17,linew=.24,strokes=3 if br==0 else 1,pal=("cream","ember","gold","cream"),w=(.16,.36),ns=6)
    # sparks shed from the knots
    for j in range(16):
        g=np.random.default_rng(seed*3+j); born=g.uniform(20,54); x=(f-born)/g.uniform(7,13)
        if x<=0 or x>=1: continue
        P0=road(np.array([at(np.interp(born,HF,HQ))]))[0]; v=np.array([g.normal()*.8,g.uniform(.4,1.4),g.normal()*.8]); p0=P0+v*x; k=math.sin(x*np.pi); s2=np.linspace(0,1,6); d=nrm(v+np.array([0,.4,0])); pr=np.sin(np.clip(s2,.03,.97)*np.pi)*.055*k+.001
        T=Tongue(p0+d*(.42*k*s2)[:,None]+np.array([.06,0,.04])*np.sin(s2*5+j)[:,None],pr,pr*.7,side=(1,0,0)); T.hull(m,C[("gold","cream","amber")[j%3]],0.,5); T.hull(m,C["red"],.02*k,5,True)
    return m
FR=[21,24,27,30,34,38,42,46,50,54,58,61]
if __name__=="__main__":
    from previs import *
    fr=F.build(); rows=[]
    for yaw,pitch in ((np.pi+.45,.18),(.35,.28)):
        ims=[]
        for f in FR: ims.append(render(floor(6)+body(fr[f],.55,(1.25,.95,.75))+parts_of(whip(f)),W=370,H=330,scale=36,yaw=yaw,pitch=pitch,center=(0,3.,0),bg=(16,10,12)))
        rows+= [np.hstack(ims[:6]),np.hstack(ims[6:])]
    save("a_whip.jpg",np.vstack(rows)); print([whip(f).tris() for f in FR])
