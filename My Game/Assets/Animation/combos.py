
# combos.py -- the M1 chains, authored on the Blender R6 rig (Rule 14). Each class = ONE continuous action;
# CUTS marks where each hit's clip starts/ends (end of hit k == start of hit k+1 -> flows, Rule 13).
# Poses: roblox parent-space degrees (+ root position offset), see r6_anim.py. Based on the JJS tutorial
# (vault: REF - JJS R6 M1 Animation Tutorial): cocked wind-up -> SNAP -> HOLD+DRIFT -> bounce -> next.
import r6_anim as A
def guard(s=1, pw=1.0, tw=8):
    return {"root":(-9*pw, tw*s, 3*s, (0,-0.38*pw,0)), "neck":(8,-tw*0.8*s,0),
            "rarm":(84,0,42), "larm":(84,0,-42), "lleg":(18,0,-9), "rleg":(-14,0,9)}
def legs(side, front, back, spread=6):
    s=1 if side=="R" else -1
    lead,rear=("lleg","rleg") if side=="R" else ("rleg","lleg")
    return {lead:(front,0,-spread*s), rear:(-back,0,spread*s)}
def straight(side, pw=1.0, crisp=1.0):
    s=1 if side=="R" else -1
    arm,off=("rarm","larm") if side=="R" else ("larm","rarm")
    W={"root":(4,-30*s*crisp,-6*s,(0,-0.34*pw,0.25)),"neck":(4,26*s*crisp,0),arm:(150,0,14*s),off:(112,0,-22*s),"lleg":(16,0,-8),"rleg":(-14,0,8)}
    I={"root":(-22*pw*crisp,50*s*crisp,10*s,(0,-0.52*pw,-0.9*pw)),"neck":(16,-42*s*crisp,-8*s),arm:(92,0,44*s*crisp),off:(22,0,-32*s)}
    I.update(legs(side,26*pw,58*pw*crisp))
    D={"root":(-25*pw*crisp,56*s*crisp,12*s,(0,-0.55*pw,-1.02*pw)),"neck":(18,-46*s*crisp,-9*s),arm:(91,0,50*s*crisp),off:(16,0,-34*s)}
    D.update(legs(side,28*pw,64*pw*crisp))
    return W,I,D
def overhand(side, pw=1.0):
    s=1 if side=="R" else -1
    arm,off=("rarm","larm") if side=="R" else ("larm","rarm")
    W={"root":(14,-24*s,-8*s,(0,-0.2,0.3)),"neck":(-10,20*s,0),arm:(178,0,25*s),off:(95,0,-30*s),"lleg":(16,0,-8),"rleg":(-14,0,8)}
    I={"root":(-30*pw,36*s,12*s,(0,-0.62*pw,-0.9*pw)),"neck":(22,-30*s,-8*s),arm:(70,0,22*s),off:(10,0,-36*s)}; I.update(legs(side,30*pw,52*pw))
    D={"root":(-33*pw,40*s,13*s,(0,-0.66*pw,-1.0*pw)),"neck":(24,-33*s,-8*s),arm:(62,0,24*s),off:(6,0,-38*s)}; D.update(legs(side,30*pw,54*pw))
    return W,I,D
def low(side, pw=1.0, both=False):
    s=1 if side=="R" else -1
    arm,off=("rarm","larm") if side=="R" else ("larm","rarm")
    W={"root":(-6,-26*s,-4*s,(0,-0.62*pw,0.2)),"neck":(10,22*s,0),arm:(25,0,30*s),off:(25,0,-30*s) if both else (115,0,-22*s),"lleg":(24,0,-10),"rleg":(-20,0,10)}
    I={"root":(-34*pw,40*s,8*s,(0,-0.85*pw,-1.1*pw)),"neck":(30,-32*s,-5*s),arm:(80,0,36*s),off:(80,0,40*s) if both else (12,0,-36*s)}; I.update(legs(side,52*pw,50*pw,8))
    D={"root":(-36*pw,44*s,9*s,(0,-0.88*pw,-1.2*pw)),"neck":(32,-35*s,-5*s),arm:(78,0,40*s),off:(78,0,44*s) if both else (8,0,-38*s)}; D.update(legs(side,54*pw,52*pw,8))
    return W,I,D
CHARGE={"root":(-16,8,0,(0,-0.58,0.12)),"neck":(12,0,0),"rarm":(125,0,-45),"larm":(125,0,45),"lleg":(15,0,-14),"rleg":(-11,0,14)}
CHARGE2={"root":(-18,6,0,(0,-0.62,0.15)),"neck":(14,0,0),"rarm":(127,0,-47),"larm":(127,0,47),"lleg":(15,0,-14),"rleg":(-11,0,14)}
KICKS={
 "push":({"root":(8,0,0,(0,-0.1,0)),"neck":(-4,0,0),"rleg":(66,0,2),"lleg":(-6,0,-4),"rarm":(50,0,40),"larm":(50,0,-40)},
         {"root":(22,0,0,(0,0.05,-0.75)),"neck":(-16,0,0),"rleg":(104,0,0),"lleg":(-16,0,0),"rarm":(-30,0,40),"larm":(-30,0,-40)},
         {"root":(24,0,0,(0,0.05,-0.85)),"neck":(-17,0,0),"rleg":(106,0,0),"lleg":(-18,0,0),"rarm":(-34,0,42),"larm":(-34,0,-42)}),
 "axe":({"root":(18,0,0,(0,0.15,0.1)),"neck":(-14,0,0),"rleg":(165,0,6),"lleg":(-8,0,0),"rarm":(20,0,62),"larm":(20,0,-62)},
        {"root":(-24,0,0,(0,-0.62,-0.7)),"neck":(14,0,0),"rleg":(38,0,0),"lleg":(-16,0,0),"rarm":(-20,0,38),"larm":(-20,0,-38)},
        {"root":(-27,0,0,(0,-0.68,-0.78)),"neck":(16,0,0),"rleg":(34,0,0),"lleg":(-18,0,0),"rarm":(-24,0,40),"larm":(-24,0,-40)}),
 "side":({"root":(6,30,8,(0,-0.15,-0.1)),"neck":(0,-28,0),"rleg":(64,0,12),"lleg":(-6,0,-4),"rarm":(60,0,34),"larm":(60,0,-34)},
         {"root":(16,40,20,(0,0.1,-0.75)),"neck":(0,-36,-12),"rleg":(96,0,18),"lleg":(-12,0,-4),"rarm":(8,0,76),"larm":(8,0,-76)},
         {"root":(18,42,21,(0,0.1,-0.82)),"neck":(0,-38,-12),"rleg":(98,0,19),"lleg":(-13,0,-4),"rarm":(6,0,78),"larm":(6,0,-78)}),
}
def chain(hits, kick, pw, tempo):
    """hits: list of (W,I,D, guardAfter) for hits 1-3 (3rd guardAfter = CHARGE). Returns cuts + hit frames."""
    A.clear_anim()
    f=0; cuts=[0]; hitf=[]
    T=lambda x: max(1,round(x*tempo))
    A.key(f, guard(1,pw,0), "smooth")
    for (W,I,D,after) in hits:
        f+=T(2); A.key(f,W,"snap")          # cocked wind-up -> snaps into the hit
        f+=T(2); A.key(f,I,"drift"); hitf.append(f)   # IMPACT (2 frames after the wind-up)
        f+=T(5); A.key(f,D,"bounce")        # hold + drift, then a springy rebound
        f+=T(3 if after is not CHARGE else 5); A.key(f,after,"smooth"); cuts.append(f)
    ch,ki,kd=KICKS[kick]
    f+=T(5); A.key(f,CHARGE2,"in")         # the beat of stillness in the charge
    f+=T(3 if kick!="axe" else 4); A.key(f,ch,"snap" if kick!="axe" else "out")
    f+=T(3); A.key(f,ki,"drift"); hitf.append(f)
    f+=T(5); A.key(f,kd,"bounce")
    f+=T(9); A.key(f,guard(1,pw,0),"smooth"); cuts.append(f)
    return cuts,hitf
def todo():
    W1,I1,D1=straight("R",1); W2,I2,D2=straight("L",1); W3,I3,D3=low("R",1)
    return chain([(W1,I1,D1,guard(-1,1,12)),(W2,I2,D2,guard(1,1,12)),(W3,I3,D3,CHARGE)],"push",1.0,1.0)
def yuki():
    p=1.22
    W1,I1,D1=straight("R",p); W2,I2,D2=overhand("L",p); W3,I3,D3=low("R",p)
    return chain([(W1,I1,D1,guard(-1,p,16)),(W2,I2,D2,guard(1,p,14)),(W3,I3,D3,CHARGE)],"axe",p,1.15)
def mech():
    p=0.85
    W1,I1,D1=straight("R",p,0.85); W2,I2,D2=straight("L",p,0.85); W3,I3,D3=low("R",p,True)
    return chain([(W1,I1,D1,guard(-1,p,6)),(W2,I2,D2,guard(1,p,6)),(W3,I3,D3,CHARGE)],"side",p,0.85)
