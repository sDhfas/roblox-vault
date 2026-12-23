from a_blast import *
b=blast(N=84,seed=12,floor=True,R0=7.5,ex=1.0,exn=9,lumps=20,vort=1.1,buoy=.13,cool=.0035,coolp=.5,kd=.03,marks=(4,9,16,25,36,49,64,82)); np.save("smoke.npy",b.astype(np.float16))
SI=(.07,.2,.42,.7); SC=[(16,13,15),(36,31,34),(62,55,58),(98,90,92)]
save("a_smoke.jpg",strip(b,SI,w=230,h=300,sc=3.2,cols=SC)); print([round(float(x.max()),2) for x in b])
