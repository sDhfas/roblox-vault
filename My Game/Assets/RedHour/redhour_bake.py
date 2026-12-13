# Red Hour: bake the Blender film to JSON for Roblox (Roblox axes, stage space).
# Per frame: every actor's root joint position + each bone's world rotation DELTA from its rest (quaternion),
# camera CFrame + vertical FOV, the finger's base/tip/up + visibility, and the timeline markers.
import bpy, json, math
from mathutils import Matrix, Vector, Quaternion
C = Matrix(((-1, 0, 0), (0, 0, 1), (0, 1, 0)))
def v_r(v): return C @ Vector(v)
def q_r(m3):
    q = (C @ m3 @ C).to_quaternion()
    return [round(q.x, 5), round(q.y, 5), round(q.z, 5), round(q.w, 5)]
sc = bpy.context.scene
F0, F1 = sc.frame_start, sc.frame_end
ACTORS = {"Feeder": "Feeder_Rig", "Vessel": "Vessel_Rig", "BugMan": "BugMan_Rig"}
BONES = ["LowerTorso", "UpperTorso", "Head", "RightUpperArm", "RightLowerArm", "RightHand", "LeftUpperArm", "LeftLowerArm", "LeftHand",
         "RightUpperLeg", "RightLowerLeg", "RightFoot", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot"]
out = {"fps": sc.render.fps, "frames": F1 - F0 + 1, "bones": BONES,
       "markers": {m.name: m.frame - F0 for m in sc.timeline_markers}, "actors": {}, "camera": [], "finger": []}
rest = {}
for a, n in ACTORS.items():
    rig = bpy.data.objects[n]
    rest[a] = {b: rig.data.bones[b].matrix_local.to_3x3().normalized() for b in BONES}
    out["actors"][a] = {"root": [], "rot": [], "scale": [],
                        "restRoot": list(v_r(rig.data.bones["LowerTorso"].head_local)),
                        "restHeight": rig.data.bones["Head"].tail_local.z}
cam = bpy.data.objects["RH_Cam"]
fin = bpy.data.objects["Finger"]
for f in range(F0, F1 + 1):
    sc.frame_set(f)
    for a, n in ACTORS.items():
        rig = bpy.data.objects[n]
        mw = rig.matrix_world
        rot = mw.to_3x3().normalized()
        root = mw @ rig.pose.bones["LowerTorso"].head
        out["actors"][a]["root"].append([round(x, 4) for x in v_r(root)])
        out["actors"][a]["scale"].append(round(mw.to_scale().x, 4))
        rows = []
        for b in BONES:
            pm = (rot @ rig.pose.bones[b].matrix.to_3x3().normalized())
            delta = pm @ rest[a][b].inverted()
            rows.append(q_r(delta))
        out["actors"][a]["rot"].append(rows)
    m = cam.matrix_world
    R = (C @ m.to_3x3().normalized())
    q = R.to_quaternion()
    fov = math.degrees(2 * math.atan((cam.data.sensor_height / 2) / cam.data.lens))
    out["camera"].append([round(x, 4) for x in v_r(m.translation)] + [round(q.x, 5), round(q.y, 5), round(q.z, 5), round(q.w, 5), round(fov, 3)])
    fm = fin.matrix_world
    base = fm @ Vector((0, 0, 0)); tip = fm @ Vector((0, -1.3, -.24)); up = (fm.to_3x3() @ Vector((0, 0, 1))).normalized()
    out["finger"].append([0 if fin.hide_render else 1] + [round(x, 4) for x in v_r(base)] + [round(x, 4) for x in v_r(tip)] + [round(x, 4) for x in v_r(up)])
path = bpy.path.abspath("//redhour_bake.json")
with open(path, "w") as fh:
    json.dump(out, fh, separators=(",", ":"))
bake_info = {"path": path, "frames": out["frames"], "markers": out["markers"]}
print(bake_info)
