import bpy,json,os
from math import *
from mathutils import Vector,Matrix
rig=json.loads(r'''{"RightUpperLeg":{"RightKnee":[-0,-0.4491719603538513,-0.000021281741283019074],"RightHip":[-0,0.47139355540275576,-0.00006491500971606001],"size":[0.992843508720398,1.3629319667816163,0.9727016687393189]},"LeftLowerArm":{"LeftWrist":[0.00047913583694025874,-0.5321747660636902,7.6588956646666e-20],"LeftElbow":[0.00047913583694025874,0.27482420206069949,7.6588956646666e-20],"size":[1.0010666847229005,1.1175124645233155,1.0018666982650757]},"RightUpperArm":{"RightShoulder":[-0.5005340576171875,0.4189233183860779,8.957385944086127e-8],"RightElbow":[-5.966822413938644e-7,-0.3550090789794922,8.957385944086127e-8],"size":[1.0010666847229005,1.24159836769104,1.0018666982650757]},"Head":{"Neck":[0,-0.5758036375045776,0],"size":[1.1589776277542115,1.1820125579833985,1.1606383323669434]},"LowerTorso":{"Waist":[-1.1869741456393968e-7,0.20030122995376588,7.675203401196113e-20],"RightHip":[0.4978529214859009,-0.20024849474430085,-0.000019197339497623035],"Root":[-1.1869741456393968e-7,-0.20024849474430085,-0],"LeftHip":[-0.49785315990448,-0.20024849474430085,-0],"size":[1.9914121627807618,0.4006533920764923,1.003999948501587]},"RightHand":{"RightWrist":[3.520011659929878e-7,0.13157276809215547,6.128946949957026e-8],"size":[0.9842666387557983,0.3157655596733093,1.0282666683197022]},"HumanoidRootPart":{"Root":[0,-1,0],"size":[2,2,1]},"UpperTorso":{"Waist":[-5.7912103557100639e-8,-0.8490004539489746,1.1968612056989515e-7],"LeftShoulder":[-0.9716038703918457,0.5975129008293152,1.1968612056989515e-7],"RightShoulder":[0.9716038107872009,0.5975129008293152,1.1968612056989515e-7],"Neck":[-5.7912103557100639e-8,0.849033772945404,1.1968612056989515e-7],"size":[1.9432077407836915,1.6980316638946534,1.003999948501587]},"LeftUpperArm":{"LeftElbow":[0.0004797325236722827,-0.3548935651779175,8.957385944086127e-8],"LeftShoulder":[0.5005336999893189,0.4189233183860779,8.957385944086127e-8],"size":[1.0010666847229005,1.24159836769104,1.0018666982650757]},"RightLowerArm":{"RightWrist":[1.1933644827877289e-7,-0.5321747660636902,-6.875257658612605e-18],"RightElbow":[1.1933644827877289e-7,0.27470871806144717,7.6588956646666e-20],"size":[1.0010666847229005,1.1175124645233155,1.0018666982650757]},"LeftHand":{"LeftWrist":[0.0004714469250757247,0.13157276809215547,6.128946949957026e-8],"size":[0.9842666387557983,0.3157655596733093,1.0282666683197022]},"RightFoot":{"RightAnkle":[-0,0.10601531714200974,0.00007652934436919168],"size":[1.0088740587234498,0.3119938373565674,1.0010666847229005]},"LeftFoot":{"LeftAnkle":[-1.8040074678538077e-7,0.10601543635129929,-0.0000017241147816093872],"size":[1.0088740587234498,0.3119938373565674,1.0010666847229005]},"RightLowerLeg":{"RightAnkle":[-0,-0.5964863896369934,0.00007419446774292737],"RightKnee":[-0,0.4133589267730713,0.000024858549295458944],"size":[0.992843508720398,1.3006644248962403,0.9728000164031982]},"LeftUpperLeg":{"LeftKnee":[8.876712342953397e-8,-0.4493465721607208,-4.1741049017218759e-7],"LeftHip":[5.9178084654831767e-8,0.4713934361934662,-1.5945434483910504e-7],"size":[0.992843508720398,1.3629319667816163,0.9727016687393189]},"LeftLowerLeg":{"LeftKnee":[2.9589042327415883e-8,0.41318902373313906,-1.564851856983296e-7],"LeftAnkle":[-1.1835616930966353e-7,-0.5964863896369934,-0.000002153794639525586],"size":[0.992843508720398,1.3006644248962403,0.9728000164031982]}}''')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;sc.frame_start=0;sc.frame_end=190;sc.render.fps=30
links=[('HumanoidRootPart','LowerTorso','Root'),('LowerTorso','UpperTorso','Waist'),('UpperTorso','Head','Neck')]
for s in ['Right','Left']:
 for pa,ch,j in [('UpperTorso',s+'UpperArm','Shoulder'),(s+'UpperArm',s+'LowerArm','Elbow'),(s+'LowerArm',s+'Hand','Wrist'),('LowerTorso',s+'UpperLeg','Hip'),(s+'UpperLeg',s+'LowerLeg','Knee'),(s+'LowerLeg',s+'Foot','Ankle')]:links.append((pa,ch,s+j))
def B(p):return Vector((p[0],-p[2],p[1]))
def empty(n):
 o=bpy.data.objects.new(n,None);sc.collection.objects.link(o);o.empty_display_size=.15;return o
hr=empty('HumanoidRootPart');joints={}
for pa,ch,j in links:
 o=empty(j);o.parent=bpy.data.objects[pa];o.location=B(rig[pa][j]);o.rotation_mode='QUATERNION';joints[j]=o
 node=empty(ch);node.parent=o;node.location=-B(rig[ch][j])
 bpy.ops.mesh.primitive_cube_add(size=1)
 mesh=bpy.context.object;mesh.name=ch+' block';mesh.parent=node;mesh.location=(0,0,0);x,y,z=rig[ch]['size'];mesh.scale=(x,z,y)
 mod=mesh.modifiers.new('Soft corners','BEVEL');mod.width=.115;mod.segments=3
 mat=bpy.data.materials.new(ch);mat.diffuse_color=((1,.71,.42,1) if ch=='Head' or 'Arm' in ch or 'Hand' in ch else (.12,.14,.21,1) if 'Foot' in ch else (.93,.91,.87,1));mesh.data.materials.append(mat)
def smooth(x):
 x=min(1,max(0,x));return x*x*(3-2*x)
rows=[]
for f in range(191):
 t=min(6,f/18);q=t%1;ph=t*pi
 e=smooth(t)*smooth(6-t)
 D=1.65*(t*t/2 if t<1 else 5-(6-t)**2/2 if t>5 else t-.5)
 settle=smooth((f-102)/20);chin=smooth((f-122)/30)-smooth((f-156)/22)
 breath=sin(f*.083)
 sy=sin(ph)*e
 y=3.1924-.092-.162*cos(ph)**2*e-.035*exp(-((f-111)/4)**2)+.014*breath
 x=-.106*sy-.09*settle
 hr.location=B((0,3.1924,-D));hr.keyframe_insert('location',frame=f)
 rot={'Root':(0,0,0),'Waist':(-4+5*settle+.8*breath,7*cos(ph-.23)*e+14*settle,-3*sy-2*settle),'Neck':(-6+3*settle+9*chin,-6*cos(ph-.48)*e-15*settle,3+3*chin+sy)}
 for side,s in [('Right',1),('Left',-1)]:
  lag=cos(ph-.45)*e*s
  rot[side+'Shoulder']=(-10-15*lag+3*settle*s,-3*s,(9+1.6*breath+2*lag)*s)
  rot[side+'Elbow']=(13+6*lag+3*sin(ph-.92)*e*s+1.5*breath,0,0)
  rot[side+'Wrist']=(-5+5*cos(ph-.9)*s*e,0,-3*s)
  travel=0;lift=0;toe=0
  for k in range(0 if s==1 else 1,6,2):
   u=min(1,max(0,t-k));travel+=(min(k+1,5)-max(k-1,0))*1.65*smooth(u)
   lift+=.245*sin(pi*u)**2;toe+=-17*sin(2*pi*u)*sin(pi*u)
  a,b=.92057,1.00985
  dz=travel-D;dy=y-1-.262-lift
  knee=acos(max(-1,min(1,(dy*dy+dz*dz-a*a-b*b)/(2*a*b))))
  hip=atan2(dz,dy)+atan2(b*sin(knee),a+b*cos(knee))
  rot[side+'Hip']=(degrees(hip),0,degrees(atan2(-x+s*.068,dy)))
  rot[side+'Knee']=(-degrees(knee),0,0)
  rot[side+'Ankle']=(degrees(knee-hip)+toe,0,-rot[side+'Hip'][2])
 o=joints['Root'];o.location=B((x,-1+y-3.1924,0));o.keyframe_insert('location',frame=f)
 row=[x,y-3.1924]
 for _,ch,j in links:
  rx,ry,rz=map(radians,rot[j])
  o=joints[j];o.rotation_quaternion=(Matrix.Rotation(rx,3,'X')@Matrix.Rotation(ry,3,'Z')@Matrix.Rotation(-rz,3,'Y')).to_quaternion();o.keyframe_insert('rotation_quaternion',frame=f)
  row.extend(rot[j])
 if f%2==0:rows.append([round(v,4) for v in row])
for f,label in [(18,'Breach'),(54,'Ink drains'),(108,'Plant'),(152,'Chin lift'),(181,'Stare')]:sc.timeline_markers.new(label,frame=f)
sc.frame_set(45)
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  v=area.spaces.active;v.overlay.show_overlays=False;v.shading.color_type='MATERIAL';v.region_3d.view_location=(0,4,3);v.region_3d.view_distance=10;v.region_3d.view_rotation=Vector((3,-10,-1)).to_track_quat('-Z','Y')
json.dump([links,rows],open('work/r15.json','w'))
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('outputs/VeilR15.blend'))
