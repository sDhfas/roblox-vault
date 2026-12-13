# Red Hour cutscene: animation (cast + BugMan + camera + event markers). 24 fps, frames 1..408 (17 s).
# Joint rotations are written in ROBLOX semantics (what Motor6D.Transform would be):
#   +rx = swing forward / lean back for torso & neck (neck +rx = look up), +ry = turn left, +rz = tilt toward the
#   character's left. Arms use arm(side, fw, ab, tw, el): fw = forward swing, ab = out to the side, el = elbow bend.
# Legs are IK (feet stay planted); feet are keyed as world targets. Blender (x,y,z) = Roblox (-X, Z, Y).
import bpy, math
from mathutils import Matrix, Vector, Euler, Quaternion

FPS = 24
def F(sec): return int(round(sec * FPS)) + 1

C = Matrix(((-1, 0, 0), (0, 0, 1), (0, 1, 0)))   # Blender -> Roblox axes (self-inverse)

def rrot(rx, ry, rz):
    r = Matrix.Rotation(math.radians(rx), 3, 'X') @ Matrix.Rotation(math.radians(ry), 3, 'Y') @ Matrix.Rotation(math.radians(rz), 3, 'Z')
    return C @ r @ C  # Roblox-axes rotation expressed in Blender axes

scene = bpy.context.scene
scene.frame_start, scene.frame_end, scene.render.fps = 1, 408, FPS

ANIM = bpy.data.collections.get("RH_Anim") or bpy.data.collections.new("RH_Anim")
if ANIM.name not in scene.collection.children:
    scene.collection.children.link(ANIM)
for o in list(ANIM.objects):
    bpy.data.objects.remove(o, do_unlink=True)

def empty(name, loc, size=.3):
    e = bpy.data.objects.new(name, None)
    e.empty_display_size = size
    e.location = loc
    ANIM.objects.link(e)
    return e

def set_interp(obj, interp="BEZIER"):
    ad = obj.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves if hasattr(ad.action, "fcurves") else []:
            for k in fc.keyframe_points:
                k.interpolation = interp

ARMS = {"Right": 1, "Left": -1}

class Actor:
    def __init__(self, rig, base=None, knee_fwd=3.0):
        self.rig = rig
        self.base = base or {}
        rig.animation_data_clear()
        rig.rotation_mode = "XYZ"
        for pb in rig.pose.bones:
            pb.rotation_mode = "QUATERNION"
            pb.rotation_quaternion = (1, 0, 0, 0)
            pb.location = (0, 0, 0)
            for c in list(pb.constraints):
                pb.constraints.remove(c)
        rig.location = (0, 0, 0); rig.rotation_euler = (0, 0, 0)
        bpy.context.view_layer.update()
        self.feet = {}
        for side in ("Right", "Left"):
            lower = rig.pose.bones[side + "LowerLeg"]
            foot = rig.pose.bones[side + "Foot"]
            ankle_w = rig.matrix_world @ lower.bone.tail_local if False else rig.matrix_world @ foot.bone.head_local
            knee_w = rig.matrix_world @ lower.bone.head_local
            tgt = empty("%s_%sFootIK" % (rig.name, side), ankle_w)
            tgt.rotation_mode = "QUATERNION"
            tgt.rotation_quaternion = (rig.matrix_world @ foot.bone.matrix_local).to_quaternion()
            pole = empty("%s_%sKnee" % (rig.name, side), knee_w + Vector((0, -knee_fwd, 0)))
            pole.parent = rig
            pole.matrix_parent_inverse = rig.matrix_world.inverted()
            ik = lower.constraints.new("IK")
            ik.target = tgt; ik.pole_target = pole; ik.chain_count = 2; ik.use_tail = True
            ik.use_stretch = False
            cr = foot.constraints.new("COPY_ROTATION")
            cr.target = tgt; cr.target_space = "WORLD"; cr.owner_space = "WORLD"
            self.feet[side] = (tgt, ankle_w.copy(), tgt.rotation_quaternion.copy())
            # IK with use_tail would put the shin TAIL on the target; we want the ankle joint = shin tail. good.
        self._fix_pole()

    def _fix_pole(self):
        # pick the pole angle that bends the knees forward (-Y in rig space) without twisting
        best = None
        for ang in (-90, 90, 0, 180):
            for side in ("Right", "Left"):
                self.rig.pose.bones[side + "LowerLeg"].constraints[0].pole_angle = math.radians(ang)
            self.rig.location = (0, 0, -0.18 * self.height())
            bpy.context.view_layer.update()
            score = 0
            for side in ("Right", "Left"):
                knee = self.rig.matrix_world @ self.rig.pose.bones[side + "LowerLeg"].head
                hip = self.rig.matrix_world @ self.rig.pose.bones[side + "UpperLeg"].head
                ank = self.feet[side][1]
                score += (hip.y - knee.y) - abs(knee.x - (hip.x + ank.x) / 2) * 2
            if best is None or score > best[0]:
                best = (score, ang)
        for side in ("Right", "Left"):
            self.rig.pose.bones[side + "LowerLeg"].constraints[0].pole_angle = math.radians(best[1])
        self.rig.location = (0, 0, 0)
        bpy.context.view_layer.update()
        self.pole_angle = best[1]

    def height(self):
        return (self.rig.pose.bones["Head"].bone.tail_local.z)

    # ------------------------------------------------------------ keying
    def place(self, f, x, y, z=0.0, yaw=0.0, interp=None):
        self.rig.location = (x, y, z)
        self.rig.rotation_euler = (0, 0, math.radians(yaw))
        self.rig.keyframe_insert("location", frame=f)
        self.rig.keyframe_insert("rotation_euler", frame=f)
        self._interp(self.rig, f, interp)

    def pose(self, f, interp=None, **joints):
        for name, (rx, ry, rz) in joints.items():
            b = self.base.get(name, (0, 0, 0))
            pb = self.rig.pose.bones[name]
            Bm = pb.bone.matrix_local.to_3x3()
            q = (Bm.inverted() @ rrot(rx + b[0], ry + b[1], rz + b[2]) @ Bm).to_quaternion()
            pb.rotation_quaternion = q
            pb.keyframe_insert("rotation_quaternion", frame=f)
        if interp:
            self._interp(self.rig, f, interp)

    def foot(self, f, side, x, y, z=0.0, yaw=0.0, pitch=0.0, interp=None):
        tgt, ank, q0 = self.feet[side]
        tgt.location = (x, y, ank.z + z)
        rot = Euler((math.radians(pitch), 0, math.radians(yaw))).to_quaternion()
        tgt.rotation_quaternion = rot @ q0
        tgt.keyframe_insert("location", frame=f)
        tgt.keyframe_insert("rotation_quaternion", frame=f)
        self._interp(tgt, f, interp)

    def stand_feet(self, f, x, y, yaw=0.0, width=None, interp=None):
        """both feet in their rest spread under a root placed at (x, y) facing yaw."""
        for side in ("Right", "Left"):
            tgt, ank, q0 = self.feet[side]
            off = Vector((ank.x * (width or 1.0), ank.y, 0))
            off.rotate(Euler((0, 0, math.radians(yaw))))
            self.foot(f, side, x + off.x, y + off.y, 0, yaw, interp=interp)

    def foot_rest(self, side, x, y, yaw):
        tgt, ank, q0 = self.feet[side]
        off = Vector((ank.x, ank.y, 0)); off.rotate(Euler((0, 0, math.radians(yaw))))
        return x + off.x, y + off.y

    @staticmethod
    def _interp(obj, f, interp):
        if not interp or not obj.animation_data or not obj.animation_data.action:
            return
        act = obj.animation_data.action
        curves = act.fcurves if hasattr(act, "fcurves") else [c for l in act.layers for s in l.strips for cb in s.channelbags for c in cb.fcurves]
        for fc in curves:
            for k in fc.keyframe_points:
                if int(k.co.x) == f:
                    k.interpolation = interp

def arm(side, fw=0, ab=0, tw=0, el=0, wr=(0, 0, 0)):
    s = ARMS[side]
    return {side + "UpperArm": (fw, s * tw, s * ab), side + "LowerArm": (el, 0, 0), side + "Hand": (wr[0], s * wr[1], s * wr[2])}

def P(**kw):
    """pose dict: torso=(rx,ry,rz) hips=(..) neck=(..) R=dict(arm kw) L=dict(arm kw)"""
    out = {}
    if "hips" in kw: out["LowerTorso"] = kw["hips"]
    if "torso" in kw: out["UpperTorso"] = kw["torso"]
    if "neck" in kw: out["Head"] = kw["neck"]
    if "R" in kw: out.update(arm("Right", **kw["R"]))
    if "L" in kw: out.update(arm("Left", **kw["L"]))
    return out

# ================================================================ cast
feeder = Actor(bpy.data.objects["Feeder_Rig"], knee_fwd=2)
vessel = Actor(bpy.data.objects["Vessel_Rig"], knee_fwd=2)
bug = Actor(bpy.data.objects["BugMan_Rig"], base={"RightUpperArm": (6, 0, -76), "LeftUpperArm": (6, 0, 76)}, knee_fwd=8)

IDLE = P(hips=(0, 0, 0), torso=(-2, 0, 0), neck=(0, 0, 0), R=dict(ab=4, el=8), L=dict(ab=4, el=8))
BIDLE = P(hips=(0, 0, 0), torso=(-14, 0, 0), neck=(10, 0, 0), R=dict(fw=10, ab=8, el=22), L=dict(fw=10, ab=8, el=22))

# ---------------------------------------------------------------- VESSEL  (stands at V, turns to face the portal)
V = (1.0, -6.0)
vessel.place(F(0), *V, 0, 0)                                    # facing -Y: looking out at the city
vessel.stand_feet(F(0), *V, 0)
vessel.pose(F(0), **IDLE)
vessel.pose(F(1.0), **P(torso=(-1, 0, 0), neck=(-4, 3, 0), R=dict(ab=4, el=10), L=dict(ab=5, el=7)))  # breathing
vessel.pose(F(2.1), **P(torso=(-2, 0, 0), neck=(-2, 0, 0), R=dict(ab=4, el=8), L=dict(ab=4, el=8)))
# hears the rift: head snaps up/over the shoulder, then the body turns around (feet pivot)
vessel.pose(F(2.35), **P(torso=(0, -8, 0), neck=(14, -38, 0), R=dict(ab=6, el=12), L=dict(ab=6, el=10)))
vessel.place(F(2.4), *V, 0, 0)
vessel.place(F(2.55), *V, -.08, 40)
vessel.place(F(2.85), *V, -.05, 165)
vessel.place(F(3.0), *V, 0, 180)
for side, (t0, t1) in (("Right", (2.4, 2.7)), ("Left", (2.6, 2.95))):
    x0, y0 = vessel.foot_rest(side, *V, 0); x1, y1 = vessel.foot_rest(side, *V, 180)
    vessel.foot(F(t0), side, x0, y0, 0, 0)
    vessel.foot(F((t0 + t1) / 2), side, (x0 + x1) / 2, (y0 + y1) / 2, .35, 90)
    vessel.foot(F(t1), side, x1, y1, 0, 180)
vessel.pose(F(2.7), **P(torso=(4, 10, 0), neck=(26, 10, 0), R=dict(ab=10, el=15), L=dict(ab=10, el=15)))
vessel.pose(F(3.1), **P(torso=(6, 0, 0), neck=(32, 0, 0), R=dict(ab=8, el=12), L=dict(ab=8, el=12)))    # staring up at the rift
vessel.pose(F(3.6), **P(torso=(5, 0, 0), neck=(28, 0, 0), R=dict(ab=8, el=12), L=dict(ab=8, el=12)))
# the impact (BugMan lands at 3.75 s): flinch, guard, half step back, settle into a wary stance
IMPACT = 3.75
vessel.pose(F(IMPACT), **P(torso=(4, 0, 0), neck=(20, 0, 0), R=dict(ab=8, el=12), L=dict(ab=8, el=12)))
vessel.pose(F(IMPACT + .12), **P(torso=(-16, 6, 0), neck=(-14, 0, 0), R=dict(fw=72, ab=18, tw=-30, el=110), L=dict(fw=64, ab=14, tw=-26, el=118)))
vessel.place(F(IMPACT), *V, 0, 180)
vessel.place(F(IMPACT + .12), V[0], V[1] - .35, -.55, 180)
vessel.place(F(IMPACT + .5), V[0], V[1] - .6, -.4, 180)
xr, yr = vessel.foot_rest("Right", *V, 180)
vessel.foot(F(IMPACT + .05), "Right", xr, yr, 0, 180)
vessel.foot(F(IMPACT + .22), "Right", xr, yr - .6, .25, 185)
vessel.foot(F(IMPACT + .36), "Right", xr - .1, yr - 1.2, 0, 188)
vessel.pose(F(IMPACT + .7), **P(torso=(-10, 4, 0), neck=(-4, 0, 0), R=dict(fw=55, ab=16, tw=-20, el=96), L=dict(fw=40, ab=14, tw=-15, el=90)))
vessel.pose(F(5.0), **P(torso=(-4, 0, 0), neck=(10, 0, 0), R=dict(fw=18, ab=12, el=40), L=dict(fw=12, ab=12, el=32)))
vessel.place(F(5.0), V[0], V[1] - .6, -.25, 180)
vessel.pose(F(6.0), **P(torso=(0, 0, 0), neck=(22, 0, 0), R=dict(fw=10, ab=10, el=24), L=dict(fw=8, ab=10, el=22)))   # looks up at the roar
vessel.place(F(6.3), V[0], V[1] - .6, -.15, 180)
VS = (V[0], V[1] - .6)   # where he stands from now on
# the feeder walks in: vessel's head comes down to him
vessel.pose(F(6.9), **P(torso=(-2, 6, 0), neck=(-2, 14, 0), R=dict(fw=8, ab=10, el=20), L=dict(fw=8, ab=10, el=20)))
vessel.pose(F(7.6), **P(torso=(-2, 0, 0), neck=(-4, 0, 0), R=dict(fw=10, ab=10, el=24), L=dict(fw=10, ab=10, el=24)))
# FEED (feeder grabs the jaw at 8.0 s, shoves the finger in 8.3-8.9 s)
GRAB = 8.0
vessel.pose(F(GRAB), **P(torso=(-2, 0, 0), neck=(-2, 0, 0), R=dict(fw=12, ab=10, el=26), L=dict(fw=12, ab=10, el=26)))
vessel.pose(F(GRAB + .1), **P(torso=(10, -4, 0), neck=(26, 0, 0), R=dict(fw=50, ab=4, tw=-30, el=96), L=dict(fw=46, ab=6, tw=-30, el=100)))   # head yanked up, hands fly to the wrist
vessel.place(F(GRAB), *VS, -.15, 180)
vessel.place(F(GRAB + .12), VS[0], VS[1] - .2, -.1, 180)
for i, t in enumerate((8.25, 8.4, 8.55, 8.7, 8.85)):   # struggling
    s = 1 if i % 2 == 0 else -1
    vessel.pose(F(t), **P(torso=(14, 8 * s, 4 * s), neck=(34 + 3 * s, 4 * s, 6 * s), R=dict(fw=62, ab=4, tw=-34, el=104 + 6 * s), L=dict(fw=58, ab=6, tw=-34, el=110 - 6 * s)))
vessel.place(F(8.9), VS[0], VS[1] - .3, -.45, 180)                                   # knees buckle under the push
vessel.pose(F(9.15), **P(torso=(16, 0, 0), neck=(38, 0, 0), R=dict(fw=40, ab=8, tw=-20, el=80), L=dict(fw=36, ab=8, tw=-20, el=84)))
# released: GULP (9.6 s) - head jerks, hand to the throat
vessel.pose(F(9.45), **P(torso=(4, 0, 0), neck=(12, 0, 0), R=dict(fw=24, ab=10, el=40), L=dict(fw=20, ab=10, el=36)))
vessel.place(F(9.5), VS[0], VS[1] - .2, -.2, 180)
vessel.pose(F(9.6), **P(torso=(8, 0, 0), neck=(24, 0, 0), R=dict(fw=24, ab=10, el=40), L=dict(fw=20, ab=10, el=36)))
vessel.pose(F(9.75), **P(torso=(-10, 0, 0), neck=(-16, 0, 0), R=dict(fw=98, ab=-6, tw=-10, el=128), L=dict(fw=14, ab=14, el=30)))
vessel.pose(F(10.25), **P(torso=(-18, 4, 0), neck=(-22, 0, 4), R=dict(fw=104, ab=-8, tw=-12, el=134), L=dict(fw=20, ab=18, el=40)))
# purple surge (10.3-11.2): doubles over clutching his face, trembling
vessel.place(F(10.3), VS[0], VS[1] - .2, -.3, 180)
vessel.place(F(10.6), VS[0], VS[1] - .1, -.75, 180)
for i, t in enumerate((10.4, 10.5, 10.6, 10.7, 10.8, 10.9, 11.0, 11.1)):
    s = 1 if i % 2 == 0 else -1
    vessel.pose(F(t), **P(torso=(-42 + 2 * s, 3 * s, 2 * s), neck=(-14 + 3 * s, 4 * s, 0), R=dict(fw=30, ab=22, tw=10, el=30 + 4 * s), L=dict(fw=118, ab=-4, tw=-14, el=136 + 3 * s)))
# BLACK (11.2-12.4): we only see his eyes. head bowed, then slowly lifts as the eyes open
vessel.place(F(11.2), VS[0], VS[1] - .1, -.75, 180)
vessel.place(F(11.25), *VS, -.55, 0, "CONSTANT")      # he is now facing the city again (cut in darkness)
vessel.stand_feet(F(11.25), *VS, 0, interp="CONSTANT")
vessel.pose(F(11.25), **P(torso=(-20, 0, 0), neck=(-16, 0, 0), R=dict(fw=10, ab=12, el=20), L=dict(fw=10, ab=12, el=20)), interp="CONSTANT")
vessel.pose(F(12.3), **P(torso=(-22, 0, 0), neck=(-8, 0, 0), R=dict(fw=8, ab=12, el=18), L=dict(fw=8, ab=12, el=18)))
# REVEAL (12.4-15.0): rises (grows in-game), arms open, head back: laughing
vessel.place(F(12.4), *VS, -.5, 0)
vessel.place(F(13.1), *VS, 0, 0)
vessel.pose(F(12.4), **P(torso=(-20, 0, 0), neck=(-6, 0, 0), R=dict(fw=8, ab=12, el=18), L=dict(fw=8, ab=12, el=18)))
vessel.pose(F(13.1), **P(torso=(6, 0, 0), neck=(14, 0, 0), R=dict(fw=4, ab=40, tw=20, el=28), L=dict(fw=4, ab=40, tw=20, el=28)))
vessel.pose(F(13.6), **P(torso=(14, 0, 0), neck=(34, 0, 0), R=dict(fw=10, ab=66, tw=30, el=24), L=dict(fw=10, ab=66, tw=30, el=24)))
for i, t in enumerate((13.8, 14.0, 14.2, 14.4)):    # laugh pulses
    s = 1 if i % 2 == 0 else -1
    vessel.pose(F(t), **P(torso=(12 + 3 * s, 0, 0), neck=(32 + 5 * s, 0, 2 * s), R=dict(fw=10, ab=64 + 3 * s, tw=30, el=26), L=dict(fw=10, ab=64 - 3 * s, tw=30, el=26)))
# POSE (15.0-17.0): weight back, right hand spread over the face, left arm low and out, head tilted
vessel.pose(F(14.75), **P(torso=(2, -8, 0), neck=(6, -6, 4), R=dict(fw=80, ab=10, tw=-10, el=100), L=dict(fw=-6, ab=34, tw=10, el=16)))
vessel.pose(F(15.15), **P(hips=(0, 10, 0), torso=(-4, -16, 2), neck=(-8, -10, 12), R=dict(fw=118, ab=-14, tw=-24, el=142, wr=(10, 0, 0)), L=dict(fw=-12, ab=38, tw=14, el=14)))
vessel.pose(F(17.0), **P(hips=(0, 11, 0), torso=(-5, -17, 2), neck=(-9, -11, 13), R=dict(fw=120, ab=-14, tw=-24, el=143, wr=(10, 0, 0)), L=dict(fw=-12, ab=39, tw=14, el=14)))
xr, yr = vessel.foot_rest("Right", *VS, 0); xl, yl = vessel.foot_rest("Left", *VS, 0)
vessel.foot(F(14.75), "Left", xl, yl, 0, 0)
vessel.foot(F(14.95), "Left", xl - .35, yl - .7, .3, -12)
vessel.foot(F(15.15), "Left", xl - .45, yl - 1.0, 0, -18)            # stance opens up
vessel.place(F(15.15), VS[0] - .15, VS[1] - .35, -.25, 6)
vessel.place(F(17.0), VS[0] - .15, VS[1] - .35, -.27, 6)

# ---------------------------------------------------------------- FEEDER
FD0 = (-6.0, -1.0)
feeder.place(F(0), *FD0, 0, 200)                 # looking toward the vessel's back
feeder.stand_feet(F(0), *FD0, 200)
feeder.pose(F(0), **P(torso=(-4, 0, 0), neck=(-6, 0, 0), R=dict(fw=4, ab=4, el=12), L=dict(fw=4, ab=4, el=12)))
feeder.pose(F(1.6), **P(torso=(-3, 4, 0), neck=(-4, 8, 0), R=dict(fw=4, ab=4, el=12), L=dict(fw=4, ab=4, el=12)))
feeder.pose(F(2.6), **P(torso=(2, 0, 0), neck=(24, -10, 0), R=dict(fw=4, ab=6, el=14), L=dict(fw=4, ab=6, el=14)))     # looks up at the rift, unbothered
feeder.pose(F(IMPACT), **P(torso=(2, 0, 0), neck=(18, -14, 0), R=dict(fw=4, ab=6, el=14), L=dict(fw=4, ab=6, el=14)))
feeder.pose(F(IMPACT + .15), **P(torso=(-8, 0, 0), neck=(4, -14, 0), R=dict(fw=14, ab=14, el=30), L=dict(fw=14, ab=14, el=30)))
feeder.pose(F(5.2), **P(torso=(-2, 0, 0), neck=(10, -10, 0), R=dict(fw=6, ab=6, el=16), L=dict(fw=6, ab=6, el=16)))
# walks to the vessel (6.4 -> 7.6 s), pulling the finger from his jacket on the way
FD1 = (VS[0], VS[1] + 1.65)          # face to face
feeder.place(F(6.4), *FD0, 0, 200)
feeder.stand_feet(F(6.4), *FD0, 200)          # hold the feet planted until the first step
feeder.place(F(6.6), *FD0, -.1, 110)
path = [(6.6, FD0), (7.6, FD1)]
steps = [("Left", 6.55, 6.85), ("Right", 6.8, 7.1), ("Left", 7.05, 7.35), ("Right", 7.3, 7.55)]
def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
yaw_walk = math.degrees(math.atan2(-(FD1[0] - FD0[0]), FD1[1] - FD0[1])) + 180
for k in range(1, 6):
    t = k / 5
    p = lerp(FD0, FD1, t)
    bob = -.12 if k % 2 == 1 else -.02
    feeder.place(F(6.6 + t), p[0], p[1], bob, yaw_walk if k < 5 else 0)
for side, t0, t1 in steps:
    a = lerp(FD0, FD1, max(0, (t0 - 6.6)))
    b = lerp(FD0, FD1, min(1, (t1 - 6.6) + .12))
    xa, ya = feeder.foot_rest(side, *a, yaw_walk)
    xb, yb = feeder.foot_rest(side, *b, yaw_walk if t1 < 7.5 else 0)
    feeder.foot(F(t0), side, xa, ya, 0, yaw_walk)
    feeder.foot(F((t0 + t1) / 2), side, (xa + xb) / 2, (ya + yb) / 2, .55, yaw_walk, -15)
    feeder.foot(F(t1), side, xb, yb, 0, yaw_walk if t1 < 7.5 else 0)
for k, t in enumerate((6.7, 6.95, 7.2, 7.45)):
    s = 1 if k % 2 == 0 else -1
    feeder.pose(F(t), **P(hips=(0, 8 * s, 0), torso=(-6, -10 * s, 0), neck=(-2, 6 * s, 0), R=dict(fw=-18 * s + 30 if k >= 1 else 20, ab=8, el=40 + 40 * (k >= 1)), L=dict(fw=22 * s, ab=8, el=18)))
# right hand into the jacket (7.0), out with the finger (7.35)
feeder.pose(F(7.0), **P(torso=(-6, 8, 0), neck=(-4, -6, 0), R=dict(fw=44, ab=-20, tw=-40, el=120), L=dict(fw=-14, ab=8, el=18)))
feeder.pose(F(7.35), **P(torso=(-4, 4, 0), neck=(-8, 0, 0), R=dict(fw=60, ab=6, tw=-20, el=96, wr=(-10, 0, 0)), L=dict(fw=12, ab=8, el=20)))
feeder.pose(F(7.75), **P(torso=(-2, 0, 0), neck=(-4, 0, 0), R=dict(fw=84, ab=8, tw=-24, el=70, wr=(-20, 0, 0)), L=dict(fw=10, ab=10, el=20)))   # holds it up to the vessel's face
# GRAB the jaw with the left hand, jam the finger in with the right
feeder.pose(F(GRAB - .05), **P(torso=(-4, 6, 0), neck=(-4, 0, 0), R=dict(fw=80, ab=10, tw=-24, el=70, wr=(-20, 0, 0)), L=dict(fw=30, ab=12, el=50)))
feeder.pose(F(GRAB + .08), **P(torso=(-12, -10, 0), neck=(-10, -4, 0), R=dict(fw=70, ab=22, tw=-30, el=90, wr=(-20, 0, 0)), L=dict(fw=96, ab=-4, tw=10, el=36, wr=(-30, 0, 0))))
feeder.place(F(GRAB), *FD1, 0, 0)
feeder.place(F(GRAB + .1), FD1[0], FD1[1] - .25, -.15, 0)
feeder.pose(F(8.35), **P(torso=(-14, -16, 0), neck=(-12, -6, 0), R=dict(fw=86, ab=10, tw=-34, el=78, wr=(-26, 0, 0)), L=dict(fw=104, ab=-4, tw=10, el=40, wr=(-36, 0, 0))))
feeder.pose(F(8.6), **P(torso=(-18, 12, 0), neck=(-14, 4, 0), R=dict(fw=96, ab=0, tw=-20, el=34, wr=(-10, 0, 0)), L=dict(fw=110, ab=-6, tw=10, el=36, wr=(-40, 0, 0))))   # shove
feeder.place(F(8.6), FD1[0], FD1[1] - .45, -.3, 0)
feeder.pose(F(8.9), **P(torso=(-20, 14, 0), neck=(-14, 4, 0), R=dict(fw=98, ab=-2, tw=-20, el=30, wr=(-8, 0, 0)), L=dict(fw=112, ab=-6, tw=10, el=34, wr=(-40, 0, 0))))
feeder.pose(F(9.15), **P(torso=(-16, 10, 0), neck=(-10, 2, 0), R=dict(fw=94, ab=0, tw=-20, el=34), L=dict(fw=108, ab=-6, tw=10, el=36, wr=(-40, 0, 0))))
# lets go, steps back, watches
feeder.pose(F(9.45), **P(torso=(2, 0, 0), neck=(0, 0, 0), R=dict(fw=26, ab=12, el=40), L=dict(fw=22, ab=12, el=36)))
feeder.place(F(9.3), FD1[0], FD1[1] - .45, -.3, 0)
feeder.place(F(9.75), FD1[0], FD1[1] + 1.0, -.05, 2)
xr, yr = feeder.foot_rest("Right", *FD1, 0); xl, yl = feeder.foot_rest("Left", *FD1, 0)
feeder.foot(F(9.35), "Right", xr, yr, 0, 0); feeder.foot(F(9.5), "Right", xr, yr + .7, .4, 0); feeder.foot(F(9.65), "Right", xr, yr + 1.4, 0, 2)
feeder.foot(F(9.5), "Left", xl, yl, 0, 0); feeder.foot(F(9.65), "Left", xl, yl + .6, .35, 0); feeder.foot(F(9.8), "Left", xl, yl + 1.1, 0, 2)
feeder.pose(F(10.3), **P(torso=(2, 0, 0), neck=(-6, 0, 0), R=dict(fw=10, ab=10, el=24), L=dict(fw=10, ab=10, el=24)))
# the surge throws him back: stumble and drop to one knee, arm over the face (12.4-13.2)
FD2 = (FD1[0] - 2.5, FD1[1] + 3.5)
feeder.place(F(11.25), FD1[0], FD1[1] + 1.0, -.05, 2, "CONSTANT")
feeder.place(F(12.4), FD1[0], FD1[1] + 1.0, -.05, 2)
feeder.place(F(12.6), FD1[0] - 1.0, FD1[1] + 2.1, .2, 12)
feeder.place(F(12.9), FD2[0], FD2[1], -.9, 26)
feeder.place(F(17.0), FD2[0], FD2[1], -1.0, 26)
xr, yr = feeder.foot_rest("Right", *FD2, 26); xl, yl = feeder.foot_rest("Left", *FD2, 26)
feeder.foot(F(12.45), "Right", *feeder.foot_rest("Right", FD1[0], FD1[1] + 1.0, 2), 0, 2)
feeder.foot(F(12.45), "Left", *feeder.foot_rest("Left", FD1[0], FD1[1] + 1.0, 2), 0, 2)
feeder.foot(F(12.75), "Right", xr, yr + .8, .3, 26); feeder.foot(F(12.9), "Right", xr, yr + 1.1, -.15, 26, 60)   # knee toward the floor
feeder.foot(F(12.85), "Left", xl - .2, yl - .6, 0, 26)
feeder.pose(F(12.4), **P(torso=(2, 0, 0), neck=(-6, 0, 0), R=dict(fw=10, ab=10, el=24), L=dict(fw=10, ab=10, el=24)))
feeder.pose(F(12.65), **P(torso=(18, 0, 0), neck=(20, 0, 0), R=dict(fw=60, ab=30, el=60), L=dict(fw=40, ab=40, el=40)))
feeder.pose(F(13.0), **P(torso=(-14, 0, 0), neck=(-10, 0, 0), R=dict(fw=104, ab=10, tw=-30, el=120), L=dict(fw=20, ab=24, el=30)))
feeder.pose(F(17.0), **P(torso=(-12, 0, 0), neck=(-6, 0, 0), R=dict(fw=100, ab=10, tw=-30, el=118), L=dict(fw=22, ab=24, el=30)))

# ---------------------------------------------------------------- BUGMAN
L = (0.0, 16.0)
PORTAL_Z = 34.0
bug.place(F(0), L[0], L[1], 400, 0, "CONSTANT")                 # parked far above until the portal opens
bug.stand_feet(F(0), L[0], L[1] + 0, 0)
for side in ("Right", "Left"):
    x, y = bug.foot_rest(side, *L, 0)
    bug.foot(F(0), side, x, y, 400, 0, interp="CONSTANT")
DROP = 3.25
# fall: emerges through the portal (in-game the portal disc hides him above it), accelerating
g_t = IMPACT - DROP
for k in range(0, 7):
    t = DROP + g_t * k / 6
    u = k / 6
    z = PORTAL_Z * (1 - u * u) + 2.5 * (1 - u) * u      # slight hang at the top, then accelerating
    bug.place(F(t), L[0], L[1] + .8 * (1 - u), z, 0, "LINEAR")
    for side, spread in (("Right", 1.25), ("Left", 1.25)):
        x, y = bug.foot_rest(side, *L, 0)
        bug.foot(F(t), side, x * spread, y + .8 * (1 - u) - .6, z + 1.2, 0, -12, interp="LINEAR")   # legs tucked a bit, apart
bug.place(F(DROP - .05), L[0], L[1] + .8, 400, 0, "CONSTANT")
bug.pose(F(DROP), **P(hips=(0, 0, 0), torso=(8, 0, 0), neck=(-6, 0, 0), R=dict(fw=-20, ab=40, el=40), L=dict(fw=-20, ab=40, el=40)))
bug.pose(F(IMPACT - .12), **P(hips=(0, 0, 0), torso=(4, 0, 0), neck=(-14, 0, 0), R=dict(fw=-6, ab=48, el=30), L=dict(fw=-6, ab=48, el=30)))
# CONTACT: both feet at once, full weight
for side in ("Right", "Left"):
    x, y = bug.foot_rest(side, *L, 0)
    bug.foot(F(IMPACT), side, x * 1.25, y - .6, 0, 0, 0, interp="CONSTANT")
bug.place(F(IMPACT), L[0], L[1], -.4, 0, "LINEAR")
bug.pose(F(IMPACT), **P(hips=(0, 0, 0), torso=(2, 0, 0), neck=(-16, 0, 0), R=dict(fw=-4, ab=46, el=30), L=dict(fw=-4, ab=46, el=30)), interp="LINEAR")
# compression: hips sink deep, chest pitches forward, arms whip down after the body (overlap)
bug.place(F(IMPACT + .1), L[0], L[1] - .3, -3.4, 0)
bug.place(F(IMPACT + .28), L[0], L[1] - .5, -4.4, 0)
bug.pose(F(IMPACT + .1), **P(hips=(-6, 0, 0), torso=(-18, 0, 0), neck=(-8, 0, 0), R=dict(fw=4, ab=40, el=40), L=dict(fw=4, ab=40, el=40)))
bug.pose(F(IMPACT + .28), **P(hips=(-10, 0, 0), torso=(-34, 0, 0), neck=(4, 0, 0), R=dict(fw=26, ab=24, tw=10, el=58), L=dict(fw=26, ab=24, tw=10, el=58)))
# settle (small rebound) and hold the weight
bug.place(F(IMPACT + .45), L[0], L[1] - .5, -3.7, 0)
bug.place(F(IMPACT + .62), L[0], L[1] - .5, -4.0, 0)
bug.pose(F(IMPACT + .5), **P(hips=(-8, 0, 0), torso=(-30, 0, 0), neck=(10, 0, 0), R=dict(fw=32, ab=20, tw=12, el=52), L=dict(fw=32, ab=20, tw=12, el=52)))
bug.place(F(4.95), L[0], L[1] - .5, -3.9, 0)
bug.pose(F(4.95), **P(hips=(-8, 0, 0), torso=(-31, 0, 0), neck=(14, 0, 0), R=dict(fw=34, ab=20, tw=12, el=56), L=dict(fw=34, ab=20, tw=12, el=56)))
# recovery: legs slowly extend, chest lifts, arms open, head goes back: the roar
bug.place(F(5.7), L[0], L[1] - .5, -1.2, 0)
bug.place(F(6.2), L[0], L[1] - .5, 0, 0)
bug.pose(F(5.7), **P(hips=(-2, 0, 0), torso=(-12, 0, 0), neck=(16, 0, 0), R=dict(fw=18, ab=34, tw=6, el=40), L=dict(fw=18, ab=34, tw=6, el=40)))
bug.pose(F(6.2), **P(hips=(2, 0, 0), torso=(8, 0, 0), neck=(30, 0, 0), R=dict(fw=10, ab=52, tw=-10, el=36), L=dict(fw=10, ab=52, tw=-10, el=36)))
bug.pose(F(6.5), **P(hips=(2, 0, 0), torso=(10, 0, 0), neck=(34, 0, 0), R=dict(fw=12, ab=56, tw=-10, el=40), L=dict(fw=12, ab=56, tw=-10, el=40)))
bug.pose(F(7.2), **P(hips=(0, 0, 0), torso=(-8, 0, 0), neck=(-6, 0, 0), R=dict(fw=12, ab=22, el=30), L=dict(fw=12, ab=22, el=30)))
# looms, breathing, watching the feed
for k, t in enumerate((8.0, 9.0, 10.0, 11.0, 12.0)):
    s = 1 if k % 2 == 0 else -1
    bug.pose(F(t), **P(hips=(0, 0, 0), torso=(-10 + 2 * s, 0, 0), neck=(-12 + s, 0, 0), R=dict(fw=12, ab=20 + s, el=30), L=dict(fw=12, ab=20 + s, el=30)))
    bug.place(F(t), L[0], L[1] - .5, -.15 - .1 * s, 0)
# KNEELS to the new king (12.6-13.8): left foot forward, right knee down, head bowed
bug.place(F(12.6), L[0], L[1] - .5, -.2, 0)
bug.place(F(13.4), L[0], L[1] - .2, -5.4, 0)
bug.place(F(17.0), L[0], L[1] - .2, -5.6, 0)
xr, yr = bug.foot_rest("Right", *L, 0); xl, yl = bug.foot_rest("Left", *L, 0)
bug.foot(F(12.7), "Right", xr * 1.25, yr - .6, 0, 0)
bug.foot(F(13.1), "Right", xr * 1.1, yr + 3.0, 1.2, 0, 20)
bug.foot(F(13.4), "Right", xr * 1.0, yr + 5.0, .4, 0, 70)
bug.foot(F(12.7), "Left", xl * 1.25, yl - .6, 0, 0)
bug.foot(F(13.0), "Left", xl * 1.15, yl - 2.0, .8, 0, -10)
bug.foot(F(13.3), "Left", xl * 1.1, yl - 2.8, 0, 0)
bug.pose(F(12.6), **P(hips=(0, 0, 0), torso=(-10, 0, 0), neck=(-10, 0, 0), R=dict(fw=12, ab=20, el=30), L=dict(fw=12, ab=20, el=30)))
bug.pose(F(13.4), **P(hips=(-10, 0, 0), torso=(-26, 0, 0), neck=(-28, 0, 0), R=dict(fw=30, ab=8, tw=10, el=70), L=dict(fw=-4, ab=14, el=40)))
bug.pose(F(17.0), **P(hips=(-10, 0, 0), torso=(-28, 0, 0), neck=(-30, 0, 0), R=dict(fw=32, ab=8, tw=10, el=72), L=dict(fw=-4, ab=14, el=40)))

# ---------------------------------------------------------------- FINGER (held in the feeder's right hand, then gone)
fin = bpy.data.objects["Finger"]
fin.animation_data_clear()
for c in list(fin.constraints): fin.constraints.remove(c)
co = fin.constraints.new("CHILD_OF")
co.target = feeder.rig; co.subtarget = "RightHand"
co.use_scale_x = co.use_scale_y = co.use_scale_z = False
bpy.context.view_layer.update()
hand = feeder.rig.pose.bones["RightHand"]
co.inverse_matrix = Matrix.Identity(4)
# grip in the palm, finger pointing out past the knuckles
fin.location = (0, -.05, -.25)
fin.rotation_mode = "XYZ"
fin.rotation_euler = (math.radians(90), 0, 0)
fin.scale = (.75, .75, .75)
fin.hide_render = False
fin.keyframe_insert("hide_render", frame=F(0))
fin.hide_render = True
fin.keyframe_insert("hide_render", frame=F(0) + 1)
for f, v in ((F(7.3), False), (F(8.95), True)):
    fin.hide_render = v
    fin.keyframe_insert("hide_render", frame=f)

# ---------------------------------------------------------------- CAMERA (hard cuts between shots)
cam = bpy.data.objects["RH_Cam"]
cam.animation_data_clear()
cam.data.animation_data_clear()
cam.rotation_mode = "QUATERNION"
shots = []
def shot(t0, t1, keys):
    """keys: list of (t, pos, look, lens, roll)"""
    shots.append((t0, t1, keys))
def ckey(f, pos, look, lens, roll=0.0, interp="BEZIER"):
    cam.location = pos
    q = (Vector(look) - Vector(pos)).to_track_quat("-Z", "Y")
    if roll:
        q = q @ Quaternion((0, 0, 1), math.radians(roll))
    cam.rotation_quaternion = q
    cam.data.lens = lens
    cam.keyframe_insert("location", frame=f)
    cam.keyframe_insert("rotation_quaternion", frame=f)
    cam.data.keyframe_insert("lens", frame=f)
    Actor._interp(cam, f, interp); Actor._interp(cam.data, f, interp)

# S1 establishing (0-2.0): high over the neon city, craning down onto the roof
shot(0, 2.0, [(0, (52, -92, 58), (0, -2, 6), 22, -4), (2.0, (8, -22, 6.5), (0.5, -6, 4), 30, 0)])
# S2 the rift (2.0-3.25): low, off to the side; the vessel small on the right, the sky above the roof
shot(2.0, 3.25, [(2.0, (-6.5, -16.5, .7), (0, 16, 24), 26, 0), (3.25, (-6.3, -16.2, .7), (0, 16, 21), 26, 0)])
# S3 THE LANDING (3.25-6.4): dramatic low angle. small vessel in the right foreground, BugMan fills the frame
shot(3.25, 6.4, [(3.25, (-6.2, -16.0, .6), (0, 16, 17), 29, 0), (IMPACT, (-6.2, -16.0, .6), (0, 16, 11.5), 29, 0),
                 (5.0, (-6.0, -15.6, .6), (0, 16, 10.5), 30, 0), (6.4, (-5.6, -14.8, .65), (0, 16, 12.5), 31, 0)])
# S4 the feeder walks in (6.4-7.75): wide side angle, BugMan looming in the back
shot(6.4, 7.75, [(6.4, (-11.5, -12.5, 3.2), (-1.5, -2.5, 4.0), 24, 0), (7.75, (-10.6, -12.0, 3.4), (0, -4, 4.2), 26, 0)])
# S5a the grab (7.75-8.55): side two-shot, profile
shot(7.75, 8.55, [(7.75, (-7.6, -5.6, 4.6), (1, -5.8, 4.0), 26, 0), (8.55, (-7.0, -5.7, 4.6), (1, -5.8, 4.1), 28, 0)])
# S5b the shove (8.55-9.55): over the feeder's shoulder onto the vessel's face
shot(8.55, 9.55, [(8.55, (-1.2, -2.2, 5.4), (1, -6.6, 4.6), 34, 4), (9.55, (-1.0, -2.4, 5.3), (1, -6.6, 4.5), 38, 4)])
# S6 gulp (9.55-10.3): close on the vessel from his front-right, past the feeder
shot(9.55, 10.3, [(9.55, (2.6, -2.6, 5.1), (1, -6.5, 4.3), 36, 0), (10.3, (2.5, -2.8, 5.0), (1, -6.5, 4.2), 40, 0)])
# S7 the surge (10.3-11.25): medium, he folds in half
shot(10.3, 11.25, [(10.3, (5.6, -11.2, 2.6), (1, -6.6, 2.8), 28, -6), (11.25, (5.2, -10.8, 2.4), (1, -6.6, 2.5), 32, -9)])
# S8 darkness (11.25-12.4): close on his face from the front: only the eyes
shot(11.25, 12.4, [(11.25, (1.0, -10.4, 2.8), (1, -7.2, 3.9), 60, 0), (12.4, (1.0, -10.2, 3.2), (1, -7.0, 4.4), 64, 0)])
# S9 reveal (12.4-15.0): low hero angle from the city side; he grows; BugMan kneels behind him
shot(12.4, 15.0, [(12.4, (6.5, -15.0, .6), (.5, -4, 5.5), 24, 0), (15.0, (6.1, -14.4, .7), (.5, -4, 7.4), 24, 0)])
# S10 the pose (15.0-17.0): slow push in
shot(15.0, 17.01, [(15.0, (6.0, -15.5, 2.2), (1, -6.6, 6.4), 27, 0), (17.01, (5.0, -13.8, 2.7), (1, -6.6, 6.6), 30, 0)])
for i, (t0, t1, keys) in enumerate(shots):
    for j, (t, pos, look, lens, roll) in enumerate(keys):
        last = (j == len(keys) - 1)
        ckey(F(t) if not last or i == len(shots) - 1 else F(t) - 1, pos, look, lens, roll, "CONSTANT" if last else "BEZIER")

# ---------------------------------------------------------------- markers (the game's FX hooks)
scene.timeline_markers.clear()
for name, t in (("intro", 0), ("portal_open", 2.05), ("bug_drop", DROP), ("impact", IMPACT), ("roar", 6.2), ("finger_out", 7.3),
                ("grab", GRAB), ("shove", 8.6), ("gulp", 9.6), ("surge", 10.3), ("black", 11.25), ("eyes", 11.75),
                ("reveal", 12.4), ("grow", 12.55), ("wheel", 13.3), ("kneel", 13.0), ("pose", 15.0), ("title", 15.4), ("end", 17.0)):
    scene.timeline_markers.new(name, frame=F(t))

# in-game the vessel grows 1 -> SukunaScale from 12.55 to 13.3 (scale channel exported with the bake)
vessel.rig["GrowStart"] = F(12.55); vessel.rig["GrowEnd"] = F(13.3)
vessel.rig.scale = (1, 1, 1); vessel.rig.keyframe_insert("scale", frame=F(12.55))
vessel.rig.scale = (1.4, 1.4, 1.4); vessel.rig.keyframe_insert("scale", frame=F(13.3))
vessel.rig.scale = (1, 1, 1)
scene.frame_set(1)
anim_info = {"pole": {"feeder": feeder.pole_angle, "vessel": vessel.pole_angle, "bug": bug.pole_angle}, "markers": len(scene.timeline_markers)}
print(anim_info)
