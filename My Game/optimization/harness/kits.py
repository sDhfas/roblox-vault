# raw numbers out of the data modules of the place (v509): M1 damage + timing, moves = (damage if everything hits, cooldown)
# M1: (damages, gaps between hits, length of the last clip) ; combo time = sum(gaps)+last clip+1.15 (FinisherCooldown), x0.85 is what the server allows, x1 what the client does
K={
 'Yuki':   dict(m1=[5,5,5,5],   gap=[.42,.42,.42],last=.80,ranged=False,moves=[(28,13),(8+2*8,20),(22,15),(20,23)]),      # 5 per M1 (7 in her field)
 'Kamo':   dict(m1=[6,6,7,13],  gap=[.38,.38,.42],last=.46,ranged=True, reload=5,moves=[(26,11),(24,13),(10,16),(0,20)]),
 'Reggie': dict(m1=[5,5,6,12],  gap=[.42,.42,.44],last=.48,ranged=True, moves=[(18,12),(24,15),(26,16),(45,22)]),
 'Mai':    dict(m1=[6]*6,       gap=[.93]*5,last=.0,ranged=True, regen=True,moves=[(30*3*.5,20),(0,12),(45,35),(70,40)]),   # six shooter: one round back every .93 s
 'Ryu':    dict(m1=[6,6,7,13],  gap=[.46,.46,.50],last=.55,ranged=False,moves=[(24,10),(20,12),(33,15),(45,27)]),
 'Kashimo':dict(m1=[7,7,8,14],  gap=[.45,.43,.48],last=.50,ranged=False,moves=[(20,9),(18,12),(16,14),(20,18)]),
 'Choso':  dict(m1=[6,6,7,13],  gap=[.45,.45,.48],last=.50,ranged=False,moves=[(25,9),(26,14),(24,15),(24,27)]),
 'Mecha':  dict(m1=[7,7,8,14],  gap=[.48,.48,.53],last=.60,ranged=False,moves=[(24,10),(24,14),(24,16),(59,28)]),
}
def m1dps(k):
    if k.get('regen'): return 6/.93*1.15          # 15% gold rounds x2
    t=sum(k['gap'])+k['last']+k.get('reload',1.15); return sum(k['m1'])/t
def movedps(k): return sum(d/c for d,c in k['moves'])
if __name__=='__main__':
    for n,k in K.items(): print(f"{n:8s} M1 {sum(k['m1']) if not k.get('regen') else 6:5.1f} raw per combo, {m1dps(k):5.1f}/s   moves {movedps(k):4.1f}/s   together {m1dps(k)+movedps(k):4.1f}/s")
    a=[m1dps(k) for k in K.values()]; b=[movedps(k) for k in K.values()]; print('average',sum(a)/len(a),sum(b)/len(b))
