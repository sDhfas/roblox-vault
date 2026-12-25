"""emtest.py <script.py> <out name> : builds SpinClimb from a script, prints jolts, sliding, how far the arms are off their shoulders above the water; saves the rows"""
import sys, os, importlib.util, pickle, math, numpy as np
sys.path.insert(0,'/home/claude/anim10'); os.chdir('/home/claude/anim10')
import r6lib as A, jolt; from fight_core import parts, corners, R
from mathutils import Vector
def load(path):
    sp=importlib.util.spec_from_file_location("emerge10",path); m=importlib.util.module_from_spec(sp); sys.modules["emerge10"]=m; sp.loader.exec_module(m); return m
def build(path):
    m=load(path); t,cuts,hits,exits,names,poses=m.climb(); raw=A.rows(t.end); return m,(m.post("SpinClimb",raw) if hasattr(m,"post") else raw),raw,dict(zip(names,hits))
HALF=dict(torso=(1,1,.5),rarm=(.5,1,.5),larm=(.5,1,.5),rleg=(.5,1,.5),lleg=(.5,1,.5)); CEN=dict(torso=(0,0,0),rarm=(.5,-.5,0),larm=(-.5,-.5,0),rleg=(-.5,-1,0),lleg=(.5,-1,0))
GR=np.array([(x,y,z) for x in np.linspace(-1,1,7) for y in np.linspace(-1,1,13) for z in np.linspace(-1,1,7)])
def box(P,k): M,o=P[k]; M=np.array(M); return M,np.array(o)+M@np.array(CEN[k])+(0,3,0)
def gaps(rows):
    """what one sees above the water: how far a limb hangs in the air beside the body (0 = it touches), how much of it is inside the body, inside another limb"""
    parts_=[parts(r) for r in rows]; T=("rarm","larm","rleg","lleg")
    for k in T:
        air=[]; ins=[]
        for f,P in enumerate(parts_):
            Mt,ot=box(P,"torso"); M,o=box(P,k); q=(GR*np.array(HALF[k]))@M.T+o; vis=q[:,1]>.11
            l=(q-ot)@Mt; d=np.maximum(0,np.abs(l)-(1,1,.5)); D=np.linalg.norm(d,axis=1); shoulder=(ot+Mt@np.array((1 if k[0]=="r" else -1,.5 if "arm" in k else -1,0)))[1]
            if shoulder>.2: air.append((D.min(),f))
            i=(np.abs(l)<(.97,.97,.47)).all(1)&vis; ins.append((i.mean(),f))
        w=max(air); u=max(ins); print("%-5s beside the body: worst %.2f @%d (%d frames over .15) | inside it: worst %.0f%% @%d (%d frames over 15%%)"%(k,w[0],w[1],sum(a>.15 for a,_ in air),u[0]*100,u[1],sum(a>.15 for a,_ in ins)))
    for a,b in (("rarm","rleg"),("larm","lleg"),("rleg","lleg"),("rarm","head"),("larm","head"),("rarm","larm"),("larm","rleg"),("rarm","lleg")):
        L=[]
        for f,P in enumerate(parts_):
            M,o=box(P,a); q=(GR*np.array(HALF[a]))@M.T+o
            if b=="head": Mh,oh=P["head"]; Mh=np.array(Mh); l=(q-(np.array(oh)+(0,3,0)))@Mh; i=(np.hypot(l[:,0],l[:,2])<.58)&(l[:,1]>.03)&(l[:,1]<1.17)
            else: Mb,ob=box(P,b); l=(q-ob)@Mb; i=(np.abs(l)<np.array(HALF[b])*.94).all(1)
            L.append(((i&(q[:,1]>.11)).mean(),f))
        w=max(L)
        if w[0]>.02: print("%s in %s: worst %.0f%% @%d (%d frames over 8%%)"%(a,b,w[0]*100,w[1],sum(x>.08 for x,_ in L)))
def slide(rows,marks):
    P=jolt.points(rows); N=("torso","head","rarm","larm","rleg","lleg"); V=np.diff(P,axis=0)*60
    for i,n in enumerate(N[2:],2):
        low=P[1:,i,:,1].min(1); j=P[1:,i,:,1].argmin(1); hv=np.linalg.norm(V[np.arange(len(V)),i,j][:,[0,2]],axis=-1); on=(low<.06)&(low>-.2)&(np.array([P[f+1,i,j[f],2] for f in range(len(V))])<.95)
        s=hv*on; print("%-5s on the floor %3d frames, slides at most %.2f studs/s @%d, %.2f studs in all"%(n,on.sum(),s.max(),s.argmax()+1,s.sum()/60))
def report(rows,name,marks):
    P=jolt.report(rows,name); V=np.linalg.norm(np.diff(P,axis=0),axis=-1).max(-1)*60; gaps(rows); slide(rows,marks); print(marks); return P
if __name__=="__main__":
    m,rows,raw,marks=build(sys.argv[1]); report(rows,sys.argv[2],marks); pickle.dump((rows,marks),open("/tmp/w/em/%s.pkl"%sys.argv[2],"wb"))
