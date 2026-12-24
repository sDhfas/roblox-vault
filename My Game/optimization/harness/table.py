from sim2 import *
from kits import K,m1dps,movedps
x=1.15; sc=lambda n:(20/np.asarray(n,float))**x
B1=lambda n:np.where(n>=5,np.clip(1+.04*n,1,1.6),np.interp(n,[1,2,3,4,5],[.5,.7,.9,1.05,1.2]))
print("n | x | light 7 | finisher 14 | big move 45 | average fight, won after, survivors win, strong team")
for n in (1,2,3,4,5,8,10,12,15,19,20):
    o=fight(n,sc,B1,F=600); s=fight(n,sc,B1,skill=1.4,F=600)
    print(f"| {n} | x{float(sc(n)):.2f} | {7*float(sc(n)):.0f} | {14*float(sc(n)):.0f} | {45*float(sc(n)):.0f} | x{float(B1(np.array(n))):.2f} | {o['end']:.0f} s | {o['tw']:.0f} s | {100*o['win']:.0f} % | {s['tw']:.0f} s | {100*s['win']:.0f} % |")
old=lambda n:np.clip(2500+450*n**.85,3000,20000)
print('before'); B0=lambda n:np.clip(1+.04*n,1,1.6)
for n in (1,5,10,20):
    o=fight(n,lambda k:np.ones_like(np.asarray(k,float)),B0,F=400,HP=float(old(n)),dash=1.0,guard=False); print(n,old(n),f"{o['end']:.0f} s won {100*o['win']:.0f}%")
