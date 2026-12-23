# gravity_space.py -- Yuki "Star Rage: Gravity" v7 (Blender, 2026-12-21, user: "looks like goop falling. I want it to look
# like space time and mass are all building up there and pushing down in that area").
#   SpaceGrid  the fabric of space over the field: a square grid cut to a circle, sagging into a well in the middle.
#              Radius 1, rim at y 0, well bottom at y -1, so scaling Y in Roblox = how hard the mass bends space.
#   ThinHoop   hair-thin circle, radius 1 (waves of force, field edge)
#   MassRing   the bright ring round the black mass (faces the camera), radius 1
#   MassDisk   broken arcs of matter orbiting the mass, radius 1..2
import bpy, bmesh, math, os, random
OUT = os.path.dirname(os.path.abspath(__file__))
def well(r):
    f = lambda x: 1 / (1 + (x / 0.27) ** 2)
    return -(f(r) - f(1.0)) / (1 - f(1.0)) if r < 1 else 0.0
def obj(name, bm):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
def ribbon(bm, pts, w, up=(0, 0, 1), closed=False):
    """thin 3-sided tube through pts (visible from every side)"""
    from mathutils import Vector
    P = [Vector(p) for p in pts]; n = len(P); rings = []
    for i in range(n):
        t = (P[(i + 1) % n] - P[i - 1]) if closed else (P[min(i + 1, n - 1)] - P[max(i - 1, 0)])
        t.normalize(); s = t.cross(Vector(up)); s = s.normalized() if s.length > 1e-4 else Vector((1, 0, 0)); u = s.cross(t)
        rings.append([bm.verts.new(P[i] + (s * math.cos(a) + u * math.sin(a)) * w) for a in (math.pi / 2, math.pi * 7 / 6, math.pi * 11 / 6)])
    for i in range(n if closed else n - 1):
        a, b = rings[i], rings[(i + 1) % n]
        for k in range(3): bm.faces.new((a[k], a[(k + 1) % 3], b[(k + 1) % 3], b[k]))
def grid():
    bm = bmesh.new(); L = 6
    for ax in (0, 1):
        for i in range(-L, L + 1):
            c = i / (L + 0.55); h = math.sqrt(1 - c * c); n = 20 if abs(i) < 4 else 12; pts = []
            for k in range(n + 1):
                v = -1 + 2 * k / n; v = h * math.copysign(abs(v) ** 1.35, v)      # more points near the well
                x, y = (c, v) if ax == 0 else (v, c); pts.append((x, y, well(math.hypot(x, y))))
            ribbon(bm, pts, 0.0042)
    ribbon(bm, [(math.cos(a / 48 * 2 * math.pi), math.sin(a / 48 * 2 * math.pi), 0) for a in range(48)], 0.006, closed=True)
    return obj("SpaceGrid", bm)
def hoop(name, w, seg):
    bm = bmesh.new(); ribbon(bm, [(math.cos(a / seg * 2 * math.pi), math.sin(a / seg * 2 * math.pi), 0) for a in range(seg)], w, closed=True); return obj(name, bm)
def disk():
    random.seed(4); bm = bmesh.new()
    for k in range(13):
        r = 1.15 + 0.85 * (k / 12) ** 1.1; a0 = random.uniform(0, 6.28); span = random.uniform(1.2, 3.6); n = int(span * 5)
        for i in range(n):
            u0, u1 = i / n, (i + 1) / n; w = lambda u: 0.028 * math.sin(math.pi * u) ** 0.6 * (1.4 - r / 2) + 0.001
            q = []
            for u, sg in ((u0, -1), (u0, 1), (u1, 1), (u1, -1)):
                a = a0 + span * u; q.append(bm.verts.new((math.cos(a) * (r + sg * w(u)), math.sin(a) * (r + sg * w(u)), 0)))
            bm.faces.new(q); bm.faces.new([bm.verts.new(v.co - __import__('mathutils').Vector((0, 0, 0.004))) for v in reversed(q)])
    return obj("MassDisk", bm)
def build_and_export():
    out = {}
    for n in ("SpaceGrid", "ThinHoop", "MassRing", "MassDisk"):
        if n in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects[n])
    for o in (grid(), hoop("ThinHoop", 0.005, 56), hoop("MassRing", 0.035, 40), disk()):
        for x in bpy.context.view_layer.objects: x.select_set(False)
        o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, o.name + ".fbx"), use_selection=True, axis_forward="-Z", axis_up="Y", mesh_smooth_type="FACE")
        out[o.name] = [sum(len(p.vertices) - 2 for p in o.data.polygons), [round(v, 3) for v in o.dimensions]]
    return out
