exec(open('export_all.py').read().split("sets={}")[0])
import a_foot
sets={}
def add(s,name,g): sets.setdefault(s,[]).append((name,*g))
S="FugaFire5"
for i in range(6): add(S,"Foot_%d"%(i+1),build(lambda:a_foot.spire(i/6))); add(S,"Skirt_%d"%(i+1),build(lambda:a_foot.skirt(i/6)))
for i,e in enumerate((.08,.32,.6,.84)): add(S,"Rays_%d"%(i+1),build(lambda:a_foot.rays(e)))
man=json.load(open("manifest.json"))
for s,L in sets.items():
    ms=[dict(name="REF",p=REF[0],f=REF[1],color=np.ones((8,3)))]; t=0
    for n,p,f,c in L: ms.append(dict(name=n,p=p,f=f,color=c)); t+=len(f); man[n]=dict(c=((p.min(0)+p.max(0))/2).round(4).tolist(),s=(p.max(0)-p.min(0)).round(4).tolist(),t=len(f),set=s)
    glb("/mnt/user-data/outputs/fire/%s.glb"%s,ms); print(s,len(L),"meshes",t,"tris",os.path.getsize("/mnt/user-data/outputs/fire/%s.glb"%s)//1024,"KB","max",max(len(f) for _,p,f,c in L))
json.dump(man,open("manifest.json","w"))
