# The dash clips (2026-12-24): forward, back, side. R6 only. Same tools as the fight clips (fight_core.py).
# The body does the work: it drops, shoots out over one leg with the arms dragging behind, lands on the front foot and stands up into the run.
from tool import *
B=dict(root=(-2,0,0),p=(0,0,0),rf=(.5,0,.02),lf=(-.5,0,-.02),ry=-5,ly=5,ra=(.08,.12,-1,0),la=(.08,-.12,-1,0),head=(0,0),au=1,cr=.02)
def air(side,k,d,n=2.05,fy=0): return foot_at(side,k["root"],k["p"],d,n,fy)
FLOW={"ra":(23,.62),"la":(21,.62),"head":(30,.8)}
def fwd():
    c=Clip("DashFront",B,flow=FLOW)
    # load: hips drop and the chest tips over the front leg, arms already on their way back
    c.k(.05,root=(-17,7,1),p=(0,-.20,-.05),au=0,rf=(.52,.12,-.50),lf=(-.52,.05,.62),ra=(-.15,.30,-.95,0),la=(-.05,-.34,-.95,0),head=(6,0))
    # shot out: one long line from the back foot to the head
    k=dict(root=(-46,13,4),p=(0,-.58,-.18),au=0,ra=(-.86,.34,-.20,0),la=(-.90,-.40,-.05,0),head=(3,2),ry=0,ly=8)
    c.k(.13,"sharp",**k,rf=air(1,k,(.86,.06,-.50),1.72),lf=air(-1,k,(-.90,-.10,-.42),2.12))
    # glide: everything drifts a little on, nothing stands still
    k=dict(root=(-49,9,1),p=(0,-.66,-.20),au=0,ra=(-.93,.26,-.05,0),la=(-.88,-.46,-.02,0),head=(4,0),ry=0,ly=6)
    c.k(.24,**k,rf=air(1,k,(.74,.05,-.66),1.80),lf=air(-1,k,(-.95,-.10,-.28),2.12))
    # the front foot takes the floor, the back leg swings through
    k=dict(root=(-32,-4,-2),p=(0,-.42,-.06),au=0,ra=(-.20,.42,-.88,0),la=(-.52,-.40,-.75,0),head=(4,0))
    c.k(.345,**k,rf=(.50,0,-.30),ry=-4,lf=air(-1,k,(-.52,-.06,-.85),1.95))
    c.k(.44,root=(-16,-7,-1),p=(0,-.20,0),ra=(.42,.18,-.90,0),la=(-.34,-.24,-.92,0),rf=(.50,0,.28),lf=(-.50,.22,-.42),head=(2,0))
    c.k(.62,"stop",**B); c.events.append((.115,"go")); c.events.append((.345,"land")); return c
def back():
    c=Clip("DashBack",B,flow=FLOW)
    c.k(.05,root=(-13,-4,0),p=(0,-.30,-.06),ra=(.45,.30,-.85,0),la=(.40,-.34,-.86,0),cr=.26,head=(4,0))
    # pushed off with both feet: hips fly back, chest and hands stay in front (he keeps looking at who he leaves)
    k=dict(root=(11,-9,-2),p=(0,-.20,.14),au=0,ra=(.86,.36,-.20,0),la=(.74,-.52,-.32,0),head=(-2,0),ry=-4,ly=6)
    c.k(.115,"sharp",**k,rf=air(1,k,(.66,.08,-.74),2.05),lf=air(-1,k,(.30,-.14,-.94),1.86))
    k=dict(root=(4,-13,-2),p=(0,-.26,.16),au=0,ra=(.80,.46,-.32,0),la=(.60,-.62,-.44,0),head=(0,0),ry=-4,ly=10)
    c.k(.22,**k,rf=air(1,k,(.62,.10,-.78),2.0),lf=air(-1,k,(-.46,-.16,-.86),1.98))
    # lands deep over the back leg
    c.k(.31,root=(-20,-16,3),p=(0,-.52,.10),au=1,cr=.40,rf=(.56,0,-.62),ry=-8,lf=(-.62,0,.86),ly=22,ra=(.62,.20,-.70,0),la=(.34,-.34,-.86,0),head=(2,0))
    c.k(.42,root=(-12,-10,1),p=(0,-.2,.05),cr=.20,rf=(.52,.08,-.22),lf=(-.56,0,.55),ra=(.30,.20,-.90,0),la=(.16,-.26,-.95,0))
    c.k(.62,"stop",**B); c.events.append((.115,"go")); c.events.append((.31,"land")); return c
def side():
    c=Clip("DashRight",B,flow=FLOW)
    c.k(.05,root=(-10,-9,-7),p=(-.05,-.30,0),cr=.24,ra=(.10,.45,-.88,0),la=(.35,.05,-.92,0),lf=(-.80,0,.08),rf=(.86,.14,-.12),head=(3,-4))
    # pushes off the left foot, the whole body tilts into the way he goes, the right leg reaches
    k=dict(root=(-17,-22,-23),p=(.10,-.36,-.04),au=0,ra=(-.18,.92,-.30,0),la=(.72,.22,-.62,0),head=(2,-10),ry=-20,ly=-6)
    c.k(.135,"sharp",**k,rf=air(1,k,(.18,.62,-.76),1.84),lf=air(-1,k,(-.12,-.74,-.66),2.10))
    k=dict(root=(-19,-19,-20),p=(.12,-.40,-.04),au=0,ra=(-.32,.90,-.25,0),la=(.66,.30,-.66,0),head=(2,-8),ry=-16,ly=-6)
    c.k(.22,**k,rf=air(1,k,(.16,.52,-.84),1.90),lf=air(-1,k,(-.16,-.70,-.69),2.06))
    # brakes on the right foot: hips low, chest swings back over it
    c.k(.31,root=(-16,-6,9),p=(.05,-.50,0),au=1,cr=.34,rf=(1.02,0,-.12),ry=-16,lf=(-.52,.12,.16),ly=4,ra=(.20,.72,-.62,0),la=(.10,-.46,-.88,0),head=(2,0))
    c.k(.42,root=(-9,-2,4),p=(.03,-.2,0),cr=.16,rf=(.80,0,-.06),lf=(-.40,.08,.06),ra=(.18,.34,-.90,0),la=(.10,-.28,-.95,0))
    c.k(.62,"stop",**B); c.events.append((.115,"go")); c.events.append((.31,"land")); return c
CL={"DashFront":fwd,"DashBack":back,"DashRight":side}
if __name__=="__main__":
    T=[0,.033,.067,.1,.133,.18,.24,.3,.35,.4,.46,.54]
    for n,f in CL.items():
        c=f(); rows=sheet(c,T,f"/tmp/{n}.jpg",cams=("q","s") if n!="DashRight" else ("q","f"),size=150,cols=12); print(report(c,rows)[:230])
