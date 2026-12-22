# gravity_press.py -- Yuki "Star Rage: Gravity" v6 meshes (Blender, 2026-12-21, user: "should look like PRESSURE not rain").
# Replaces the falling needles. All radius 1, origin at the centre of the floor; Roblox scales them per axis.
#   PressDome   smooth flattened shell over the field: the squeezed air (ForceField material = only its edge glows)
#   PressFront  the weight itself: a wide shallow bell with ridges, sagging in the middle; dropped onto the field each beat
#   PressCracks jagged crack web in the floor: main cracks + branches, tapered, flat
#   PressSkirt  low lumpy roll of dust squeezed out along the ground when the weight lands
import bpy, bmesh, math, os, random
OUT = os.path.dirname(os.path.abspath(__file__))

def obj(name, bm, smooth=True):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = smooth
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o

def lathe(name, prof, seg, fn=None):
    """prof: [(radius, z)], fn(a, i, r, z) -> (r, z) wobble"""
    bm = bmesh.new(); rings = []
    for i, (r, z) in enumerate(prof):
        if r <= 1e-6: rings.append([bm.verts.new((0, 0, z))]); continue
        ring = []
        for k in range(seg):
            a = k / seg * 2 * math.pi; rr, zz = fn(a, i, r, z) if fn else (r, z)
            ring.append(bm.verts.new((math.cos(a) * rr, math.sin(a) * rr, zz)))
        rings.append(ring)
    for a, b in zip(rings, rings[1:]):
        for k in range(seg):
            k2 = (k + 1) % seg
            if len(a) == 1: bm.faces.new((a[0], b[k], b[k2]))
            elif len(b) == 1: bm.faces.new((a[k], b[0], a[k2]))
            else: bm.faces.new((a[k], b[k], b[k2], a[k2]))
    return obj(name, bm)

def dome():
    pr = [(0, 0.42)] + [(math.sin(i / 9 * math.pi / 2), 0.42 * math.cos(i / 9 * math.pi / 2) ** 0.8) for i in range(1, 10)]
    return lathe("PressDome", pr, 48)

def front():
    pr = [(0, 0.0)]
    for i in range(1, 15):
        r = i / 14; pr.append((r, 0.16 * r ** 2.2 + 0.022 * math.sin(r * math.pi * 7) * (0.3 + r)))
    pr += [(1.02, 0.10), (0.97, 0.05)]                       # rolled lip
    return lathe("PressFront", pr, 48, lambda a, i, r, z: (r * (1 + 0.02 * math.sin(a * 5 + i * 0.5)), z + 0.012 * r * math.sin(a * 7 - i * 0.6)))

def skirt():
    pr = [(0.80, 0.0), (0.85, 0.07), (0.92, 0.12), (0.98, 0.10), (1.02, 0.045), (1.0, 0.0)]
    def f(a, i, r, z):
        b = 0.5 + 0.5 * math.sin(a * 11) * math.sin(a * 4 + 1.3); return r + 0.05 * (b - 0.5), z * (0.55 + 0.75 * b)
    return lathe("PressSkirt", pr, 64, f)

def cracks():
    random.seed(12); bm = bmesh.new()
    def crack(x, y, ang, length, w, depth):
        n = max(3, int(length / 0.09)); pts = [(x, y, ang)]
        for i in range(n):
            ang += random.uniform(-0.55, 0.55) * (0.6 if i % 2 else 1.0)
            x += math.cos(ang) * length / n; y += math.sin(ang) * length / n; pts.append((x, y, ang))
            if depth and i > 0 and random.random() < 0.38:
                crack(x, y, ang + random.choice((-1, 1)) * random.uniform(0.5, 1.0), length * (1 - i / n) * 0.6 + 0.05, w * 0.55, depth - 1)
        prev = None
        for i, (px, py, a) in enumerate(pts):
            u = i / n; hw = w * (1 - u) ** 0.8 * random.uniform(0.7, 1.25)
            nx, ny = -math.sin(a) * hw, math.cos(a) * hw
            cur = (bm.verts.new((px + nx, py + ny, 0)), bm.verts.new((px - nx, py - ny, 0))) if i < n else (bm.verts.new((px, py, 0)),)
            if prev: bm.faces.new((prev[0], prev[1], cur[1], cur[0]) if len(cur) == 2 else (prev[0], prev[1], cur[0]))
            prev = cur
    for k in range(11):
        a = k / 11 * 2 * math.pi + random.uniform(-0.18, 0.18)
        crack(math.cos(a) * 0.05, math.sin(a) * 0.05, a, random.uniform(0.68, 0.92), 0.02, 1)
    geo = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:])     # a hair of thickness so it is not culled / z-fighting
    bmesh.ops.translate(bm, verts=[v for v in geo["geom"] if isinstance(v, bmesh.types.BMVert)], vec=(0, 0, 0.01))
    return obj("PressCracks", bm, False)

def build_and_export():
    out = {}
    for n in ("PressDome", "PressFront", "PressCracks", "PressSkirt"):
        if n in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects[n])
    for o in (dome(), front(), cracks(), skirt()):
        for x in bpy.context.view_layer.objects: x.select_set(False)
        o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, o.name + ".fbx"), use_selection=True, axis_forward="-Z", axis_up="Y", mesh_smooth_type="FACE")
        out[o.name] = sum(len(p.vertices) - 2 for p in o.data.polygons)
    return out
