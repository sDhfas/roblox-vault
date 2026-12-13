import bpy,sys,json
from pathlib import Path
base=Path(__file__).parent
sys.path.insert(0,str(base))
import r6_anim as A
A.build("Mai motion polish")
s=bpy.context.scene
s.render.fps=60
s.frame_start=0
start=0
out={}
for name,clip in json.load(open(base/'baked_mai.json')).items():
 if name=='KamoReload':continue
 src=clip['frames']
 n=len(src)-1
 loop=clip['loop']
 # Symmetric smoothing, bounded to preserve the original silhouette.
 def fetch(i,j):
  if loop:
   if i%n==0:return (src[0][j]+src[-1][j])/2
   return src[i%n][j]
  return src[max(0,min(n,i))][j]
 def point(i,j):
  v=fetch(i,j)
  if not loop and (i<=0 or i>=n):return v
  cap=.028 if 3<=j<=5 else (6 if 9<=j<15 else 2.5)
  d=sum(w*(fetch(i+k,j)-v) for k,w in [(-2,.035),(-1,.21),(1,.21),(2,.035)])
  return v+max(-cap,min(cap,d))
 def tangent(a,b):
  return 2*a*b/(a+b) if a*b>0 else 0
 def sample(i,j):
  a,b,c,d=[point(i//2+k,j) for k in (-1,0,1,2)]
  if i%2==0:return b
  return (b+c)/2+(tangent(b-a,c-b)-tangent(c-b,d-c))/8
 rows=[]
 s.timeline_markers.new(name,frame=start)
 for i in range(2*n+1):
  row=[sample(i,j) for j in range(21)]
  pose=dict(root=(*row[:3],tuple(row[3:6])))
  for j,k in enumerate(A.ORDER[1:]):pose[k]=tuple(row[6+3*j:9+3*j])
  A.key(start+i,pose,'lin')
  rows.append([round(x,3 if 3<=j<=5 else 2) for j,x in enumerate(row)])
 if loop:assert rows[0]==rows[-1]
 out[name]=rows
 start+=len(rows)+14
s.frame_end=start-15
s.frame_set(0)
s.camera.location=A.B(-6,4,-9)
s.camera.rotation_euler=(A.B(0,2.6,0)-s.camera.location).to_track_quat('-Z','Y').to_euler()
s.render.engine='CYCLES';s.cycles.samples=8;s.cycles.use_denoising=False
s.render.resolution_percentage=55
target=Path(sys.argv[-1])
json.dump(out,open(base/'mai_polish.json','w'))
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(target/'Mai-motion.blend'))
A.render_strip([0,5,12,36,42,59,89,93,101],str(target.parent/'work'),'mai',(-6,4,-9),(0,2.7,0))

