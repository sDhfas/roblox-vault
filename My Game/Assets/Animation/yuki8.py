import bpy,sys,os,json
from pathlib import Path
base=Path(__file__).parent
sys.path.insert(0,str(base))
import combos5 as V, r6_anim as A,r6_ik as K
from combos4 import Seq,W
A.build('Yuki M1 v8')
s=Seq()
def key(f,r,p,l,a,h,mode="auto",**feet):
 s.k(f/30,mode,root=r,p=p,la=W(*l),ra=W(*a),head=h,**feet)
# Shoulder-height hook with a flat sweep.
key(1.6,(-7,22,3),(-.12,-.12,.08),(-.12,-.62,-.76),(.68,.06,-.71),(-4,4),lf=(-.68,0,-.18),rf=(.65,0,.14))
key(3,(-9,43,6),(-.22,-.23,.21),(-.49,-.84,-.25),(.83,-.09,-.54),(-5,8),'stop',lf=(-.7,0,-.47),rf=(.68,0,.31))
key(4,(-10,24,4),(-.13,-.18,.09),(.03,-1,-.09),(.72,.1,-.62),(-5,6))
key(5,(-12,-11,-1),(.08,-.18,-.4),(.77,-.68,.01),(.07,.34,-.89),(-5,0),rf=(.69,.08,.04))
key(6,(-14,-39,-4),(.24,-.2,-.85),(1,.28,.04),(-.49,.32,-.76),(-5,-8),'sharp',lf=(-.68,0,-.87),rf=(.72,.12,-.1))
key(7.6,(-16,-53,-5),(.31,-.24,-.96),(.77,.69,.02),(-.57,.39,-.69),(-6,-12))
key(9.5,(-17,-51,-4),(.3,-.26,-.93),(.75,.71,-.04),(-.58,.4,-.7),(-7,-13))
key(12,(-18,-39,-1),(.23,-.28,-.67),(.79,.34,-.46),(-.41,.49,-.76),(-9,-11),rf=(.73,0,.02))
# Coil the right side while the left shoulder is still forward.
key(14,(-16,-38,1),(.22,-.24,-.42),(.69,.11,-.69),(-.38,.69,-.64),(-7,-9),lf=(-.72,0,-.75))
key(16.5,(-20,-55,-10),(.34,-.4,-.19),(.8,.16,-.49),(-.58,.84,-.18),(-9,-13),'stop',rf=(.74,0,.25))
key(18,(-24,-29,-7),(.21,-.42,-.32),(.62,-.21,-.72),(.02,1,-.13),(-9,-10))
key(19,(-21,10,6),(-.12,-.36,-.68),(-.06,-.41,-.89),(.78,.67,-.16),(-7,1),rf=(.74,.14,-.41))
key(20,(-15,44,11),(-.32,-.25,-1.03),(-.62,-.34,-.65),(1,-.32,-.16),(-5,10),'sharp',rf=(.73,0,-1.17),lf=(-.7,.13,.04))
key(21.6,(-10,59,14),(-.39,-.21,-1.09),(-.7,-.29,-.64),(.77,-.67,-.14),(-5,16))
key(23.5,(-9,56,13),(-.37,-.2,-1.04),(-.64,-.32,-.68),(.73,-.71,-.19),(-4,17))
key(26,(-7,31,6),(-.18,-.15,-.53),(-.18,-.43,-.88),(.81,-.24,-.49),(-3,8),rf=(.67,0,-.67),lf=(-.68,0,-.04))
key(28,(-8,14,1),(-.06,-.12,-.22),(.27,-.41,-.87),(.7,.17,-.67),(-3,4))
# Driving cross. Hold a low shoulder line and carry weight forward.
key(30,(-8,27,3),(-.16,-.2,-.03),(.13,-.26,-.95),(.77,.1,-.55),(-5,6))
key(32,(-6,46,6),(-.29,-.33,.19),(-.52,-.42,-.69),(.87,-.08,-.45),(-5,10),'stop',lf=(-.71,0,-.46),rf=(.7,.1,.17))
key(33,(-10,27,4),(-.19,-.28,.03),(-.25,-.42,-.84),(.76,.11,-.59),(-5,7))
key(34,(-16,-9,-1),(.04,-.24,-.54),(.73,-.17,-.5),(.11,.27,-.96),(-6,0),rf=(.72,0,.22))
key(35,(-19,-36,-6),(.21,-.22,-1.09),(1,.14,.06),(-.58,.3,-.74),(-6,-8),'sharp',lf=(-.67,0,-1.17))
key(36.6,(-21,-42,-7),(.25,-.26,-1.21),(1,.22,.04),(-.64,.32,-.7),(-7,-11))
key(38,(-20,-40,-6),(.24,-.26,-1.15),(1,.22,.02),(-.6,.33,-.71),(-7,-11))
key(40,(-10,-23,-3),(.11,-.17,-.72),(.86,.02,-.41),(-.41,.26,-.84),(-4,-6),lf=(-.6,.14,-.43),rf=(.64,0,-.27))
track=s.end()[0]
old,cuts,hits=V.yuki()
K.ARM_LAG=V.ARM_LAG
orig=K.bake(old,cuts[-1],False)
K.ARM_LAG=.004
rows=K.bake(track,40/30,False)
for i in [41]:
 rows.append([(x+y)/2 for x,y in zip(rows[-1],orig[42])])
rows+=orig[42:]
# Low-pass the foot solver through changes of support, anchoring the lowest sole.
from mathutils import Vector
raw=[r[:] for r in rows]
for i in range(1,41):
 r=rows[i]
 for j in range(15,21):
  r[j]=sum(w*raw[max(0,i+d)][j] for d,w in zip(range(-2,3),(1,4,6,4,1)))/16
 def sole(side,j):
  return (A.R(*r[:3])@Vector((side,-1,0)) + A.R(*r[j:j+3])@Vector((-.5*side,-2,0))).y
 r[4]=-3-min(sole(1,15),sole(-1,18))
prior=json.load(open(base/'yuki7.json'))
rows[14:29]=prior[14:29]
rows[42:]=prior[42:]
A.clear_anim()
for f,row in enumerate(rows):
 pose=dict(root=(*row[:3],tuple(row[3:6])))
 for j,k in enumerate(A.ORDER[1:]): pose[k]=tuple(row[6+3*j:9+3*j])
 A.key(f,pose,'lin')
sc=bpy.context.scene
sc.frame_start=0;sc.frame_end=len(rows)-1
for f,label in zip([6,20,35,49],['Hook','Body','Cross','Kick']): sc.timeline_markers.new(label,frame=f)
sc.frame_set(6)
sc.camera.location=A.B(-7,4,-8)
sc.camera.rotation_euler=(A.B(0,2.7,-.5)-sc.camera.location).to_track_quat('-Z','Y').to_euler()
sc.render.engine='CYCLES';sc.cycles.samples=18;sc.cycles.use_denoising=False
sc.render.resolution_percentage=55
out=Path(sys.argv[-1])
json.dump([[round(x,2) for x in row] for row in rows],open(base/'yuki8.json','w'))
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'M1-v8.blend'))
A.render_strip([3,6,10,16,20,23,32,35,38],str(out.parent/'work'),'pose',(-7,4,-8),(0,2.7,-.5))

