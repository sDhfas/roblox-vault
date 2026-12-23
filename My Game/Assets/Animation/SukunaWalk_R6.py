# SukunaWalk_R6.py (v4) - Sukuna's R6 animations, built and animated in Blender.
# Run it from Blender (Scripting tab, or the Python console). It builds a plain R6 mannequin rig and keys three actions:
#   SukunaWalk_R6 (36-frame loop, walks forward on the grid: feet stay planted)
#   SukunaRun_R6  (20-frame sprint loop)
#   SukunaM1_R6   (77-frame 4-hit M1 combo, one continuous action cut at the hits)
#   SukunaWorldCut_R6 (65-frame World Cutting Slash cast: chant gestures, cut at frame 42 = 1.40 s) [v3]
#   SukunaFlameArrow_R6 (160-frame 60 fps Flame Arrow cast: ignition, bow draw, release at frame 126 = 2.10 s) [v4]
# then saves SukunaWalk_R6.blend and exports SukunaWalkCycle.lua (walk + run) and SukunaM1.lua (the combo) next to
# this script, reading the animation BACK out of Blender. The motion is defined in walk_core.py (walk + solver),
# run_style.py (sprint) and m1_core.py (combo) in the same folder.
# Edit keys in Blender, set EXPORT_ONLY = True and run again to re-export from the edited actions.
import os
import sys
import importlib

OUT_DIR = os.path.join(os.path.expanduser("~"), "roblox-vault", "My Game", "Assets", "Animation")
if OUT_DIR not in sys.path:
    sys.path.insert(0, OUT_DIR)
import walk_core
import run_style
import m1_core
import wcs_core
import wcs_export
import flame_core
import flame_export
for _m in (walk_core, run_style, m1_core, wcs_core, wcs_export, flame_core, flame_export):
    importlib.reload(_m)
from walk_core import *  # noqa: maths, rig geometry, build()


# =====================================================================================================================
# BLENDER SIDE. Everything above is plain maths; everything below needs Blender (bpy / mathutils).
# =====================================================================================================================
EXPORT_ONLY = False   # True: don't rebuild, just re-export the Luau cycle from the (edited) action in this file

import datetime

BLEND_PATH = os.path.join(OUT_DIR, "SukunaWalk_R6.blend")
LUA_PATH = os.path.join(OUT_DIR, "SukunaWalkCycle.lua")
M1_LUA_PATH = os.path.join(OUT_DIR, "SukunaM1.lua")
RUN_ACTION = "SukunaRun_R6"
M1_ACTION = "SukunaM1_R6"
WC_ACTION = "SukunaWorldCut_R6"   # v3: World Cutting Slash cast (wcs_core.py)
WC_LUA_PATH = os.path.join(OUT_DIR, "SukunaWorldCut.lua")
FL_ACTION = "SukunaFlameArrow_R6"   # v4: Flame Arrow cast (flame_core.py), 60 fps
FL_LUA_PATH = os.path.join(OUT_DIR, "SukunaFlameArrow.lua")
GAME_RUN_STRIDE = 13.0  # in-game studs per sprint stride (x character scale)
SCENE_NAME = "SukunaWalk_R6"
ARM_NAME = "SukunaWalk_R6_Rig"
ACTION_NAME = "SukunaWalk_R6"
PATH_NAME = "SukunaWalk_RootMotion"
GAME_STRIDE = 10.0    # in-game studs per stride (x character scale); see the Luau header

# Roblox (x right, y up, z back) <-> Blender (character faces -Y, his right is -X, Z up). The map is its own inverse.
MM = ((-1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, 1.0, 0.0))


def r2b_vec(v):
    return (-v[0], v[2], v[1])


b2r_vec = r2b_vec


def r2b_rot(R):
    return mm(mm(MM, R), MM)


b2r_rot = r2b_rot

BONES = [  # name, parent, rest pivot (Roblox, in place), tail direction (Roblox)
    ("HumanoidRootPart", None, (0.0, 3.0, 0.0), (0.0, 1.0, 0.0)),
    ("Torso", "HumanoidRootPart", (0.0, 3.0, 0.0), (0.0, 1.0, 0.0)),
    ("Head", "Torso", (0.0, 4.0, 0.0), (0.0, 1.0, 0.0)),
    ("Right Arm", "Torso", (1.0, 3.5, 0.0), (0.0, -2.0, 0.0)),
    ("Left Arm", "Torso", (-1.0, 3.5, 0.0), (0.0, -2.0, 0.0)),
    ("Right Leg", "Torso", (1.0, 2.0, 0.0), (0.0, -2.0, 0.0)),
    ("Left Leg", "Torso", (-1.0, 2.0, 0.0), (0.0, -2.0, 0.0)),
]
PARTS = [  # mesh name, bone, rest centre (Roblox), size (Roblox x, y, z), colour
    ("R6_Torso", "Torso", (0.0, 3.0, 0.0), (2.0, 2.0, 1.0), (0.46, 0.48, 0.52)),
    ("R6_Head", "Head", (0.0, 4.5, 0.0), (1.2, 1.2, 1.2), (0.70, 0.70, 0.72)),
    ("R6_RightArm", "Right Arm", (1.5, 3.0, 0.0), (1.0, 2.0, 1.0), (0.58, 0.58, 0.61)),
    ("R6_LeftArm", "Left Arm", (-1.5, 3.0, 0.0), (1.0, 2.0, 1.0), (0.58, 0.58, 0.61)),
    ("R6_RightLeg", "Right Leg", (0.5, 1.0, 0.0), (1.0, 2.0, 1.0), (0.30, 0.31, 0.34)),
    ("R6_LeftLeg", "Left Leg", (-0.5, 1.0, 0.0), (1.0, 2.0, 1.0), (0.30, 0.31, 0.34)),
    ("R6_FaceMark", "Head", (0.0, 4.55, -0.61), (0.5, 0.25, 0.04), (0.12, 0.12, 0.14)),  # shows which way he faces
]


def part_frames(f):
    """bone name -> (part rotation, joint pivot), Roblox frame, in place."""
    trot, tpos = f["root"]
    R, P = torso_frame(trot, tpos)
    out = {"HumanoidRootPart": (euler(0, 0, 0), (0.0, HRP_Y, 0.0)), "Torso": (R, P)}
    out["Head"] = (mm(R, euler(*f["neck"][0])), add(P, mv(R, NECK)))
    out["Right Arm"] = (mm(R, euler(*f["rarm"][0])), add(P, mv(R, SHOULDER["R"])))
    out["Left Arm"] = (mm(R, euler(*f["larm"][0])), add(P, mv(R, SHOULDER["L"])))
    out["Right Leg"] = (euler(*f["rleg"][0]), add(P, mv(R, add(HIP["R"], f["rleg"][1]))))
    out["Left Leg"] = (euler(*f["lleg"][0]), add(P, mv(R, add(HIP["L"], f["lleg"][1]))))
    return out


def joints_from_parts(parts_b):
    """inverse of part_frames, from BLENDER-space part rotations / pivots. -> RigAnimator joint values."""
    Rt = b2r_rot(parts_b["Torso"][0])
    Pt = b2r_vec(parts_b["Torso"][1])
    Rti = tr(Rt)
    j = {"root": (to_euler(Rt), (Pt[0], Pt[1] - HRP_Y, Pt[2]))}
    j["neck"] = (to_euler(mm(Rti, b2r_rot(parts_b["Head"][0]))), (0.0, 0.0, 0.0))
    j["rarm"] = (to_euler(mm(Rti, b2r_rot(parts_b["Right Arm"][0]))), (0.0, 0.0, 0.0))
    j["larm"] = (to_euler(mm(Rti, b2r_rot(parts_b["Left Arm"][0]))), (0.0, 0.0, 0.0))
    for side, key, name in (("R", "rleg", "Right Leg"), ("L", "lleg", "Left Leg")):
        Rl = b2r_rot(parts_b[name][0])
        piv = b2r_vec(parts_b[name][1])
        p = sub(mv(Rti, sub(piv, Pt)), HIP[side])
        j[key] = (to_euler(Rl), p)
    return j


def _fmt_rows(rows):
    def num(x):
        if abs(x) < 5e-6:
            return "0"
        return ("%.5f" % x).rstrip("0").rstrip(".")
    return ",\n".join("\t{" + ",".join(num(x) for x in r) + "}" for r in rows)


def luau_module(walk_j, run_j, source):
    wrows, rrows = luau_rows(walk_j), luau_rows(run_j)
    rs = run_style.RUN
    return """-- ReplicatedStorage/Shared/SukunaWalkCycle (ModuleScript)
-- Blender: %(blend)s (script SukunaWalk_R6.py v2 + walk_core.py / run_style.py), exported %(when)s from %(source)s.
-- Files: roblox-vault/My Game/Assets/Animation. Sukuna's R6 locomotion, both loops start at the RIGHT heel strike:
--   walk: %(wn)d samples, feet exactly planted at %(wstride).2f studs per stride (x scale)
--   run:  %(rn)d samples, feet exactly planted at %(rstride).2f studs per stride (x scale), short flight phase
-- Columns (BlenderSukuna layout): root r(3) p(3), neck r, rarm r, larm r, rleg r, lleg r, rleg p, lleg p.
-- Degrees / unscaled studs in RigAnimator space (legs relative to the upright body; leg p +Y = the leg slides up
-- into the torso, the R6 stand-in for a bending knee). In game the cycles are driven by distance walked:
-- GameStride / GameRunStride studs (x scale) per stride.
-- Played by RigAnimator for Sukuna (player Role "Boss" / SukunaCostume / dev kit / character attribute WalkStyle = "Sukuna").
local frames = {
%(wbody)s,
}
local runFrames = {
%(rbody)s,
}

local Cycle = {
	Frames = %(wn)d,
	FPS = %(fps)d,
	Stride = %(wstride).4f, -- walk: studs per stride where the feet are exactly planted (x character scale)
	RunStride = %(rstride).4f, -- run: same
	GameStride = %(gs).2f, -- studs per walk stride in game (x character scale)
	GameRunStride = %(grs).2f, -- studs per sprint stride in game (x character scale)
}
Cycle.frames = frames
Cycle.runFrames = runFrames

local V3 = Vector3.new
local ZERO = Vector3.zero

-- Catmull-Rom through the samples (wraps: the loops are seamless)
local function cr(a, b, c, d, t)
	local t2, t3 = t * t, t * t * t
	return 0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t2 + (-a + 3 * b - 3 * c + d) * t3)
end

local function sample(list, u, scale)
	local n = #list
	local x = (u %% 1) * n
	local i = math.floor(x)
	local t = x - i
	local f0, f1 = list[(i - 1) %% n + 1], list[i %% n + 1]
	local f2, f3 = list[(i + 1) %% n + 1], list[(i + 2) %% n + 1]
	local function c(j)
		return cr(f0[j], f1[j], f2[j], f3[j], t)
	end
	scale = scale or 1
	return {
		root = { r = V3(c(1), c(2), c(3)), p = V3(c(4), c(5), c(6)) * scale },
		neck = { r = V3(c(7), c(8), c(9)), p = ZERO },
		rarm = { r = V3(c(10), c(11), c(12)), p = ZERO },
		larm = { r = V3(c(13), c(14), c(15)), p = ZERO },
		rleg = { r = V3(c(16), c(17), c(18)), p = V3(c(22), c(23), c(24)) * scale },
		lleg = { r = V3(c(19), c(20), c(21)), p = V3(c(25), c(26), c(27)) * scale },
	}
end

-- walk pose at cycle position u (0..1, 0 = right heel strike) for a character of the given scale
function Cycle.Sample(u, scale)
	return sample(frames, u, scale)
end

-- sprint pose, same phase convention
function Cycle.SampleRun(u, scale)
	return sample(runFrames, u, scale)
end

return Cycle
""" % {"blend": os.path.basename(BLEND_PATH), "when": datetime.date.today().isoformat(), "source": source,
       "wn": len(wrows), "rn": len(rrows), "wbody": _fmt_rows(wrows), "rbody": _fmt_rows(rrows),
       "wstride": STRIDE, "rstride": rs["STRIDE"], "fps": FPS, "gs": GAME_STRIDE, "grs": GAME_RUN_STRIDE}


def m1_module(m1_j):
    rows = luau_rows(m1_j)
    cuts = [c - m1_core.CUTS[0] for c in m1_core.CUTS]
    hits = [h - m1_core.CUTS[0] for h in m1_core.HITS]
    return """-- ReplicatedStorage/Shared/SukunaM1 (ModuleScript, GENERATED - do not hand-edit)
-- Blender: %(blend)s, action SukunaM1_R6 (m1_core.py), exported %(when)s. Sukuna's 4-hit M1 combo, R6, 30 fps.
-- ONE continuous action cut at the hits (vault Rule 13): clip k ends exactly where clip k+1 begins.
--   1 right straight  2 left hook  3 low lunging right body blow  4 chambered right push-kick (stun finisher)
-- Rubber-band punches (Rule 17), legs turn with the torso (Rule 15), arms lead / head lags, feet planted.
-- Columns: root r(3) p(3), neck r, rarm r, larm r, rleg r, lleg r, rleg p, lleg p (RigAnimator space, unscaled).
local FPS = %(fps)d
local CUTS = { %(cuts)s }
local HITS = { %(hits)s }
local FRAMES = {
%(body)s,
}

local V3 = Vector3.new
local MASK = { root = 1, neck = 1, rarm = 1, larm = 1, rleg = 1, lleg = 1 }
local function pose(f)
	return {
		root = { f[1], f[2], f[3], p = V3(f[4], f[5], f[6]) },
		neck = { f[7], f[8], f[9] }, rarm = { f[10], f[11], f[12] }, larm = { f[13], f[14], f[15] },
		rleg = { f[16], f[17], f[18], p = V3(f[22], f[23], f[24]) },
		lleg = { f[19], f[20], f[21], p = V3(f[25], f[26], f[27]) },
	}
end

local clips = {}
for k = 1, #CUTS - 1 do
	local a, b = CUTS[k], CUTS[k + 1]
	local keys = {}
	for f = a, b do
		table.insert(keys, { t = (f - a) / FPS, ease = "linear", pose = pose(FRAMES[f + 1]) })
	end
	clips[k] = {
		length = (b - a) / FPS, fadeIn = (k == 1) and 0.07 or 0.04, fadeOut = (k == #CUTS - 1) and 0.22 or 0.3,
		hitstop = true, keys = keys, events = { { t = (HITS[k] - a) / FPS, name = "hit" } }, mask = MASK, baked = true,
	}
end
return clips
""" % {"blend": os.path.basename(BLEND_PATH), "when": datetime.date.today().isoformat(), "fps": FPS,
       "cuts": ", ".join(str(c) for c in cuts), "hits": ", ".join(str(h) for h in hits), "body": _fmt_rows(rows)}


def run_blender():
    import bpy
    from mathutils import Matrix

    def M4(R, t):
        return Matrix(((R[0][0], R[0][1], R[0][2], t[0]), (R[1][0], R[1][1], R[1][2], t[1]),
                       (R[2][0], R[2][1], R[2][2], t[2]), (0.0, 0.0, 0.0, 1.0)))

    def T3(m):
        return tuple(tuple(float(m[i][j]) for j in range(3)) for i in range(3))

    def action_fcurves(action):
        try:
            return list(action.fcurves)
        except Exception:
            pass
        out = []
        for layer in getattr(action, "layers", []):
            for strip in layer.strips:
                for cb in getattr(strip, "channelbags", []):
                    out.extend(cb.fcurves)
        return out

    def make_cyclic(obj, mode="REPEAT"):
        ad = obj.animation_data
        if not ad or not ad.action:
            return
        for fc in action_fcurves(ad.action):
            for m in list(fc.modifiers):
                fc.modifiers.remove(m)
            mod = fc.modifiers.new(type="CYCLES")
            mod.mode_before = mode
            mod.mode_after = mode

    def remove_old(scene):
        for name in (ARM_NAME, PATH_NAME, "WalkCam", "WalkCamAim", "WalkKeyLight", "Ground") + tuple(p[0] for p in PARTS):
            ob = bpy.data.objects.get(name)
            if ob:
                bpy.data.objects.remove(ob, do_unlink=True)
        for name in (ACTION_NAME, PATH_NAME + "_Action"):
            ac = bpy.data.actions.get(name)
            if ac:
                bpy.data.actions.remove(ac)
        a = bpy.data.armatures.get(ARM_NAME)
        if a:
            bpy.data.armatures.remove(a)
        for name, *_ in PARTS:
            me = bpy.data.meshes.get(name)
            if me:
                bpy.data.meshes.remove(me)

    # --------------------------------------------------------------- scene (the current one; our objects get a collection)
    scene = bpy.context.scene
    if EXPORT_ONLY:
        if bpy.data.objects.get(ARM_NAME) is None:
            raise RuntimeError("EXPORT_ONLY: build the rig first (set EXPORT_ONLY = False)")
    else:
        remove_old(scene)
        cube = bpy.data.objects.get("Cube")       # Blender's startup cube would sit inside the rig
        if cube and cube.type == "MESH" and len(cube.data.vertices) == 8:
            bpy.data.objects.remove(cube, do_unlink=True)
    coll = bpy.data.collections.get(SCENE_NAME)
    if coll is None:
        coll = bpy.data.collections.new(SCENE_NAME)
    if coll.name not in scene.collection.children:
        scene.collection.children.link(coll)
    scene.render.fps = FPS
    scene.frame_start = 1
    scene.frame_end = CYCLE_FRAMES
    scene.frame_set(1)

    if not EXPORT_ONLY:
        frames, info = build(n=CYCLE_FRAMES)

        # root-motion carrier: walks the rig forward at the authored speed so the planted feet stay put on the grid
        path = bpy.data.objects.new(PATH_NAME, None)
        path.empty_display_type = "ARROWS"
        path.empty_display_size = 0.6
        coll.objects.link(path)

        # armature
        arm_data = bpy.data.armatures.new(ARM_NAME)
        arm = bpy.data.objects.new(ARM_NAME, arm_data)
        coll.objects.link(arm)
        arm.parent = path
        arm_data.display_type = "STICK"
        arm.show_in_front = True
        bpy.context.view_layer.objects.active = arm
        for ob in bpy.context.view_layer.objects:
            ob.select_set(ob == arm)
        bpy.ops.object.mode_set(mode="EDIT")
        for name, parent, piv, tail in BONES:
            eb = arm_data.edit_bones.new(name)
            eb.head = r2b_vec(piv)
            eb.tail = r2b_vec(add(piv, tail))
            eb.roll = 0.0
            if parent:
                eb.parent = arm_data.edit_bones[parent]
                eb.use_connect = False
        bpy.ops.object.mode_set(mode="OBJECT")

        # R6 block meshes, each parented to its bone
        bpy.context.view_layer.update()
        for name, bone, centre, size, col in PARTS:
            hx, hy, hz = size[0] / 2, size[2] / 2, size[1] / 2      # Blender x, y(depth), z(height)
            verts = [(sx * hx, sy * hy, sz * hz) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
            faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
            me = bpy.data.meshes.new(name)
            me.from_pydata(verts, [], faces)
            me.update()
            ob = bpy.data.objects.new(name, me)
            coll.objects.link(ob)
            mat = bpy.data.materials.get(name + "_Mat") or bpy.data.materials.new(name + "_Mat")
            mat.diffuse_color = (col[0], col[1], col[2], 1.0)
            ob.data.materials.append(mat)
            if name == "R6_Head":
                bev = ob.modifiers.new("Rounded", "BEVEL")
                bev.width = 0.18
                bev.segments = 3
            ob.parent = arm
            ob.parent_type = "BONE"
            ob.parent_bone = bone
            bpy.context.view_layer.update()
            ob.matrix_world = arm.matrix_world @ M4(euler(0, 0, 0), r2b_vec(centre))

        # ground + camera + lights
        gme = bpy.data.meshes.get("Ground") or bpy.data.meshes.new("Ground")
        gme.clear_geometry()
        gme.from_pydata([(-20, 12, 0), (20, 12, 0), (20, -60, 0), (-20, -60, 0)], [], [(0, 1, 2, 3)])
        gme.update()
        ground = bpy.data.objects.new("Ground", gme)
        coll.objects.link(ground)
        gm = bpy.data.materials.get("Ground_Mat") or bpy.data.materials.new("Ground_Mat")
        gm.diffuse_color = (0.80, 0.80, 0.78, 1.0)
        if not gme.materials:
            gme.materials.append(gm)
        cam_data = bpy.data.cameras.new("WalkCam")
        cam_data.lens = 50
        cam = bpy.data.objects.new("WalkCam", cam_data)
        coll.objects.link(cam)
        cam.parent = path   # rides along: the ground slides past, the feet stay planted on it
        cam.location = (-13.0, -9.0, 4.2)
        con = cam.constraints.new("TRACK_TO")
        con.target = path
        con.track_axis = "TRACK_NEGATIVE_Z"
        con.up_axis = "UP_Y"
        scene.camera = cam
        aim = bpy.data.objects.new("WalkCamAim", None)
        coll.objects.link(aim)
        aim.parent = path
        aim.location = (0.0, 0.0, 2.6)
        con.target = aim
        key = bpy.data.lights.new("WalkKeyLight", "SUN")
        key.energy = 3.0
        kl = bpy.data.objects.new("WalkKeyLight", key)
        coll.objects.link(kl)
        kl.rotation_euler = (0.9, 0.2, -0.6)

        # --------------------------------------------------------------- keyframes (every frame: exact feet)
        bones = arm.data.bones
        rest = {bb.name: bb.matrix_local.copy() for bb in bones}
        restR = {n: m.to_3x3().to_4x4() for n, m in rest.items()}
        arm.animation_data_create()
        for pb in arm.pose.bones:
            pb.rotation_mode = "XYZ"

        def key_action(name, poses, loop):
            old = bpy.data.actions.get(name)
            if old:
                bpy.data.actions.remove(old)
            act = bpy.data.actions.new(name)
            act.use_fake_user = True
            arm.animation_data.action = act
            prev = {}
            count = len(poses) + (1 if loop else 0)   # a loop's last key repeats the first: seamless wrap
            for fi in range(count):
                pf = part_frames(poses[fi % len(poses)])
                pose_m = {n: M4(r2b_rot(R), r2b_vec(piv)) @ restR[n] for n, (R, piv) in pf.items()}
                for bname, parent, _, _ in BONES:
                    pb = arm.pose.bones[bname]
                    if parent is None:
                        basis = rest[bname].inverted() @ pose_m[bname]
                    else:
                        basis = rest[bname].inverted() @ rest[parent] @ pose_m[parent].inverted() @ pose_m[bname]
                    pb.location = basis.to_translation()
                    e = basis.to_euler("XYZ", prev[bname]) if bname in prev else basis.to_euler("XYZ")
                    prev[bname] = e
                    pb.rotation_euler = e
                    pb.keyframe_insert("location", frame=fi + 1, group=bname)
                    pb.keyframe_insert("rotation_euler", frame=fi + 1, group=bname)
            if loop:
                make_cyclic(arm, "REPEAT")
            return act

        run_frames, run_info = run_style.build_run()
        key_action(RUN_ACTION, run_frames, True)
        key_action(M1_ACTION, m1_core.build(), False)
        key_action(WC_ACTION, wcs_core.build(), False)
        key_action(FL_ACTION, flame_core.build(), False)
        key_action(ACTION_NAME, frames, True)          # the walk stays the rig's active action

        # root motion: STRIDE studs forward (-Y) per cycle, linear, repeating with offset
        path.animation_data_create()
        pa = bpy.data.actions.new(PATH_NAME + "_Action")
        path.animation_data.action = pa
        path.location = (0.0, 0.0, 0.0)
        path.keyframe_insert("location", frame=1)
        path.location = (0.0, -STRIDE, 0.0)
        path.keyframe_insert("location", frame=CYCLE_FRAMES + 1)
        for fc in action_fcurves(pa):
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"
        make_cyclic(path, "REPEAT_OFFSET")
        path.location = (0.0, 0.0, 0.0)

        # viewports: look through the walking camera, solid shading with material colours
        for window in bpy.context.window_manager.windows:
            for area in window.screen.areas:
                if area.type == "VIEW_3D":
                    sp = area.spaces.active
                    sp.region_3d.view_perspective = "CAMERA"
                    sp.shading.type = "SOLID"
                    sp.shading.color_type = "MATERIAL"
                    sp.overlay.show_floor = True

    # --------------------------------------------------------------- export: read the animation BACK out of Blender
    arm = bpy.data.objects[ARM_NAME]
    rest = {bb.name: bb.matrix_local.copy() for bb in arm.data.bones}
    restRi = {n: m.to_3x3().inverted() for n, m in rest.items()}

    def read_action(name, count):
        act = bpy.data.actions[name]
        arm.animation_data.action = act
        out = []
        for fi in range(count):
            scene.frame_set(fi + 1)
            parts_b = {}
            for bname, _, _, _ in BONES:
                pm = arm.pose.bones[bname].matrix     # armature space (in place: root motion is on the parent)
                parts_b[bname] = (T3(pm.to_3x3() @ restRi[bname]), tuple(pm.to_translation()))
            out.append(joints_from_parts(parts_b))
        return out

    walk_out = read_action(ACTION_NAME if not EXPORT_ONLY else ACTION_NAME, CYCLE_FRAMES)
    run_out = read_action(RUN_ACTION, run_style.RUN["CYCLE_FRAMES"])
    m1_out = read_action(M1_ACTION, m1_core.CUTS[-1] - m1_core.CUTS[0] + 1)
    wc_out = read_action(WC_ACTION, wcs_core.LENGTH + 1)
    fl_out = read_action(FL_ACTION, flame_core.LENGTH + 1)
    arm.animation_data.action = bpy.data.actions[ACTION_NAME]
    scene.frame_set(1)
    os.makedirs(OUT_DIR, exist_ok=True)
    text = luau_module(walk_out, run_out, "the '%s' + '%s' actions" % (ACTION_NAME, RUN_ACTION))
    with open(LUA_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    m1_text = m1_module(m1_out)
    with open(M1_LUA_PATH, "w", encoding="utf-8") as fh:
        fh.write(m1_text)
    with open(WC_LUA_PATH, "w", encoding="utf-8") as fh:
        fh.write(wcs_export.module(wc_out, os.path.basename(BLEND_PATH), "action '%s'" % WC_ACTION))
    with open(FL_LUA_PATH, "w", encoding="utf-8") as fh:
        fh.write(flame_export.module(fl_out, os.path.basename(BLEND_PATH), "action '%s'" % FL_ACTION))
    bpy.ops.wm.save_as_mainfile(filepath=BLEND_PATH)
    msg = "SukunaWalk_R6 v4: walk %d + run %d frames -> %s; M1 combo %d frames -> %s; World Cutting Slash %d frames -> %s; Flame Arrow %d frames -> %s; blend: %s" % (
        len(walk_out), len(run_out), LUA_PATH, len(m1_out), M1_LUA_PATH, len(wc_out), WC_LUA_PATH, len(fl_out), FL_LUA_PATH, bpy.data.filepath)
    print(msg)
    readme = bpy.data.texts.get("SukunaWalk_README") or bpy.data.texts.new("SukunaWalk_README")
    readme.clear()
    readme.write(msg + "\n\nActions: %s (walk, plays with root motion), %s (sprint loop), %s (M1 combo, cut at frames %s,"
                 " hits at %s). Pick one in the Action editor to view it. The rig is R6.\n"
                 "To re-export after editing keys: set EXPORT_ONLY = True near the top of the Blender part and run again.\n"
                 % (ACTION_NAME, RUN_ACTION, M1_ACTION, m1_core.CUTS, m1_core.HITS))
    return msg


if __name__ == "__main__":
    run_blender()
