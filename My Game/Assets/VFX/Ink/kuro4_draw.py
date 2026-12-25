"""kuro4_draw.py NAME: the flash step (user, 2026-12-24 16:47: "vfx that make a whoosh and vanish effect like hes a blur instead of just purple outlines"). A man falls apart into level strokes, the way a picture does when it is
pulled away sideways, and they are gone before one has seen them. Drawn with +x = the way he goes, y = up from his soles (5 studs tall), so the same pictures, backwards and turned round, are how he comes out of it."""
import sys, os, json
from strand import *
from beam_draw import lens
def half(y): return .92 if y<2. else 1.86 if y<4.02 else .58          # how wide he is at this height (legs, body with arms, head)
def blur(e,seed=11):
    """e = 0: strokes that together are still him; then they shoot ahead, long and thin, fewer and fewer"""
    m=Mesh(); g=np.random.default_rng(seed); n=34
    for j in range(n):
        y=.10+5.0*(j+.5)/n+g.uniform(-.03,.03); hw=half(y); q=g.uniform(); live=g.uniform(.55,1.0); u=g.uniform(.6,1.25); two=hw>1.5 and q<.55
        for part in range(2 if two else 1):
            x=np.clip(e/live,0,1)
            if x>=.985: continue
            c0=(-.95 if part==0 else .95) if two else g.uniform(-.12,.12)*hw; l0=(hw*.98 if two else hw*2.05)*g.uniform(.86,1.10); go=(1-(1-x)**2.2)*u
            c=c0+3.1*go; l=l0*(1+1.55*go)*(1-.55*x**2.5); w=(.108+.030*g.uniform(-1,1))*(1-x)**1.15+.004; z=g.uniform(-.42,.42)
            s=np.linspace(0,1,7); xs=c-l*.62+l*s; P=np.stack([xs,np.full(7,y)+.025*np.sin(6*s+j)*(1-x),np.full(7,z)],-1)
            r=g.uniform(); body="red" if r<.40 else "deep" if r<.58 else "amber" if r<.70 else "orange" if r<.80 else "white"
            lay=((body,0,False),) if body in("red","deep") else ((body,0,False),("deep",.016*(1-x)+.002,True))
            lens(m,P,w+0*s,w*.55+0*s,(0,1,0),lay,p=1.5+.9*x,nu=4)
    return m
def rush(e,seed=5):
    """what stays in the air between where he was and where he is: 0 .. 1 along +x, half as high and wide as he (y, z -1 .. 1). It lets go of the beginning first"""
    m=Mesh(); g=np.random.default_rng(seed); n=15
    for j in range(n):
        y=-1+2*(j+.5)/n+g.uniform(-.05,.05); z=g.uniform(-.75,.75); a0=g.uniform(0,.30); b0=g.uniform(.72,1.); live=g.uniform(.6,1.); x=np.clip(e/live,0,1)
        if x>=.985: continue
        a=a0+(b0-a0)*x**1.15; b=b0
        if b-a<.03: continue
        w=(.030 if j%4 else .050)*(1-x)**.9+.002; s=np.linspace(0,1,8); P=np.stack([a+(b-a)*s,np.full(8,y),np.full(8,z)],-1); body=("white","red","orange","white","deep","amber")[j%6]
        lens(m,P,np.full(8,w),np.full(8,w*1.2),(0,1,0),((body,0,False),) if body in("red","deep") else ((body,0,False),("deep",.008*(1-x)+.001,True)),p=1.6,nu=4)
    return m
E6=(.02,.13,.28,.46,.66,.86); E5=(.04,.22,.42,.63,.84)
SETS={"KuroBlur":("kuroblur",1,[lambda e=e:blur(e) for e in E6]),"KuroRush":("kuroblur",1,[lambda e=e:rush(e) for e in E5])}
if __name__=="__main__":
    import pal, export_ink as E; from firelib import glb
    if sys.argv[1]=="look":
        with pal.pal("kuroblur"):
            r=np.hstack([render(parts_of(blur(e)),W=420,H=330,scale=48,yaw=.0,pitch=.05,center=(1.6,2.5,0),bg=(46,40,66)) for e in E6]); q=np.hstack([render(parts_of(blur(e)),W=420,H=330,scale=48,yaw=.6,pitch=.25,center=(1.6,2.5,0),bg=(46,40,66)) for e in E6])
            z=np.hstack([render(parts_of(rush(e)),W=504,H=260,scale=230,yaw=.3,pitch=.2,center=(.5,0,0),bg=(46,40,66)) for e in E5])
        save("/tmp/w/kb4.jpg",np.vstack([r,q,z])); print([blur(e).tris() for e in E6],[rush(e).tris() for e in E5]); sys.exit()
    O="/mnt/user-data/outputs/release/kuro/"; name=sys.argv[1]; ms=[dict(name="REF",p=E.REF[0],f=E.REF[1],color=np.ones((8,3)))]; man={}; tot=0
    for s,(P,rot,fns) in SETS.items():
        for i,fn in enumerate(fns): p,f,c=E.build(P,fn,rot); n="%s_%d"%(s,i+1); ms.append(dict(name=n,p=p,f=f,color=c)); man[n]=dict(c=((p.min(0)+p.max(0))/2).round(4).tolist(),s=(p.max(0)-p.min(0)).round(4).tolist(),t=len(f)); tot+=len(f)
    glb(O+name+".glb",ms); json.dump(man,open(O+name+".json","w")); print(os.path.getsize(O+name+".glb")//1024,"KB",len(man),"drawings",tot,"tris",{k:v["s"] for k,v in man.items()})
