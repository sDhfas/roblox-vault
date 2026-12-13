import bpy,sys,os,json
from pathlib import Path
base=Path(__file__).parent
sys.path.insert(0,str(base))
import combos5 as V, r6_anim as A,r6_ik as K
from combos4 import Seq,W
A.build('Yuki M1 v7')
s=Seq()
def key(f,r,p,l,a,h,mode="auto",**feet):
 s.k(f/30,mode,root=r,p=p,la=W(*l),ra=W(*a),head=h,**feet)
# Broad overhead arc. Let the chest fall through contact.
key(1.5,(-6,24,-4),(-.12,-.15,.14),(-.28,-.7,-.65),(.63,.08,-.7),(-4,4),lf=(-.65,0,-.25),rf=(.7,.1,.22))
key(3,(8,42,-11),(-.23,-.24,.27),(-.42,-.85,.32),(.89,-.1,-.46),(-5,9),'stop',lf=(-.74,0,-.45),rf=(.72,.08,.37))
key(4,(6,26,-9),(-.15,-.19,.15),(.08,-.82,.72),(.84,.07,-.54),(-5,7))
key(5,(-9,-10,3),(.08,-.22,-.38),(.75,-.36,.57),(.26,.3,-.89),(-6,0),rf=(.74,0,.24))
key(6,(-26,-42,12),(.29,-.35,-1.04),(1,.21,-.12),(-.62,.31,-.65),(-9,-9),'sharp',lf=(-.72,0,-1.18),rf=(.72,.15,.1))
key(7.4,(-32,-51,15),(.36,-.41,-1.16),(.92,.4,-.32),(-.73,.31,-.58),(-13,-14))
key(9.7,(-31,-50,14),(.35,-.39,-1.12),(.91,.42,-.36),(-.67,.36,-.63),(-14,-16))
key(12,(-23,-37,6),(.21,-.31,-.78),(.77,.25,-.58),(-.39,.52,-.77),(-11,-11),rf=(.73,0,.02))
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
rows[28:]=json.load(open(base/'yuki6.json'))[28:]
A.clear_anim()
for f,row in enumerate(rows):
 pose=dict(root=(*row[:3],tuple(row[3:6])))
 for j,k in enumerate(A.ORDER[1:]): pose[k]=tuple(row[6+3*j:9+3*j])
 A.key(f,pose,'lin')
sc=bpy.context.scene
sc.frame_start=0;sc.frame_end=len(rows)-1
for f,label in zip([6,20,35,49],['Overhand','Body','Rise','Kick']): sc.timeline_markers.new(label,frame=f)
sc.frame_set(6)
sc.camera.location=A.B(-7,4,-8)
sc.camera.rotation_euler=(A.B(0,2.7,-.5)-sc.camera.location).to_track_quat('-Z','Y').to_euler()
sc.render.engine='CYCLES';sc.cycles.samples=18;sc.cycles.use_denoising=False
sc.render.resolution_percentage=55
out=Path(sys.argv[-1])
json.dump([[round(x,2) for x in row] for row in rows],open(base/'yuki7.json','w'))
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'M1-v7.blend'))
A.render_strip([3,6,10,16,20,23,32,35,38],str(out.parent/'work'),'pose',(-7,4,-8),(0,2.7,-.5))

