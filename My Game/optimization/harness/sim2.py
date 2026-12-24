# like sim.py, with the rule of the game: n = fighting survivors + half of the ones that are down; fixed 20,000 health; every hit x scale(n)
import numpy as np
from kits import K,m1dps,movedps
P=[(m1dps(k),movedps(k),k['ranged']) for k in K.values()]
def fight(n,scale,bossmult,skill=1.0,F=500,T=300.,seed=1,dash=1.15,guard=True,half=.5,HP=20000.):
    r=np.random.default_rng(seed); dt=.25; idx=r.integers(0,len(P),(F,n)); M=np.array([p[0] for p in P])[idx]; V=np.array([p[1] for p in P])[idx]; R=np.array([p[2] for p in P])[idx]
    good=np.clip(r.normal(1,.30,(F,n)),.35,1.9)*skill
    hp=np.full((F,n),100.); boss=np.full(F,HP); done=np.zeros(F,int); end=np.full(F,T); tgt=r.integers(0,n,F); swap=np.zeros(F); free=np.zeros(F); stun=np.zeros(F); bg=np.clip(r.normal(1,.25,F),.5,1.7); row=np.arange(F); t=0.; biggest=0.
    while t<T and (done==0).any():
        act=done==0; alive=hp>0; na=alive.sum(1)
        need=(~alive[row,tgt])|(swap<=0); w=alive*r.random((F,n)); tgt=np.where(need,w.argmax(1),tgt); swap=np.where(need,r.uniform(3,7,F),swap-dt)
        hunted=np.zeros((F,n),bool); hunted[row,tgt]=True
        melee=(alive&~R).sum(1); room=np.minimum(1,7/np.maximum(melee,1))[:,None]
        up=np.where(R,.34,.34*room); up=np.where(hunted,up*.45,up); mv=np.where(hunted,.34,.52)
        out=(M*up+V*mv)*good*alive*r.gamma(2.,.5,(F,n))*dt
        s=scale(np.maximum(1,na+half*(n-na))); d=out.sum(1)*s
        p=np.minimum(1,(up*alive*~R).sum(1)*dt/3.3); hit=r.random(F)<p; can=(free<=t) if guard else np.ones(F,bool); q=hit&can; stun=np.where(q,np.maximum(stun,t+1.6),stun); free=np.where(q,t+1.6+5.,free); on=(stun<=t)
        one=8.2*bossmult(na)*bg*on*r.gamma(1.5,1/1.5,F)*dt/dash; wide=2.4*bossmult(na)*bg*on*dt/dash
        hp[row,tgt]-=one/np.clip(good[row,tgt],.6,1.6)
        k=np.minimum(.11*np.maximum(na-1,0),3.)/np.maximum(na-1,1); hp-=np.where(alive&~hunted,(wide*k)[:,None],0)*r.gamma(1.,1.,(F,n))
        hp=np.where(alive&(hp>0),np.minimum(100,hp+1.*dt),np.minimum(hp,0))
        boss=np.where(act,boss-d,boss); na2=(hp>0).sum(1); win=act&(boss<=0); lose=act&(na2==0)&~win; end=np.where(win|lose,t,end); done=np.where(win,1,np.where(lose,2,done)); t+=dt
    q=lambda a:(np.median(a) if len(a) else float('nan'))
    return dict(win=(done==1).mean(),lose=(done==2).mean(),time=(done==0).mean(),tw=q(end[done==1]),end=q(end),alive=(hp>0).sum(1)[done==1].mean() if (done==1).any() else 0)
if __name__=='__main__':
    for S in (900,1000,1100,1250):
        sc=lambda n:20000/(S*np.asarray(n,float)**.9)
        for name,B in (('boss as today',lambda n:np.clip(1+.04*n,1,1.6)),('boss softer below 5',lambda n:np.where(n>=5,np.clip(1+.04*n,1,1.6),.45+.15*n))):
            print(f"S={S} {name:20s}"," ".join(f"{n}:{100*o['win']:.0f}%/{o['end']:.0f}s(won {o['tw']:.0f}s,{o['alive']:.0f} up)" for n in (1,2,3,5,10,15,20) for o in [fight(n,sc,B,F=300)]))
