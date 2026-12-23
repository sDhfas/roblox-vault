"""Rika's ring on a thin chain round the neck (Queen of Curses). Drawn round an R6 torso: centre of the torso = 0, neck at y 1, chest at z -0.5."""
from auralib import *
SIL=R((214,214,230),.7,(80,62,120)); GEM=R((255,150,206),.75,(150,40,120))
# the way of the chain, right half, from the back of the neck to the chest. HANG = where the ring hangs
HALF=[(0,1.13,.66),(.40,1.12,.57),(.68,1.10,.16),(.66,1.08,-.26),(.50,1.03,-.55),(.33,.80,-.60),(.16,.58,-.605)]; HANG=(0,.47,-.61)
def path(n=6):
    P=[np.array(p,float) for p in HALF]+[np.array(HANG,float)]+[np.array((-x,y,z),float) for x,y,z in HALF[:0:-1]]; m=len(P); o=[]
    for i in range(m):
        a,b,c,d=P[i-1],P[i],P[(i+1)%m],P[(i+2)%m]
        for t in np.arange(n)/n: o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o)
def NeckChain():
    P=path(); r=np.where(np.arange(len(P))%2==0,.044,.026); return A().solid(tube(P,r,5,True,(.01,1,.02)),SIL,INK,.016)
def NeckRing(): # origin = the point it hangs from, stone at the bottom
    a=A(); c=(0,-.21,0); a.solid(tf(ring(.2,.042,28,7,"z"),c),SIL,INK,.018); a.solid(tf(lathe([(0,-.115),(.062,-.03),(.112,.04),(.08,.078),(0,.078)],8),(0,-.50,0)),GEM,INK,.017)
    for s in (-1,1): a.solid(tube([[s*.03,-.43,-.0],[s*.095,-.455,0],[s*.10,-.50,0]],[.022,.02,.008],5),SIL,INK,.01)
    return a
A=Art
S7=dict(NeckChain=NeckChain,NeckRing=NeckRing)
if __name__=="__main__":
    body=Art(); G=[(120,112,118)]*4; body.solid(box(2,2,1),[(46,44,64),(52,50,70),(58,56,78),(64,62,84)],None); body.solid(box(1.16,1.16,1.16,(0,1.5,0)),[(130,122,128),(142,134,140),(150,140,146),(160,150,156)],None)
    for x in (-1.5,1.5): body.solid(box(1,2,1,(x,0,0)),[(130,122,128),(142,134,140),(150,140,146),(160,150,156)],None)
    ch,rg=NeckChain(),NeckRing(); body.P+=ch.P; n=body.n
    for p,f,c in zip(ch.P,ch.F,ch.C): body.F.append(f+n); body.C.append(c)
    n+=ch.n; h=np.array(HANG)
    for p,f,c in zip(rg.P,rg.F,rg.C): body.P.append(p+h); body.F.append(f+n); body.C.append(c)
    ims=[look(body,460,460,yaw=y,pitch=pi) for y,pi in ((2.75,.18),(math.pi,.05),(0.35,.3))]; os.makedirs("out",exist_ok=True); save("out/neck.png",np.hstack(ims)); print(ch.tris(),rg.tris())
