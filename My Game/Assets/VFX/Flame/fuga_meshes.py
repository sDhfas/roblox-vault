# fuga_meshes.py - Blender (4.x) builder for the Fuga pillar meshes (2026-12-13).
# Reference: the Roblox Fuga recreation clip - one wide column of vertical streaks with a white core, a flared
# yellow fire skirt along the ground, then a collapse into a narrow capsule.
# Run inside Blender (Text Editor or the one-liner in the vault notes). Builds 3 objects and exports one FBX each
# next to this file (Assets/VFX/Flame/):
#   FugaPillarShell.fbx  thick-walled cylinder with deep vertical FLUTES (streak silhouette from every angle),
#                        a flared foot and a ragged top edge. Unit size: radius 1, height 4 (Z up).
#   FugaGroundSkirt.fbx  flared collar with flame-tongue upper edge (the yellow skirt at the column's foot).
#   FugaCapsule.fbx      long capsule (the column's collapse stage).
# Both shells are closed solids (outer wall + inner wall + rims) so they render from inside and outside in Roblox.
import bpy, bmesh, math, random, os

HERE = os.path.dirname(os.path.abspath(globals().get("__file__", bpy.data.filepath or ".")))
random.seed(1313)


def clear(names):
    for n in names:
        ob = bpy.data.objects.get(n)
        if ob:
            bpy.data.objects.remove(ob, do_unlink=True)
        me = bpy.data.meshes.get(n)
        if me:
            bpy.data.meshes.remove(me)


def solid_shell(name, segs, rings, radius_fn, height_fn, wall):
    """radius_fn(theta, v) -> outer radius; height_fn(theta, v) -> z. Inner wall = outer - wall. Closed solid."""
    bm = bmesh.new()
    outer, inner = [], []
    for j in range(rings + 1):
        v = j / rings
        ro, ri = [], []
        for i in range(segs):
            th = 2 * math.pi * i / segs
            r = radius_fn(th, v)
            z = height_fn(th, v)
            ro.append(bm.verts.new((r * math.cos(th), r * math.sin(th), z)))
            ri.append(bm.verts.new(((r - wall) * math.cos(th), (r - wall) * math.sin(th), z)))
        outer.append(ro)
        inner.append(ri)
    for j in range(rings):
        for i in range(segs):
            k = (i + 1) % segs
            bm.faces.new((outer[j][i], outer[j][k], outer[j + 1][k], outer[j + 1][i]))
            bm.faces.new((inner[j][k], inner[j][i], inner[j + 1][i], inner[j + 1][k]))
    for i in range(segs):  # rims (bottom + top)
        k = (i + 1) % segs
        bm.faces.new((outer[0][k], outer[0][i], inner[0][i], inner[0][k]))
        bm.faces.new((outer[-1][i], outer[-1][k], inner[-1][k], inner[-1][i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


# ---- 1. the pillar shell: deep flutes (vertical streaks), flared foot, ragged top
FLUTES = 22
phase = [random.uniform(0, 2 * math.pi) for _ in range(4)]
tops = [random.uniform(0.0, 0.16) for _ in range(FLUTES)]


def pillar_r(th, v):
    flute = 0.13 * math.sin(FLUTES * th + phase[0]) + 0.05 * math.sin(2 * FLUTES * th + phase[1]) \
        + 0.04 * math.sin(7 * th + phase[2])
    foot = 0.22 * (1 - v) ** 4          # flares out where it meets the ground
    return 1.0 + flute + foot


def pillar_z(th, v):
    k = int((th / (2 * math.pi)) * FLUTES) % FLUTES
    top = 4.0 * (1 - tops[k] * v ** 6)  # ragged top edge (each flute ends at its own height)
    return top * v


# ---- 2. the ground skirt: a flared collar with flame tongues on its upper edge
TONGUES = 13
tlen = [random.uniform(0.55, 1.0) for _ in range(TONGUES)]


def skirt_r(th, v):
    return 0.75 + 0.75 * v ** 0.7 + 0.06 * math.sin(5 * th + phase[3]) * v


def skirt_z(th, v):
    u = (th / (2 * math.pi)) * TONGUES
    k = int(u) % TONGUES
    f = abs(math.sin(math.pi * (u % 1.0)))  # 0 at the gap, 1 at the tongue's middle
    edge = 0.18 + 0.42 * tlen[k] * f ** 1.6
    return edge * v


def capsule(name):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=1.0)
    ob = bpy.context.active_object
    ob.name = name
    ob.data.name = name
    ob.scale = (0.5, 0.5, 4.0)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bpy.ops.object.shade_smooth()
    return ob


def export(ob, path):
    bpy.ops.object.select_all(action="DESELECT")
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.export_scene.fbx(filepath=path, use_selection=True, object_types={"MESH"},
                             apply_unit_scale=True, apply_scale_options="FBX_SCALE_ALL",
                             axis_forward="-Z", axis_up="Y", mesh_smooth_type="FACE")


def build():
    names = ["FugaPillarShell", "FugaGroundSkirt", "FugaCapsule"]
    clear(names)
    shell = solid_shell("FugaPillarShell", 132, 28, pillar_r, pillar_z, 0.06)
    skirt = solid_shell("FugaGroundSkirt", 117, 10, skirt_r, skirt_z, 0.05)
    cap = capsule("FugaCapsule")
    shell.location = (-4, 0, 0)
    skirt.location = (0, 0, 0)
    cap.location = (4, 0, 0)
    out = []
    for ob in (shell, skirt, cap):
        loc = ob.location.copy()
        ob.location = (0, 0, 0)
        p = os.path.join(HERE, ob.name + ".fbx")
        export(ob, p)
        ob.location = loc
        out.append(p)
    msg = "fuga_meshes: exported " + ", ".join(os.path.basename(p) for p in out) + " to " + HERE
    print(msg)
    try:
        bpy.context.window_manager.popup_menu(lambda s, c: s.layout.label(text=msg), title="Fuga meshes", icon="INFO")
    except Exception:
        pass
    return out


if __name__ == "__main__":
    build()
