import bpy,sys,os,json
from pathlib import Path
base=Path(__file__).parent
sys.path.insert(0,str(base))
import combos5 as V, r6_anim as A,r6_ik as K
from combos4 import Seq,W
A.build('Yuki M1 v6')
s=Seq()
def key(f,r,p,l,a,h,mode="auto",**feet):
 s.k(f/30,mode,root=r,p=p,la=W(*l),ra=W(*a),head=h,**feet)
# Left jab. Small preparatory pull, shoulder drives before extension.
key(1.8,(-4,13,4),(-.07,-.09,.04),(.16,-.24,-1),(.58,.1,-.82),(-2,2),lf=(-.63,0,.13),rf=(.58,.08,-.15))
key(3.2,(-5,23,5),(-.13,-.14,.08),(-.21,-.33,-.93),(.76,.04,-.62),(-3,6),'stop',rf=(.64,0,-.36))
key(4.7,(-10,-6,-1),(.02,-.14,-.28),(.59,-.16,-.78),(.48,.2,-.8),(-4,1))
key(6,(-11,-27,-4),(.13,-.12,-.60), (1,.12,.07),(-.15,.32,-.95),(-4,-5),'sharp',rf=(.64,0,-.61),lf=(-.65,.11,.14))
key(7.2,(-13,-32,-5),(.16,-.15,-.67),(1,.17,.02),(-.28,.3,-.92),(-5,-8))
key(9,(-11,-29,-3),(.12,-.12,-.58),(.92,.02,-.16),(-.11,.38,-.93),(-4,-7))
key(12,(-6,-16,2),(.04,-.09,-.26),(.68,-.29,-.65),(.22,.4,-.89),(-2,-4),lf=(-.64,0,.04))
# Right hook to body: slip down, open outward, fold inward through contact.
key(14,(-9,-24,-3),(.14,-.2,-.14),(.72,-.08,-.61),(.03,.57,-.8),(-5,-6))
key(16,(-15,-39,-8),(.22,-.34,-.05),(.84,.08,-.55),(-.28,.68,-.72),(-8,-10),lf=(-.7,.12,-.32))
key(17,(-19,-33,-6),(.17,-.39,-.12),(.74,-.04,-.63),(-.19,.81,-.54),(-9,-9))
key(18.5,(-21,5,3),(-.06,-.36,-.42),(.22,-.29,-.9),(.68,.61,-.42),(-8,-2),lf=(-.74,0,-.06))
key(20,(-18,33,7),(-.2,-.26,-.71),(-.24,-.41,-.88),(1,-.23,-.24),(-6,8),'sharp',rf=(.63,.08,-.62))
key(21.5,(-15,42,9),(-.23,-.22,-.75),(-.3,-.36,-.88),(.9,-.43,-.21),(-6,11))
key(24,(-10,30,5),(-.13,-.16,-.52),(.06,-.29,-.96),(.86,-.13,-.46),(-4,6),rf=(.66,0,-.45))
key(28,(-8,14,1),(-.06,-.12,-.22),(.27,-.41,-.87),(.7,.17,-.67),(-3,4))
# Left rising strike. Gather, compress, drive up, continue into hand plant.
key(30,(-12,26,5),(-.17,-.28,-.16),(-.05,-.33,-.95),(.77,.09,-.59),(-6,6))
key(31.8,(-17,35,9),(-.21,-.46,-.1),(-.34,-.27,-.88),(.8,.04,-.56),(-5,8),'stop',rf=(.62,.09,-.45))
key(33,(-9,12,6),(-.09,-.37,-.26),(.25,-.16,-.96),(.43,.29,-.83),(-2,4))
key(34,(1,-12,-1),(.07,-.19,-.46),(.97,.04,-.1),(.03,.37,-.93),(1,-1),rf=(.68,0,.19))
key(35,(9,-27,-5),(.14,.04,-.59),(.66,.12,.78),(-.31,.3,-.9),(5,-6),'sharp',lf=(-.61,.12,-.66))
key(36.5,(12,-32,-7),(.16,.08,-.62),(.45,.17,.94),(-.4,.28,-.87),(8,-9))
key(38,(10,-25,-5),(.11,-.03,-.55),(.71,.05,.68),(-.33,.27,-.91),(6,-7))
key(40,(5,-13,-1),(.03,-.1,-.36),(.86,-.13,-.31),(-.28,.26,-.91),(2,-4),lf=(-.6,.14,-.12),rf=(.64,0,-.36))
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
A.clear_anim()
for f,row in enumerate(rows):
 pose=dict(root=(*row[:3],tuple(row[3:6])))
 for j,k in enumerate(A.ORDER[1:]): pose[k]=tuple(row[6+3*j:9+3*j])
 A.key(f,pose,'lin')
sc=bpy.context.scene
sc.frame_start=0;sc.frame_end=len(rows)-1
for f,label in zip([6,20,35,49],['Jab','Body','Rise','Kick']): sc.timeline_markers.new(label,frame=f)
sc.frame_set(6)
sc.camera.location=A.B(-7,4,-8)
sc.camera.rotation_euler=(A.B(0,2.7,-.5)-sc.camera.location).to_track_quat('-Z','Y').to_euler()
sc.render.engine='CYCLES';sc.cycles.samples=18;sc.cycles.use_denoising=False
sc.render.resolution_percentage=55
out=Path(sys.argv[-1])
json.dump([[round(x,2) for x in row] for row in rows],open(base/'yuki6.json','w'))
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'M1-v6.blend'))
A.render_strip([3,6,10,16,20,23,32,35,38],str(out.parent/'work'),'pose',(-7,4,-8),(0,2.7,-.5))

