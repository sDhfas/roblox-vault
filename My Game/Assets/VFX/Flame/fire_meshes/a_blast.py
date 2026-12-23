from explore2 import *
def blast(N=84,seed=4,R0=7.,ex=.16,exn=9,buoy=.10,vort=.55,cool=.012,coolp=.6,kd=.02,dt=.55,marks=(2,5,9,14,20,27,35,44,54,66),lumps=16,up=.0,floor=False):
    s=Sim(N,N,N); L.opts(0 if floor else 1,kd); rr=np.random.default_rng(seed)
    c=N/2; cy=6. if floor else N*.42; zz,yy,xx=np.meshgrid(*[np.arange(N)+.5]*3,indexing="ij"); T=np.zeros((N,N,N),np.float32)
    for i in range(lumps):
        d=rr.normal(size=3); d/=np.linalg.norm(d); d[1]=abs(d[1]) if floor else d[1]; a=rr.uniform(.2,1.)**.6*R0; r=R0*rr.uniform(.34,.72); D=np.sqrt((xx-c-d[0]*a)**2+(yy-cy-d[1]*a)**2+(zz-c-d[2]*a)**2); T=np.maximum(T,np.clip((r-D)/1.5,0,1)*rr.uniform(.85,1.3))
    L.setT(np.ascontiguousarray(T,np.float32)); fr=[]
    for i in range(max(marks)+1):
        L.setexp(ex*max(0,1-i/exn)); s.step(dt,buoy=buoy,vort=vort,cool=cool,coolp=coolp,iters=40)
        if i in marks: fr.append(s.T())
    L.setexp(0.); return np.array(fr)
BI=(.05,.13,.27,.45,.68,.92); BC=[(52,20,22),(150,26,8),(214,46,6),(244,122,20),(250,184,54),(255,250,214)]
if __name__=="__main__":
    a=blast(); np.save("blast.npy",a.astype(np.float16)); print([round(float(x.max()),2) for x in a])
    b=blast(seed=9,floor=True,R0=9,ex=.2,exn=8,lumps=22); np.save("blast_g.npy",b.astype(np.float16)); print([round(float(x.max()),2) for x in b])
    save("a_blast.jpg",np.vstack([strip(a,BI,w=230,h=300,sc=3.1,cols=BC),strip(b,BI,w=230,h=300,sc=3.1,cols=BC)]))
