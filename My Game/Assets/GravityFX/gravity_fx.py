# gravity_fx.py -- Yuki "Star Rage: Gravity" VFX meshes (Blender, 2026-12-13, user: "improve the things falling down
# from the sky in Blender" + "giant purple ring needs to be toned down / revamped with Blender").
#   GravityShard : the falling gravity streak. A long twisted needle: sharp heavy tip at the BOTTOM (it falls tip-first),
#                  fat belly just above it, then a long thin tail that twists like it is being dragged down. 1 stud tall
#                  in the export (scaled in Roblox), origin at the tip. 8 sides, ~200 tris.
#   GravityShardGlow : the same needle, fatter and shorter, for the neon sheath around the dark core.
#   GravityRing  : replaces the thick neon shockwave donut for this move. A thin flat glyph ring: 9 tapered arc blades
#                  with gaps, an inner hairline circle and 36 tick marks pointing at the centre. Radius 1 (scaled in
#                  Roblox), 0.02 thick. ~700 tris. Reads as a gravity seal on the floor, not a pink tyre.
# Run in Blender: exec(open(path).read()); writes FBX files next to this script (Assets/GravityFX/).
import bpy, bmesh, math, os
from mathutils import Vector, Matrix

OUT = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else OUT_DIR

def new_obj(name, bm):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob

def shard(name, length=1.0, belly=0.085, sides=8, twist=1.1, tail_r=0.004):
    """lathe a profile along +Z (tip at z=0, tail at z=length) with a twist; returns object"""
    bm = bmesh.new()
    # profile: (z fraction, radius fraction) - sharp tip, belly at 12%, long taper with a slight wobble
    prof = [(0.0, 0.0), (0.03, 0.45), (0.07, 0.85), (0.12, 1.0), (0.2, 0.9), (0.32, 0.68), (0.45, 0.5),
            (0.6, 0.34), (0.75, 0.2), (0.88, 0.1), (1.0, 0.0)]
    rings = []
    for zf, rf in prof:
        z = zf * length
        r = rf * belly + (tail_r if 0 < zf < 1 else 0)
        rot = twist * zf * math.pi
        if rf == 0:
            rings.append([bm.verts.new((0, 0, z))])
            continue
        ring = []
        for i in range(sides):
            a = i / sides * 2 * math.pi + rot
            # slightly flattened cross-section (blade-like) so it catches light differently as it twists
            ring.append(bm.verts.new((math.cos(a) * r, math.sin(a) * r * 0.7, z)))
        rings.append(ring)
    for a, b in zip(rings, rings[1:]):
        if len(a) == 1:
            for i in range(sides):
                bm.faces.new((a[0], b[(i + 1) % sides], b[i]))
        elif len(b) == 1:
            for i in range(sides):
                bm.faces.new((a[i], a[(i + 1) % sides], b[0]))
        else:
            for i in range(sides):
                bm.faces.new((a[i], a[(i + 1) % sides], b[(i + 1) % sides], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = new_obj(name, bm)
    for p in ob.data.polygons:
        p.use_smooth = True
    return ob

def flecks(name, n=5):
    """tiny debris chips dragged down beside the needle (separate small mesh so they can be toggled)"""
    bm = bmesh.new()
    import random
    random.seed(7)
    for i in range(n):
        c = Vector((random.uniform(-0.12, 0.12), random.uniform(-0.12, 0.12), random.uniform(0.15, 0.7)))
        s = random.uniform(0.012, 0.025)
        res = bmesh.ops.create_icosphere(bm, subdivisions=0, radius=s)
        m = Matrix.Translation(c) @ Matrix.Diagonal((1, 1, 2.5, 1))
        bmesh.ops.transform(bm, matrix=m, verts=res["verts"])
    return new_obj(name, bm)

def glyph_ring(name, R=1.0, blades=9, gap=0.28, width=0.045, thick=0.02, ticks=36):
    bm = bmesh.new()
    seg = 2 * math.pi / blades
    def quad_strip(a0, a1, rin_fn, rout_fn, steps=10):
        top_in, top_out, bot_in, bot_out = [], [], [], []
        for s in range(steps + 1):
            u = s / steps
            a = a0 + (a1 - a0) * u
            ri, ro = rin_fn(u), rout_fn(u)
            ca, sa = math.cos(a), math.sin(a)
            top_in.append(bm.verts.new((ca * ri, sa * ri, thick / 2)))
            top_out.append(bm.verts.new((ca * ro, sa * ro, thick / 2)))
            bot_in.append(bm.verts.new((ca * ri, sa * ri, -thick / 2)))
            bot_out.append(bm.verts.new((ca * ro, sa * ro, -thick / 2)))
        for s in range(steps):
            bm.faces.new((top_in[s], top_out[s], top_out[s + 1], top_in[s + 1]))
            bm.faces.new((bot_in[s + 1], bot_out[s + 1], bot_out[s], bot_in[s]))
            bm.faces.new((top_out[s], bot_out[s], bot_out[s + 1], top_out[s + 1]))
            bm.faces.new((top_in[s + 1], bot_in[s + 1], bot_in[s], top_in[s]))
    # tapered blades: thickest in the middle, needle points at both ends (like a brush stroke)
    for b in range(blades):
        a0 = b * seg + gap * seg / 2
        a1 = (b + 1) * seg - gap * seg / 2
        w = lambda u: width * (0.15 + 0.85 * math.sin(math.pi * u) ** 0.7)
        quad_strip(a0, a1, lambda u: R - w(u) / 2, lambda u: R + w(u) / 2)
    # inner hairline circle
    quad_strip(0, 2 * math.pi, lambda u: R * 0.82 - 0.006, lambda u: R * 0.82 + 0.006, steps=64)
    # ticks pointing inward, every 4th longer
    for t in range(ticks):
        a = t / ticks * 2 * math.pi
        L = 0.09 if t % 4 == 0 else 0.045
        r0, r1 = R * 0.86, R * 0.86 + L
        hw = 0.006
        ca, sa = math.cos(a), math.sin(a)
        px, py = -sa * hw, ca * hw
        vs = [bm.verts.new((ca * r0 + px, sa * r0 + py, thick / 2)), bm.verts.new((ca * r1 + px, sa * r1 + py, thick / 2)),
              bm.verts.new((ca * r1 - px, sa * r1 - py, thick / 2)), bm.verts.new((ca * r0 - px, sa * r0 - py, thick / 2))]
        bm.faces.new(vs)
    return new_obj(name, bm)

def build_and_export():
    for n in ("GravityShard", "GravityShardGlow", "GravityFlecks", "GravityRing"):
        o = bpy.data.objects.get(n)
        if o:
            bpy.data.objects.remove(o)
    core = shard("GravityShard", belly=0.085, twist=1.1)
    glow = shard("GravityShardGlow", length=0.8, belly=0.15, twist=0.6, sides=8)
    fl = flecks("GravityFlecks")
    ring = glyph_ring("GravityRing")
    # line them up for the preview render
    core.location = (-1.2, 0, 0); glow.location = (-0.8, 0, 0); fl.location = (-1.2, 0, 0); ring.location = (1.2, 0, 0)
    out = {}
    for ob in (core, glow, fl, ring):
        bpy.ops.object.select_all(action="DESELECT")
        loc = ob.location.copy()
        ob.location = (0, 0, 0)
        ob.select_set(True)
        bpy.context.view_layer.objects.active = ob
        path = os.path.join(OUT, ob.name + ".fbx")
        # Blender Z-up -> Roblox Y-up handled by the FBX axis settings
        bpy.ops.export_scene.fbx(filepath=path, use_selection=True, axis_forward="-Z", axis_up="Y",
                                 apply_unit_scale=True, global_scale=1.0, mesh_smooth_type="FACE")
        ob.location = loc
        out[ob.name] = (path, len(ob.data.polygons))
    return out
