# kamo_anims.py -- Noritoshi Kamo clips (2026-12-21) on the Blender R6 rig (Rule 14), same pose language + flow bake as reggie_anims.py.
#   KamoM1      one continuous 4-shot combo, cut at CUTS (Rule 13): each release winds up the next shot
#               1 upright side-on shot | 2 drops low, bow canted flat | 3 bow raised overhead, drawn on the way down with a stomp | 4 long
#               heavy draw leaning back, recoil shoves him backwards (finisher)
#   KamoPierce  presses the blood between his palms, tears it apart into a deep low draw, fires ("fire" .85)
#   KamoBlades  five blades grow out of the raised hand, whole-body backhand sweep throws them as a fan ("throw" .50)
#   KamoSnare   arm up, drops to one knee and drives the palm into the floor ("plant" .42)
#   KamoScale   curls in on himself, then his chest bursts open ("on" .45)
# R6 archery: the arms can't bend, so the DRAW is the torso turning side-on: left shoulder to the target, the right hand is
# pulled back along the arrow by the right shoulder. Distance hand to hand = 1.95 studs at full draw.
import math
import r6_ik as K, r6_anim as A
import arm_twist as AT
from combos4 import W, NEUTRAL
from yuki_moves import Clip
import reggie_anims as RA
def plant(c, gap=.32, frm=0.0):
    # a straight R6 leg is pushed outwards when its foot target sits (nearly) under the hip, and flips over when the target
    # crosses it. Turned side-on that happens all the time, so: front foot always ahead of its hip, back foot behind it.
    for t, k, mode in c.keys:
        if t <= frm or k["root"][1] > -15: continue
        R = A.R(*k["root"])
        for ch, side in (("lf", -1), ("rf", 1)):
            z = K.hip_pivot(side, R, k["p"]).z; f = k[ch]
            k[ch] = (f[0], f[1], min(f[2], z - gap) if side < 0 else max(f[2], z + gap))
    return c
CUTS = [0, .42, .84, 1.30, 2.25]
HITS = [.22, .64, 1.07, 1.76]
CANT = [8, 62, -14, 18]
FL = {"ra": (44, .62), "la": (52, .85), "head": (22, .8)}

def m1():
    c = Clip("KamoM1", flow=FL)
    # 1: nocks while the front foot steps in, opens the shoulders
    c.k(.07, root=(-5, -38, 2), p=(0, -.12, -.03), la=W(.93, -.05, -.05), ra=W(.84, -.45, -.10), lf=(-.35, 0, -.45), rf=(.4, 0, .45), head=(-3, -4), hip=(.85,))
    c.k(.17, root=(3, -74, 3), p=(.03, -.17, .08), la=W(1, .02, .05), ra=W(.93, -.04, .30), lf=(-.2, 0, -.75), rf=(.25, 0, .70), head=(0, -8))
    c.k(.22, ev="hit1", root=(5, -80, 3), p=(.04, -.17, .11), la=W(1, .02, .05), ra=W(.92, -.02, .33))
    c.k(.27, root=(10, -92, 6), p=(.05, -.15, .20), la=W(.98, -.12, .12), ra=W(-.45, .75, .45), head=(2, -8))
    c.k(.345, root=(-1, -72, 0), p=(0, -.36, .07), la=W(.94, -.10, -.10), ra=W(.15, .40, -.90), lf=(-.22, 0, -.85), rf=(.3, 0, .78), head=(3, -7))   # the hand drops past the hip
    # 2: the hand that flew back drops under him, he sinks with it and shoots from knee height
    c.k(.42, root=(-13, -54, -7), p=(-.04, -.55, -.06), la=W(.88, -.08, -.30), ra=W(.72, -.52, -.38), lf=(-.25, 0, -.95), rf=(.35, 0, .85), head=(4, -6))
    c.k(.57, root=(-7, -80, -13), p=(-.08, -.88, -.05), la=W(1, 0, .0), ra=W(.95, -.10, .14), lf=(-.2, 0, -1.10), rf=(.3, 0, 1.00), head=(3, -10))
    c.k(.64, ev="hit2", root=(-6, -84, -14), p=(-.08, -.92, -.02), la=W(1, 0, .01), ra=W(.94, -.08, .18))
    c.k(.69, root=(-1, -96, -12), p=(-.06, -.86, .10), la=W(.98, -.14, .02), ra=W(-.45, .85, -.05), head=(4, -10))
    # 3: springs up out of the crouch, both hands over his head, draws while the bow comes down, front foot stomps on the release
    c.k(.84, root=(8, -58, 7), p=(.04, -.10, .06), la=W(.55, .02, .84), ra=W(.50, -.10, .86), lf=(-.35, .42, -.50), rf=(.3, 0, .35), head=(10, -6))
    c.k(.97, root=(9, -76, 6), p=(.02, .02, -.05), la=W(.86, 0, .50), ra=W(.80, -.10, .62), lf=(-.25, .30, -.85), rf=(.3, 0, .45), head=(6, -8))
    c.k(1.07, ev="hit3", root=(-5, -82, 2), p=(0, -.36, -.30), la=W(1, 0, .03), ra=W(.94, -.02, .32), lf=(-.2, 0, -1.05), rf=(.3, 0, .55), head=(0, -10))
    c.k(1.12, root=(-9, -94, -1), p=(0, -.44, -.32), la=W(.98, -.12, -.03), ra=W(-.35, .70, .62), head=(-2, -10))
    c.k(1.21, root=(-12, -62, -3), p=(.02, -.46, -.12), la=W(.90, -.16, -.30), ra=W(.12, .45, -.88), lf=(-.28, 0, -.85), rf=(.35, 0, .65), head=(-3, -7))
    # 4: gathers low, the back foot slides out, a long shaking draw with the whole body behind the arrow
    c.k(1.30, root=(-14, -34, -5), p=(.04, -.46, .06), la=W(.74, -.20, -.55), ra=W(.62, -.52, -.55), lf=(-.35, 0, -.65), rf=(.4, 0, .75), head=(-4, -4))
    c.k(1.46, root=(7, -70, 5), p=(.10, -.44, .34), la=W(.99, 0, .10), ra=W(.94, -.22, .14), lf=(-.2, 0, -.80), rf=(.35, 0, 1.15), head=(2, -10))
    c.k(1.62, root=(16, -88, 9), p=(.16, -.54, .52), la=W(.99, 0, .13), ra=W(.86, 0, .45), rf=(.35, 0, 1.25), head=(4, -14))
    c.k(1.73, root=(19, -93, 11), p=(.18, -.58, .58), la=W(.99, .01, .13), ra=W(.82, .02, .52), head=(5, -15))
    c.k(1.76, ev="hit4", root=(17, -92, 10), p=(.17, -.56, .58), la=W(.99, .01, .12), ra=W(.82, .02, .52))
    c.k(1.82, root=(27, -108, 13), p=(.16, -.42, .92), la=W(.95, -.22, .26), ra=W(-.62, .66, .42), lf=(-.2, .12, -.55), head=(8, -14))
    c.k(1.96, root=(17, -98, 9), p=(.12, -.42, .86), la=W(.96, -.18, .12), ra=W(-.55, .75, -.25), lf=(-.25, 0, -.45), head=(4, -12))
    c.k(2.10, root=(7, -42, 4), p=(.05, -.22, .36), la=W(.60, -.20, -.55), ra=W(-.10, .38, -.90), lf=(-.35, 0, -.50), rf=(.35, 0, 1.0), head=(1, -5))
    c.k(2.25, "stop", **NEUTRAL)
    return plant(c)

def pierce():
    c = Clip("KamoPierce", flow={"ra": (36, .65), "la": (44, .8), "head": (20, .8)})
    c.k(.13, root=(-10, 4, 0), p=(0, -.26, -.02), ra=W(.80, -.60, .05), la=W(.80, .60, .05), rf=(.68, 0, .30), lf=(-.66, 0, -.30), head=(-8, 0), hip=(.7,))
    c.k(.33, root=(-2, -8, 0), p=(0, -.46, .10), ra=W(.74, -.66, .16), la=W(.74, .66, .16), rf=(.7, 0, .45), lf=(-.6, 0, -.45), head=(-4, 0))
    c.k(.50, root=(0, -60, -5), p=(.04, -.72, .22), la=W(.98, .02, .04), ra=W(.90, -.24, .16), rf=(.35, 0, 1.10), lf=(-.25, 0, -.95), head=(0, -6))
    c.k(.68, root=(9, -84, -7), p=(.08, -.90, .40), la=W(1, 0, .04), ra=W(.90, -.02, .34), rf=(.35, 0, 1.25), lf=(-.2, 0, -1.05), head=(2, -12))
    c.k(.82, root=(12, -90, -8), p=(.10, -.96, .47), la=W(1, 0, .04), ra=W(.87, 0, .40), head=(2, -13))
    c.k(.85, ev="fire", root=(10, -89, -7), p=(.10, -.94, .46), la=W(1, 0, .04), ra=W(.87, 0, .40))
    c.k(.91, root=(25, -108, -2), p=(.12, -.74, 1.02), la=W(.96, -.18, .22), ra=W(-.62, .66, .42), lf=(-.2, .10, -.60), head=(7, -12))
    c.k(1.08, root=(16, -98, -5), p=(.10, -.78, .95), la=W(.97, -.14, .10), ra=W(-.60, .75, -.10), lf=(-.25, 0, -.50), head=(3, -12))
    c.k(1.34, root=(5, -40, -2), p=(.04, -.30, .40), la=W(.60, -.20, -.60), ra=W(-.10, .38, -.90), lf=(-.35, 0, -.55), rf=(.35, 0, 1.0), head=(1, -5))
    c.k(1.55, "stop", **NEUTRAL)
    return plant(c)

def blades():
    c = Clip("KamoBlades", flow={"ra": (36, .58), "la": (30, .6), "head": (18, .7)})
    c.k(.12, root=(-5, -20, 2), p=(.02, -.18, .02), ra=W(.55, .30, .55), la=W(.35, -.45, -.75), rf=(.5, 0, .35), lf=(-.45, 0, -.35), head=(2, 8), hip=(.8,))
    c.k(.30, root=(7, -48, 8), p=(.09, -.20, .26), ra=W(-.10, .55, .82), la=W(.92, -.20, .02), rf=(.5, 0, .65), lf=(-.4, 0, -.50), head=(3, 10))
    c.k(.42, root=(11, -60, 10), p=(.13, -.24, .38), ra=W(-.38, .52, .78), la=W(.96, -.12, .12), rf=(.5, 0, .75), head=(3, 6))
    c.k(.50, ev="throw", root=(-17, 22, -7), p=(.02, -.38, -.55), ra=W(.90, .25, .22), la=W(-.25, -.62, -.60), lf=(-.45, 0, -1.10), rf=(.5, .05, .55), head=(-4, 0))
    c.k(.58, root=(-24, 46, -12), p=(-.03, -.48, -.72), ra=W(.45, -.88, .02), la=W(-.62, -.60, -.10), rf=(.5, .22, .60), head=(-6, -2))
    c.k(.74, root=(-18, 40, -9), p=(-.03, -.42, -.62), ra=W(.30, -.85, -.35), la=W(-.45, -.60, -.45), rf=(.5, .05, .40), head=(-3, 0))
    c.k(1.10, "stop", **NEUTRAL)
    return plant(c)

def snare():
    c = Clip("KamoSnare", flow=RA.F)
    c.k(.11, root=(-6, 12, -3), p=(0, -.22, 0), ra=W(.35, .20, -.85), la=W(.20, -.45, -.80), head=(-4, 0), hip=(.7,))
    c.k(.28, root=(14, -24, 8), p=(.06, .02, .16), ra=W(-.15, .30, 1.0), la=W(.80, -.30, .10), rf=(.55, 0, .35), lf=(-.5, .15, -.45), head=(6, 6))
    c.k(.42, ev="plant", root=(-46, 18, -8), p=(.04, -1.28, -.48), ra=W(.50, .05, -.86), la=W(-.50, -.70, -.10), lf=(-.55, 0, -1.05), rf=(.45, .06, 1.15), head=(12, 0))
    c.k(.50, root=(-53, 21, -9), p=(.04, -1.42, -.55), ra=W(.42, .05, -.90), la=W(-.68, -.62, .10), head=(18, 0))
    c.k(.82, root=(-48, 18, -8), p=(.04, -1.34, -.50), ra=W(.45, .06, -.88), la=W(-.50, -.70, -.15), head=(24, 0))
    c.k(1.28, "stop", **NEUTRAL)
    return c

def scale():
    c = Clip("KamoScale", flow={"ra": (28, .55), "la": (28, .55), "head": (18, .65)})
    c.k(.13, root=(-15, 4, 0), p=(0, -.30, .02), ra=W(.55, -.55, -.35), la=W(.55, .55, -.35), rf=(.6, 0, .25), lf=(-.6, 0, -.20), head=(-16, 0), hip=(.6,))
    c.k(.36, root=(-27, 7, 2), p=(0, -.66, .06), ra=W(.62, -.72, .12), la=W(.62, .72, .12), rf=(.7, 0, .35), lf=(-.68, 0, -.30), head=(-26, 0))
    c.k(.45, ev="on", root=(13, -2, 0), p=(0, .02, .02), ra=W(-.05, .80, -.45), la=W(-.05, -.80, -.45), rf=(.75, 0, .20), lf=(-.75, 0, -.15), head=(16, 0))
    c.k(.54, root=(19, -4, -1), p=(0, .06, .05), ra=W(-.22, .92, -.20), la=W(-.22, -.92, -.20), head=(24, 0))
    c.k(.80, root=(10, -5, -1), p=(0, -.08, .03), ra=W(-.10, .66, -.70), la=W(-.10, -.66, -.70), head=(12, 0))
    c.k(1.20, "stop", **NEUTRAL)
    return c

CLIPS = [m1, pierce, blades, snare, scale]
def lua():
    f = lambda v: ("%g" % v).replace("0.", ".", 1) if 0 < abs(v) < 1 else ("%g" % v).replace("-0", "0") if v == 0 else "%g" % v
    out = ["-- BlenderKamo (GENERATED from Blender: Assets/Animation/kamo_anims.py on the R6 rig, Rule 14). Do not hand-edit.",
           "-- row = frame (60 fps), root x,y,z,px,py,pz | neck | rarm | larm | rleg | lleg. KamoM1 is one action, cut into 4 bow shots below.", "local RAW = {"]
    rep = {}
    for fn in CLIPS:
        c = fn(); b = c.bake(); rows, _ = AT.untwist(b["frames"]); m = c.name == "KamoM1"
        keep = RA.reduce(rows, [int(round(x * 60)) for x in CUTS[1:]] if m else [len(rows) - 1], 1.4)
        out.append("\t%s = { events = { %s }, frames = {" % (c.name, ", ".join('{ t = %g, name = "%s" }' % (t, n) for t, n in b["events"])))
        for a in range(0, len(keep), 8): out.append("\t\t" + ",".join("{%d,%s}" % (k, ",".join(f(round(v, 1) if i not in (3, 4, 5) else round(v, 2)) for i, v in enumerate(rows[k]))) for k in keep[a:a + 8]) + ",")
        out.append("\t} },"); rep[c.name] = (b["length"], len(keep), min(r[4] for r in rows))
    tail = RA.lua()[0]; tail = tail[tail.index("local FPS = 60"):]
    import re
    tail = re.sub(r"local CUTS, HITS = .*", "local CUTS, HITS = { %s }, { %s } -- KamoM1: shot boundaries and release times (s)" % (", ".join("%g" % x for x in CUTS), ", ".join("%g" % x for x in HITS)), tail)
    tail = tail.replace("ReggieM1", "KamoM1").replace('mask = name == "ReggieAimHold" and UPPER or MASK', "mask = MASK").replace("local UPPER = { root = 1, neck = 1, rarm = 1, larm = 1, rleg = 0, lleg = 0 }\n", "")
    return "\n".join(out + ["}"]) + "\n" + tail + "\n", rep

# ------------------------------------------------------------ preview with the real bow and arrow in his hands
def _prop(nm):
    import bpy
    o = bpy.data.objects.get("PV_" + nm)
    if o: return o
    import bmesh
    bm = bmesh.new(); mats = []
    for s in [x for x in bpy.data.objects if x.name.startswith(nm + "__") and not x.name.endswith("PIVOT")]:
        n0 = len(bm.faces); bm.from_mesh(s.data); mats.append(s.data.materials[0]); bm.faces.ensure_lookup_table()
        for f in bm.faces[n0:]: f.material_index = len(mats) - 1
    me = bpy.data.meshes.new("PV_" + nm); bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in mats]
    o = bpy.data.objects.new("PV_" + nm, me); bpy.context.scene.collection.objects.link(o); return o
def _pose(cant, arrow):   # same rule as Shared.KamoBow
    import bpy
    from mathutils import Matrix, Vector
    bpy.context.view_layer.update(); L, R = A.J("larm").matrix_world, A.J("rarm").matrix_world
    lh, rh = L @ A.B(-.5, -1.42, 0), R @ A.B(.5, -1.42, 0); d = (lh - rh) if arrow else (L.to_3x3() @ A.B(0, -1, 0)); d.normalize()
    up = Vector((0, 0, 1)); s = d.cross(up).normalized(); u = s.cross(d); a = math.radians(cant); u2 = u * math.cos(a) + s * math.sin(a); s2 = d.cross(u2)
    M = Matrix((s2, d, u2)).transposed().to_4x4(); b = _prop("KamoBow"); b.matrix_world = Matrix.Translation(lh) @ M
    q = _prop("BloodArrow"); q.hide_render = not arrow; q.matrix_world = Matrix.Translation(rh) @ M
    return (lh - rh).length
def montage(jobs, path, cols=9, w=300, h=300):   # jobs = [(clip fn, [(t, cant, arrow)], cam)]
    import bpy, numpy as np, os, tempfile
    sc = bpy.context.scene; sc.render.resolution_x = w; sc.render.resolution_y = h; sc.render.image_settings.file_format = 'PNG'; sc.render.fps = 60
    tiles = []; d = tempfile.mkdtemp(); dist = []; co = sc.camera
    for fn, shots, cam in jobs:
        c = fn(); c.bake(key_rig=True); co.location = A.B(*cam); v = A.B(0, 2.6, 0) - co.location; co.rotation_euler = v.to_track_quat('-Z', 'Y').to_euler(); co.data.lens = 40
        for t, cant, ar in shots:
            sc.frame_set(int(round(t * 60))); dist.append((c.name, t, round(_pose(cant, ar), 2))); p = os.path.join(d, "%d.png" % len(tiles)); sc.render.filepath = p; bpy.ops.render.render(write_still=True, scene=sc.name)
            im = bpy.data.images.load(p); px = np.array(im.pixels[:], np.float32).reshape(h, w, 4); bpy.data.images.remove(im); tiles.append(px)
    while len(tiles) % cols: tiles.append(np.zeros((h, w, 4), np.float32))
    big = np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)][::-1])
    im = bpy.data.images.new("mont", big.shape[1], big.shape[0]); im.pixels = big.ravel(); im.file_format = 'JPEG'; im.filepath_raw = path; im.save(); bpy.data.images.remove(im)
    for n in ("KamoBow", "BloodArrow"): _prop(n).hide_render = True
    return dist
