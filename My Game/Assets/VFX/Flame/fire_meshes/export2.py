exec(open('export_all.py').read().split("sets={}")[0])
import a_whip,a_burst3,a_blaze2,a_rays
sets={}
def add(s,name,g): sets.setdefault(s,[]).append((name,*g))
S="FugaFire4"
for i,f in enumerate(a_whip.FR): add(S,"Whip_%d"%(i+1),build(lambda:a_whip.whip(f)))
for i,e in enumerate((.04,.11,.19,.29,.41,.55,.70,.85)): add(S,"Burst_%d"%(i+1),build(lambda:a_burst3.burst(e))); add(S,"BurstB_%d"%(i+1),build(lambda:a_burst3.burst(e,21,.3,-.3,.9)))
for i in range(6): add(S,"Blaze_%d"%(i+1),build(lambda:a_blaze2.blaze(i/6)))
for i,e in enumerate((.08,.32,.6,.84)): add(S,"Rays_%d"%(i+1),build(lambda:a_rays.rays(e)))
man=json.load(open("manifest.json"))
for s,L in sets.items():
    ms=[dict(name="REF",p=REF[0],f=REF[1],color=np.ones((8,3)))]; t=0
    for n,p,f,c in L: ms.append(dict(name=n,p=p,f=f,color=c)); t+=len(f); man[n]=dict(c=((p.min(0)+p.max(0))/2).round(4).tolist(),s=(p.max(0)-p.min(0)).round(4).tolist(),t=len(f),set=s)
    glb("/mnt/user-data/outputs/fire/%s.glb"%s,ms); print(s,len(L),"meshes",t,"tris",os.path.getsize("/mnt/user-data/outputs/fire/%s.glb"%s)//1024,"KB","max",max(len(f) for _,p,f,c in L))
json.dump(man,open("manifest.json","w"))
