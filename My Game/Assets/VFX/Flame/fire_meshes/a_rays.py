from strand import *
def rays(e,seed=17,J=34):
    """hard spikes of light thrown out of the impact, upper half. e 0..1. reach 1"""
    m=Mesh(); g=np.random.default_rng(seed); s=np.linspace(0,1,6)
    for j in range(J):
        z=abs(g.uniform(0,1))**1.25-.01; a=j*2.39996+g.uniform(-.3,.3); h=math.sqrt(max(0,1-z*z)); d=np.array([h*math.cos(a),z,h*math.sin(a)]); L=g.uniform(.55,1.) ; r0=L*(.06+.86*e**1.3); r1=L*(.45+.55*min(1,e*2.2))
        if r1-r0<.03: continue
        w=g.uniform(.012,.040)*(1-e**2)*(1.5 if j%7==0 else 1); prof=np.sin(np.clip(s**1.5,.02,.985)*np.pi)**.8; prof[-1]=prof[0]=.02; q=nrm(np.cross(d,[.3,.9,.2]))
        T=Tongue(d*(r0+(r1-r0)*s)[:,None],w*prof,w*prof,side=q); T.hull(m,C[("white","cream","gold","white","amber")[j%5]],0.,4); T.hull(m,C[("amber","ember","red")[j%3]],w*.45,4,True)
    return m
if __name__=="__main__": save("a_rays.jpg",np.hstack([render(parts_of(rays(e)),W=420,H=300,scale=190,center=(0,.45,0),pitch=.1) for e in (.08,.32,.6,.84)])); print([rays(e).tris() for e in (.08,.32,.6,.84)])
