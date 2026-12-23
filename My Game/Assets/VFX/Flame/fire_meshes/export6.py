exec(open('export_all.py').read().split("sets={}")[0])
import a_beam
NE.update(yellow=(206,122,63),maroon=(76,34,31),ink=(24,20,22))
sets={}
def add(s,name,g): sets.setdefault(s,[]).append((name,*g))
S="FugaFire6"
for i in range(4): add(S,"Beam_%d"%(i+1),build(lambda:a_beam.beam(i,False)))
for i in range(4): add(S,"Beam_%d"%(i+5),build(lambda:a_beam.beam(i,True)))
for i in range(2): add(S,"Lines_%d"%(i+1),build(lambda:a_beam.lines(i)))
for i in range(3): add(S,"Shaft_%d"%(i+1),build(lambda:a_beam.shafts(i)))
for i in range(6): add(S,"Foot_%d"%(i+1),build(lambda:a_beam.foot(i/6)))
man=json.load(open("manifest.json"))
for s,L in sets.items():
    ms=[dict(name="REF",p=REF[0],f=REF[1],color=np.ones((8,3)))]; t=0
    for n,p,f,c in L: ms.append(dict(name=n,p=p,f=f,color=c)); t+=len(f); man[n]=dict(c=((p.min(0)+p.max(0))/2).round(4).tolist(),s=(p.max(0)-p.min(0)).round(4).tolist(),t=len(f),set=s)
    glb("%s.glb"%s,ms); print(s,len(L),"meshes",t,"tris",os.path.getsize("%s.glb"%s)//1024,"KB","max",max(len(f) for _,p,f,c in L))
json.dump(man,open("manifest.json","w"))
