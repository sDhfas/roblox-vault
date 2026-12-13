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
def tower(x,z,w,d,h,a=0):
 col=pick(['263449','384157','203248','323043','424659'])
 def put(k,u,y,v,W,H,D,c,l=0,label='',r=0):
  b=radians(a)
  box(k,x+u*cos(b)+v*sin(b),y,z-u*sin(b)+v*cos(b),W,H,D,c,a+r,l,label)
 put('Towers',0,h/2,0,w,h,d,col)
 put('Crown',0,h+.65,0,w+1,1.3,d+1,'556176')
 put('Crown',-w*.18,h+3,0,w*.36,6,d*.43,'313948')
 for side in [0,1]:
  W,D=(w,d) if not side else (d,w)
  def front(k,u,y,q,b,H,c,l=0,label=''):
   put(k,u if not side else -D/2-q,y,-D/2-q if not side else -u,b,H,.32,c,l,label,90*side)
  front('Glass',0,6,.25,W-2,10,'c18c54',1)
  front('Trim',0,12,.6,W,2,'121c2c')
  for j in range(1,7):front('Trim',W*(j/7-.5),6,.54,.55,10,'161e32')
  for j in range(16,h-2,6):
   for f in [-1,1]:
    front('Windows',W*.23*f,j,.24,W*.425,2.8,pick(['101d34','182539','597a94','edb874','9cd3e9']),int(random.random()<.34))
  if abs(x)+abs(z)<225:
   for j in range(-3,4):front('Trim',W*j/8,h/2+6,.55,.44,h-12,'131d31')
   front('Signs',0,h*.69,1,W*.88,18,pick(palette),1,pick(words))
   front('Signs',0,12,1,W*.72,3.6,'243961',0,pick(words))
   front('Signs',W*.422,27,1,5,21,pick(palette),1,'カフェ')
   front('Trim',0,h*.69-10,1,W*.95,.6,'83e5ff',2)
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
tower(0,114,32,34,97)
for j in range(24):
 a=2*pi*j/24
 box('Skyline',223*sin(a),32,223*cos(a),59,64,20,'121b2d',degrees(a))
 for h in range(8,62,8):box('Windows',211*sin(a),h,211*cos(a),46,2,1,pick(['466383','8b755b','223042']),degrees(a),1)
for k,(vs,fs,ms) in groups.items():
 mesh=bpy.data.meshes.new(k);mesh.from_pydata(vs,[],fs);o=bpy.data.objects.new(k,mesh);s.collection.objects.link(o)
 ids={}
 for p,m in zip(mesh.polygons,ms):
  if m not in ids:ids[m]=len(ids);mesh.materials.append(mat(*m))
  p.material_index=ids[m]
json.dump(rows,open('work/blocks.json','w'),ensure_ascii=False,separators=(',',':'))
bpy.ops.mesh.primitive_uv_sphere_add(segments=72,ring_count=40,radius=270)
v=bpy.context.object;v.name='City Veil';v.data.materials.append(mat('050812',0))
bpy.ops.object.shade_smooth()
for loc in [(-30,-45,55),(32,48,45),(45,-44,42),(-55,35,52)]:
 bpy.ops.object.light_add(type='POINT',location=loc);o=bpy.context.object;o.data.energy=49000;o.data.color=(.44,.67,1);o.data.shadow_soft_size=12
bpy.ops.object.camera_add(location=(23,-62,100))
cam=s.camera=bpy.context.object;cam.data.lens=27;cam.rotation_euler=(Vector((0,0,9))-cam.location).to_track_quat('-Z','Y').to_euler()
s.render.engine='CYCLES';s.cycles.samples=5;s.cycles.use_denoising=True;s.render.resolution_x=960;s.render.resolution_y=600
s.render.filepath=os.path.abspath('outputs/Shibuya.png')
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('outputs/Shibuya.blend'))
bpy.ops.render.render(write_still=True)

