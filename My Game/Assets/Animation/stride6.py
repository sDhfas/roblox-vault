import bpy,sys,json,math
from pathlib import Path
base=Path(__file__).parent
sys.path.insert(0,str(base))
import r6_anim as A
A.build("Stride")
sc=bpy.context.scene
sc.render.fps=30
# right leg and right arm pitches at 12 successive points in one cycle.
walk=[30,23,11,-3,-16,-28,-34,-29,-14,2,17,28]
run=[46,32,10,-16,-39,-52,-55,-42,-17,14,37,49]
wa=[-19,-21,-16,-7,7,20,27,29,23,13,0,-12]
ra=[-32,-36,-26,-7,19,43,57,60,50,28,4,-18]
def curve(a,t):
 i=int(t); u=t-i
 p,q,r,s=[a[j%len(a)] for j in range(i-1,i+3)]
 return q+.5*u*(r-p+u*(2*p-5*q+4*r-s+u*(3*(q-r)+s-p)))
data=[]
for fast in [0,1]:
 sc.timeline_markers.new(['Walk','Sprint'][fast],frame=fast*25)
 rows=[]
 for i in range(25):
  t=i/2; phase=t*math.pi/6
  l=run if fast else walk
  a=ra if fast else wa
  yaw=(4.3 if fast else 5.6)*math.cos(phase-.23)
  roll=(-.75 if fast else -1.25)*math.sin(phase)
  x=(.028 if fast else .063)*math.sin(phase)
  y=curve([.015,-.062,-.074,-.032,.025,.052] if fast else [-.087,-.105,-.064,-.012,-.007,-.033],t)
  pitch=(-13 if fast else -3.7)+.48*math.sin(2*phase-.5)
  pose=dict(root=(pitch,yaw,roll,(x,y,0)),neck=(-pitch*.8,-yaw*.91,-roll*.76),
   rarm=(curve(a,t),0,5),larm=(curve(a,t+6),0,-5),rleg=(curve(l,t),0,0),lleg=(curve(l,t+6),0,0))
  f=fast*25+i
  A.key(f,pose,'lin')
  sampled=A.sample(f)
  row=sampled['root'][:5]+[sampled[k][0] for k in ('rarm','larm','rleg','lleg')]
  rows.append([round(x,4) for x in row])
 assert rows[-1]==rows[0]
 data.append(rows[:-1])
sc.frame_start=0;sc.frame_end=23
sc.frame_set(0)
sc.camera.location=A.B(-8,4,-7)
sc.camera.rotation_euler=(A.B(0,2.7,0)-sc.camera.location).to_track_quat('-Z','Y').to_euler()
sc.render.engine='CYCLES';sc.cycles.samples=8;sc.cycles.use_denoising=False
sc.render.resolution_percentage=55
out=Path(sys.argv[-1])
json.dump(data,open(base/'stride6.json','w'))
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Stride.blend'))
A.render_strip([0,6,12,25,31,37,41,43,45],str(out.parent/'work'),'stride',(-9,4,-5),(0,2.7,0))

