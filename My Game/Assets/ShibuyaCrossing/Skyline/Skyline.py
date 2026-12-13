import bpy,json,random,os
from math import *
from mathutils import Vector,Euler
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
random.seed(831)
pick=random.choice
rows=[]; mats={};groups={}
def box(k,x,y,z,w,h,d,c,a=0,l=0,label=''):
 rows.append([k,*[round(v,3) for v in (x,y,z,w,h,d,a)],c,l,label])
 if k not in groups: groups[k]=[[],[],[]]
 vs,fs,ms=groups[k];i=len(vs)
 R=Euler((0,0,radians(a))).to_matrix()
 for j in range(8):
  vs.append(Vector((x,-z,y))+R@Vector(((j%2-.5)*w,((j>>1)%2-.5)*d,(j//4-.5)*h)))
 for face in [(0,2,3,1),(4,5,7,6),(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6)]:
  fs.append([i+n for n in face]);ms.append((c,l))
def mat(c,l):
 if (c,l) in mats:return mats[c,l]
 m=bpy.data.materials.new(c+str(l));m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF')
 col=tuple((b/255)**2.2 for b in bytes.fromhex(c))+(1,)
 m.diffuse_color=col;p.inputs['Base Color'].default_value=col
 p.inputs['Emission Color'].default_value=col;p.inputs['Emission Strength'].default_value=[.18,2.5,5][l]
 mats[c,l]=m;return m
box('Ground',0,-1,0,540,2,540,'1c2432')
for a in [0,90]:
 def road(x,z,w,d,c='c4d1df'):
  box('Paint',x if a==0 else z,.042 if a else .02,z if a==0 else -x,w,.03,d,c,a)
 for t in [-1,1]:
  for j in range(-10,11):road(2.6*j,42*t,1.42,11)
  for j in range(12):
   for i in (-13,13):road(i,t*(55+12*j),.32,6)
  road(0,t*130,.35,160,'e1af5e')
  for i in [-24,24]:road(i,t*130,.35,160)
for i in range(-15,16):
 box('Paint',i*2,.07,i*2,1.55,.04,12,'d3deec',-45)
palette=['52b9fe','e65579','f5994d','7369ed','23c9b2','cd4055']
words=['渋谷  08','K I R I','深夜','NEO / 24','月 光','SORA','東京','CINEMA','駅 前','H I K A R I']
names=['Lantern Alley','Parking Deck','Brick Archives','Koyo Hotel','Resonance','Terrace House','Panorama','Capsule Works','Print Factory','Garden Steps','Glass Needle','Minami School','West Station','Sports Hall','The Stack','Sunrise Flats','Piano House','Waterworks','Double Helix','Theatre Nine','Radio House','Seibu Clinic','Blue Court','Orion']
def tower(x,z,w,d,h,a=0):
 i=[(-1,-1),(-1,1),(1,-1),(1,1)].index((x//abs(x),z//abs(z)))*6+[(0,0),(0,1),(0,2),(1,0),(1,1),(2,0)].index(((abs(x)-60)//64,(abs(z)-60)//64))
 k=names[i]
 ink='121927';steel='485669';stone='838498';wood='754039';gold='ffc077';ice='71d5f7';red='ea4853';jade='4bd0ae'
 def b(u,y,v,W,H,D,c,l=0,t='',r=0):
  co,si=cos(radians(a)),sin(radians(a))
  box(k,x+u*co+v*si,y,z-u*si+v*co,W,H,D,c,a+r,l,t)
 def unit(u,v,W,D,y,H,c,mode='',spacing=6,glow=gold):
  b(u,y+H/2,v,W,H,D,c)
  for side,L in enumerate([W,D]):
   def f(p,h,w,d,col,light=0,q=.21,depth=.38):
    if side:b(u-W/2-q,h,v-p,w,d,depth,col,light,'',90)
    else:b(u+p,h,v-D/2-q,w,d,depth,col,light)
   if mode=='fin':
    for p in range(2,int(L),4):f(p-L/2,y+H/2,1.1,H,steel,0,.72,1.6)
   for j in range(1,int(H/spacing)+1):
    Y=y+j*spacing-spacing*.47
    if mode in ['grid','brick','pod']:
     n=int(L/(5 if mode=='grid' else 8))
     for g in range(n):
      light=random.random()<.32
      f(L*((g+.5)/n-.5),Y,2.4 if mode=='brick' else L/n*.69,spacing*.57,glow if light else ink,int(light))
    elif mode in ['band','rail','deck','fin']:
     f(0,Y,L-1.1,spacing*.59,ink if mode=='deck' else pick(['344458','223248',glow]),int(mode!='deck' and j%4==1))
     if mode in ['rail','deck']:f(0,Y-spacing*.31,L+.8,.74,stone,0,1.1,2.6)
     if mode=='rail':f(0,Y-.35,L,.22,steel,0,2.25)
 def sign(u,y,v,W,H,c,t,r=0):
  b(u,y,v,W,H,1,c,1,t,r)
 def shop(u,v,W,D,c,label):
  unit(u,v,W,D,0,11,ink)
  for j in range(5):
   b(u+W*(j-2)/5,4,v-D/2-.26,W/5-.45,7,.4,c,1)
   b(u-W/2-.26,4,v+D*(j-2)/5,.4,7,D/5-.45,c,1)
  b(u,8,v-1,W+2,.7,D+4,steel)
  sign(u,9.8,v-D/2-.6,W,2.8,'242535',label)
 def mast(u,v,y,h):
  b(u,y+h/2,v,.6,h,.6,stone);b(u,y+h,v,.9,.9,.9,red,1)
 def roundhouse(Y,H,R,N,c):
  for j in range(N):
   q=360*j/N
   b(-R*sin(radians(q)),Y+H/2,-R*cos(radians(q)),2*R*tan(pi/N)+.15,H,.9,c,0,'',q)
 if i==0:
  for j,(H,c,t) in enumerate([(25,'77372b','居酒屋'),(38,'524542','喫茶  月'),(30,'434560','本屋')]):
   u=j*16-16;shop(u,-3,15.8,39,'935832',t);unit(u,-3,15.8,39,11,H-11,c,'brick',6)
   for e in [0,1]:b(u,H+e*1.3,-3,18-3*e,1.3,42-3*e,ink)
   sign(u+5,H-6,-24,3,11,red if j!=1 else '3958a2',t[:2])
   for f in range(4):b(u+f*3.4-5,6.7,-25,1.4,2.1,1.3,red,1)
  for j in range(5):b(-25,6,-19+j*7,2.1,4,3.7,'cb6133',1)
 elif i==1:
  unit(0,0,45,46,0,42,steel,'deck',6)
  for p in [-20,0,20]:b(p,21,-24,2,42,2,stone)
  sign(-15,36,-26,8,8,'1358ac','P')
 elif i==2:
  unit(0,0,42,39,0,55,'663330','brick',9)
  for y in (12,45,55):b(0,y,0,45,1,42,'a97c66')
  unit(-8,0,14,16,55,9,wood,'band')
 elif i==3:
  shop(0,0,46,45,'825335','KOYO  HOTEL');unit(-5,1,29,34,11,91,'583a42','grid',7)
  unit(14,-4,9,26,11,98,'a57452');sign(14,75,-18,6,42,'653830','K O Y O')
  for u in [-19,-16]:b(u,57,-17,.5,90,.6,gold,1)
 elif i==4:
  unit(0,0,46,46,0,18,steel,'band')
  for j in range(6):
   b(0,24+j*12,0,31,12,31,'23344c',0,'',j*9)
   b(0,30+j*12,0,32,.65,32,ice,1,'',j*9)
 elif i==5:
  for j,H in enumerate([33,54,69]):unit(-16+16*j,0,15,42,0,H,['62575a','897763','4d4f50'][j],'rail',7)
 elif i==6:
  unit(0,0,32,32,0,78,ink)
  roundhouse(0,78,23,20,'1a3744')
  for j in range(20):
   q=18*j;si,co=sin(radians(q)),cos(radians(q))
   for y,H,c in [(6,9,'765437'),(25,16,'307884'),(54,19,'30416f')]:
    b(-23.6*si,y,-23.6*co,7.3,H,.4,c,1,'',q)
   b(-24*si,41,-24*co,.43,75,.42,steel,0,'',q)
  for y in [12,15,35,67,76]:roundhouse(y,1,24.4,20,'70dde9')
  sign(-17.7,54,-17.7,26,16,'205271','P A N O R A M A',45)
  sign(-17.7,25,-17.7,25,12,'924152','映画館',45)
  unit(0,0,21,21,78,9,'254052','band')
 elif i==7:
  unit(0,0,24,24,0,80,steel)
  for j in range(10):
   for g in range(4):
    u=g*9-13.5;v=-14-random.randrange(4);y=j*7+4
    b(u,y,v,8.6,6.6,12,stone);b(u,y,v-6.2,5,4,.45,pick([ink,ink,'648187']),1)
 elif i==8:
  unit(0,0,50,44,0,24,'564847','band',9)
  for u in range(-18,19,12):b(u,27,0,8,6,43,steel)
  for u in [14,20]:mast(u,7,24,34);b(u,38,7,4,31,4,wood)
 elif i==9:
  for j in range(6):
   unit(0,j*3,42,48-j*6,j*10,10,'606768','band',8)
   b(0,j*10+10,j*6-23,40,1.8,2,'224c42')
 elif i==10:
  unit(0,0,26,31,0,121,'17394d','fin',9,ice)
  unit(0,0,16,23,121,14,'396478','band');mast(0,0,135,19)
 elif i==11:
  unit(0,0,48,31,0,36,'897965','grid',9)
  unit(13,-13,15,13,0,51,'796253','brick',8)
  sign(13,46,-20.5,10,5,'233452','学院')
 elif i==12:
  shop(0,0,51,48,'426279','渋谷駅     WEST  EXIT')
  unit(0,0,51,48,11,13,'405866','band',10)
  for j in range(11):
   b(j*4.8-24,18,-25,.7,16,3,'9ba5ab')
   b(-26,18,j*4.5-22,3,16,.7,'9ba5ab')
  b(0,25,0,56,1.6,54,stone);b(0,26,0,55,.55,53,jade,1)
  unit(6,6,33,30,26,9,steel,'band')
  sign(-27.6,18,0,33,6,'1d514c','SHIBUYA   /   渋谷',90)
  sign(-12,31,-23,24,9,'165a55','渋谷駅')
 elif i==13:
  unit(0,0,46,48,0,28,'363649','band',11)
  for j in range(-5,6):b(j*4.5,29+sqrt(25-j*j)*1.7,0,4.6,3,50,stone)
  sign(0,18,-25,32,10,'5b4468','ARENA')
 elif i==14:
  for j in range(5):unit((-1)**j*5,0,34,40,j*15,15,[steel,'3c4e59'][j%2],'band',7,ice)
 elif i==15:
  unit(0,4,47,28,0,75,'795c4a','rail',6)
  unit(17,-12,11,14,0,79,wood,'pod',7)
  for p in [-20,-5,9]:b(p,37,-12,1.5,74,3,stone)
 elif i==16:
  unit(0,0,44,40,0,92,ink,'band',9)
  for j in range(11):
   H=55+4*j;b(4*j-20,H/2,-21,2,H,2,stone)
 elif i==17:
  unit(0,0,38,38,0,32,steel,'brick',7)
  for j in [-1,1]:
   b(j*10,42,0,14,19,14,'467281')
   for y in [34,46,52]:b(j*10,y,0,15,1,15,ink)
 elif i==18:
  shop(0,0,48,47,'64425d','MAISON    /    08')
  unit(0,0,48,47,11,17,'282038','band',7)
  for j in [-1,1]:
   H=72+13*j;unit(j*12,0,19,35,28,H,'27243f','fin',8,'9471a9')
   b(j*12,28+H,0,20,1,36,'ec75ba',1)
  b(0,72,0,38,7,16,'765480')
  sign(-11,42,-20,18,24,'89406d','M  /  08')
  sign(-25,20,0,41,11,'65418f','MAISON    08',90)
  for j in range(6):b(-25,11+j*1.4,18,.55,.48,9,'ec75ba',1)
 elif i==19:
  unit(0,0,43,43,0,43,'52283c','brick',9)
  for j in range(4):b(0,9+j*1.6,-22,46-j*2,1,7,red if j%2 else gold,1)
  sign(0,23,-23,34,14,'8c3046','劇場  09')
 elif i==20:
  unit(0,0,40,41,0,63,'414a5b','band',7)
  for j in range(4):unit(0,0,24-j*5,24-j*5,63+11*j,11,'7c3844' if j%2==0 else stone)
  mast(0,0,107,22)
 elif i==21:
  unit(0,0,42,32,0,58,'6c8191','grid',7,ice)
  unit(0,-16,14,10,0,66,'2a4655','band',8)
  sign(0,48,-22,9,13,'278487','医療')
 elif i==22:
  for j in [-1,1]:unit(j*16,0,14,47,0,84,'254963','pod',8,ice)
  for y in [18,48,76]:unit(0,6,20,21,y,7,'4a7388','band')
 else:
  unit(0,0,39,41,0,90,'262944','grid',8)
  for j in range(5):b(0,92+j*3,0,38-j*6,3,40-j*6,steel if j%2==0 else ink)
  mast(0,0,107,12)

# Retain the individual street-level shopfronts. Build a recessed office or hotel shaft above each.
oldbox=box
def box(k,x,y,z,w,h,d,c,a=0,l=0,label=''):
 if k in names:
  if y-h/2>=24 or (label and y+h/2>24):return
  top=min(24,y+h/2)
  y,h=(top+y-h/2)/2,top-y+h/2
 oldbox(k,x,y,z,w,h,d,c,a,l,label)
street=tower
def tower(x,z,w,d,h,a=0):
 street(x,z,w,d,h,a)
 sector=[(-1,-1),(-1,1),(1,-1),(1,1)].index((x//abs(x),z//abs(z)))
 lot=[(0,0),(0,1),(0,2),(1,0),(1,1),(2,0)].index(((abs(x)-60)//64,(abs(z)-60)//64))
 i=sector*6+lot;k=names[i]
 H=[128,157,101,144,124,110,162,119,109,147,130,97,107,142,104,156,121,112,148,127,108,164,129,98][i]
 accent=['ff5477','64cfff','ffbd70','eab262','7bdfff','74e9d9','45dcff','ffc565','89c5fc','84daca','b7deff','ff8176','55ecc6','ed755e','80a6fa','ffbc71','bcabff','59cbff','e881ef','ff4956','70ccff','4eefdf','75aef9','faba61'][i]
 W,D=[(42,40),(36,45),(41,33),(34,39),(37,37),(44,31)][lot]
 if i==6:W=D=32
 dark=['24283b','16293d','242a38','182339'][i%4]
 def p(u,y,v,b,height,dep,col,lit=0,text='',r=0):
  co,si=cos(radians(a)),sin(radians(a))
  oldbox(k,x+u*co+v*si,y,z-u*si+v*co,b,height,dep,col,a+r,lit,text)
 def panel(side,u,y,out,b,height,dep,col,lit=0,text=''):
  if side:p(-out,y,-u,b,height,dep,col,lit,text,90)
  else:p(u,y,-out,b,height,dep,col,lit,text)
 p(0,22,0,47,6,46,dark)
 p(0,25,0,48,.7,47,'495668')
 p(0,24,0,47.4,.32,46.4,accent,1)
 start=25
 steps=[(1,0),(.78,5),(.62,7),(.86,4)][(i+sector)%4]
 cutoff,cut=steps
 for top,shrink in [(round(H*cutoff),0),(H,cut)]:
  if top<=start:continue
  A,B=W-shrink,D-shrink
  mid=(top+start)/2
  p(0,mid,0,A,top-start,B,dark)
  for side,(width,depth) in enumerate([(A,B),(B,A)]):
   n=[3,2,4,3,2][i%5]
   pitch=[5,6,5,7][(i+side)%4]
   for yy in range(start+3,top-1,pitch):
    for j in range(n):
     lit=random.random()<(.29 if lot!=4 else .18)
     color=pick(['af9472','708eaa','517594','b9c9cc'] if lit else ['1c344b','112135','253449','102036'])
     panel(side,width*((j+.5)/n-.5),yy,depth/2+.12,width/n-.54,pitch*.62,.22,color,int(lit))
   gap=[3,5,6,3.7,4][i%5]
   for j in range(1,int(width/gap)+1):
    offset=-width/2+j*width/(int(width/gap)+1)
    panel(side,offset,mid,depth/2+.5,.38 if i%3 else .78,top-start,1,'354358' if i%2 else '162536')
   if i%3==1:
    for yy in range(start+12,top,18):panel(side,0,yy,depth/2+.65,width,.55,1.6,'566779')
   panel(side,-width/2+.2,mid,depth/2+.68,.46,top-start,1,accent,1)
   if i%3==0:panel(side,width/2-.2,mid,depth/2+.68,.32,top-start,.85,accent,1)
  p(0,top,0,A+1,.8,B+1,accent,1)
  start=top
 p(1,H+3,0,W*.51,6,D*.58,'293346')
 for j in range(i%3):
  p(-4+j*6,H+8,0,.42,12,.42,'475868');p(-4+j*6,H+14,0,.85,.85,.85,'ff3448',1)
 # commercial boards face the roads, with outriggers attached back to the shaft
 for side in [0,1]:
  width,depth=(W,D) if not side else (D,W)
  if lot==4:continue
  if lot==0 or side==i%2:
   y=40+(i*7+side*11)%17
   bw=width*.89
   bh=[18,26,22,17][(i+side)%4]
   panel(side,0,y,depth/2+1.9,bw+1.2,bh+1.3,2.3,'101622')
   panel(side,0,y,depth/2+3.2,bw,bh,.35,'151823',0,'AD'+str((i*3+side)%13))
   panel(side,0,y-bh/2-1,depth/2+2.9,bw+.6,.37,.6,accent,1)
  if lot in [0,1,3]:
   u=width*.49*(1 if side else -1)
   panel(side,u,33,depth/2+4,5.7,30,3,'152535')
   panel(side,u,33,depth/2+5.6,5,29,.4,accent,1,'V'+str((i+side*3)%11))
  if lot==0 and not side or lot==1 and side:
   for u in [-9,9]:panel(side,u,H+6,(B if not side else A)/2-1,1,13,1,'62687c')
   panel(side,0,H+11,(B if not side else A)/2,29,14,1,'14192b',0,'AD'+str((i+7)%13))

for X in (-1,1):
 for Z in (-1,1):
  for i in range(3):
   for j in range(3):
    x,z=60+i*64,60+j*64
    if hypot(x,z)>222:continue
    box('Pavement',X*x,.23,Z*z,61,.46,61,'505969')
    tower(X*x,Z*z,48,48,random.randrange(66,116) if i+j<2 else random.randrange(76,140),{(1,1):0,(-1,1):-90,(-1,-1):180,(1,-1):90}[X,Z])
  x,z=X*32,Z*32
  box('Signals',x,7,z,.55,14,.55,'161a24')
  box('Signals',x,14,z,4,1.6,1.5,'111823')
  box('Signals',x-X,14,z-Z*.8,.95,.95,.2,'ff334d',0,2)
  for j in range(4):
   for u,v in [(31,48+j*32),(48+j*32,31)]:
    box('Lamp',X*u,8,Z*v,.38,16,.38,'111825')
    box('Lamp',X*u,16,Z*v,2,.6,2,'ffe7bc',0,2)
for j in range(48):
 a=2*pi*j/48
 H=random.randrange(42,115)
 R=239
 box('Horizon',R*sin(a),H/2,R*cos(a),32,H,16,pick(['121b2d','202a39','293444']),degrees(a))
 for y in range(8,H,9):
  W=random.randrange(6,27)
  box('Horizon',230*sin(a),y,230*cos(a),W,2,.5,pick(['405773','665442','21283a']),degrees(a),int(random.random()<.46))
for k,(vs,fs,ms) in groups.items():
 mesh=bpy.data.meshes.new(k);mesh.from_pydata(vs,[],fs);o=bpy.data.objects.new(k,mesh);s.collection.objects.link(o)
 ids={}
 for p,m in zip(mesh.polygons,ms):
  if m not in ids:ids[m]=len(ids);mesh.materials.append(mat(*m))
  p.material_index=ids[m]
json.dump(rows,open('work/v4.json','w'),ensure_ascii=False,separators=(',',':'))
bpy.ops.mesh.primitive_uv_sphere_add(segments=72,ring_count=40,radius=270)
v=bpy.context.object;v.name='City Veil';v.data.materials.append(mat('050812',0))
bpy.ops.object.shade_smooth()
for loc in [(-30,-45,55),(32,48,45),(45,-44,42),(-55,35,52)]:
 bpy.ops.object.light_add(type='POINT',location=loc);o=bpy.context.object;o.data.energy=49000;o.data.color=(.44,.67,1);o.data.shadow_soft_size=12
bpy.ops.object.camera_add(location=(8,11,116))
cam=s.camera=bpy.context.object;cam.data.lens=20;cam.rotation_euler=(Vector((0,-65,66))-cam.location).to_track_quat('-Z','Y').to_euler()
for ob in s.objects:
 ob.location*=1.35
 if ob.type=='MESH':ob.scale*=1.35
 if ob.type=='LIGHT':ob.data.energy*=1.8225
s.render.engine='CYCLES';s.cycles.samples=5;s.cycles.use_denoising=True;s.render.resolution_x=960;s.render.resolution_y=600
s.render.filepath=os.path.abspath('outputs/Skyline.png')
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('outputs/Skyline.blend'))
bpy.ops.render.render(write_still=True)





