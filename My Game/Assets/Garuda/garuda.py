
# garuda.py -- Yuki Tsukumo's shikigami GARUDA, modelled + animated in Blender (Rule 14). Session 31.
# Look (from the user's refs): a bone serpent -- bulb skull with a single black eye + orange pupil on each side,
# two long flat prongs out of the snout (stacked, slightly open like tweezers), ~26 plated vertebrae that taper
# to the tail, blue-violet crystal blades fanning off the spine (swept back), and a forked prong tail tip.
# Units are Roblox studs (1 Blender unit = 1 stud). Every mesh points FORWARD along +Y, UP along +Z.
# Colour comes from ONE tiny palette texture (UVs point at colour cells) so each piece is a single MeshPart.
import bpy, bmesh, math, os
from mathutils import Vector, Matrix, Euler

D = os.path.dirname(os.path.abspath(__file__))
PAL = {  # cell index: colour (sRGB 0-1)
    0: (0.84, 0.84, 0.75),   # bone
    1: (0.72, 0.73, 0.64),   # bone shade (undersides, plate gaps)
    2: (0.74, 0.77, 0.96),   # crystal blade (pale lavender; Roblox night light saturates it)
    3: (0.55, 0.58, 0.82),   # blade dark edge
    4: (0.04, 0.04, 0.05),   # eye black
    5: (1.00, 0.48, 0.10),   # pupil orange
    6: (0.90, 0.91, 0.87),   # prongs (pale)
    7: (0.62, 0.63, 0.55),   # deep crease
}
CELLS = 4  # 4x4 grid

def palette_image(path=None):
    size = 256   # 64 px cells: Roblox mip-maps a 16 px cell into its neighbours (black eye bled into the bone)
    img = bpy.data.images.get("GarudaPalette") or bpy.data.images.new("GarudaPalette", size, size, alpha=False)
    px = [0.0] * (size * size * 4)
    cs = size // CELLS
    for y in range(size):
        for x in range(size):
            idx = (y // cs) * CELLS + (x // cs)
            c = PAL.get(idx, (1, 0, 1))
            i = (y * size + x) * 4
            px[i:i + 4] = [c[0] ** 2.2, c[1] ** 2.2, c[2] ** 2.2, 1.0]   # store linear, saves as sRGB
    img.pixels = px
    if path:
        img.filepath_raw = path; img.file_format = 'PNG'; img.save()
    return img

def uv_of(cell):
    cx = (cell % CELLS + 0.5) / CELLS
    cy = (cell // CELLS + 0.5) / CELLS
    return (cx, cy)

class MB:
    """tiny mesh builder: add faces with a palette cell each"""
    def __init__(s): s.v = []; s.f = []
    def vert(s, p): s.v.append(Vector(p)); return len(s.v) - 1
    def face(s, idx, cell): s.f.append((list(idx), cell))
    def ring(s, y, rx, rz, n, cz=0.0, rot=0.0, squash=None):
        out = []
        for i in range(n):
            a = rot + 2 * math.pi * i / n
            x = math.cos(a) * rx; z = math.sin(a) * rz + cz
            if squash: z *= squash(a)
            out.append(s.vert((x, y, z)))
        return out
    def bridge(s, r1, r2, cellfn):
        n = len(r1)
        for i in range(n):
            j = (i + 1) % n
            s.face([r1[i], r1[j], r2[j], r2[i]], cellfn(i))
    def cap(s, r, cell, flip=False):
        s.face(list(reversed(r)) if flip else list(r), cell)
    def box(s, center, size, rot=Matrix.Identity(3), cell=0):
        cx, cy, cz = center; hx, hy, hz = size[0] / 2, size[1] / 2, size[2] / 2
        P = [rot @ Vector((x, y, z)) + Vector(center) for x in (-hx, hx) for y in (-hy, hy) for z in (-hz, hz)]
        ids = [s.vert(p) for p in P]
        # index = ix*4 + iy*2 + iz
        q = lambda a, b, c, d: s.face([ids[a], ids[b], ids[c], ids[d]], cell)
        q(0, 1, 3, 2); q(4, 6, 7, 5); q(0, 4, 5, 1); q(2, 3, 7, 6); q(0, 2, 6, 4); q(1, 5, 7, 3)
    def build(s, name, smooth=False):
        me = bpy.data.meshes.new(name)
        bm = bmesh.new()
        bv = [bm.verts.new(p) for p in s.v]
        uvl = bm.loops.layers.uv.new("UVMap")
        for idx, cell in s.f:
            try:
                f = bm.faces.new([bv[i] for i in idx])
            except ValueError:
                continue
            for l in f.loops:
                l[uvl].uv = uv_of(cell)
            f.smooth = smooth
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me); bm.free()
        ob = bpy.data.objects.new(name, me)
        return ob

# ------------------------------------------------------------------ pieces
def blade(mb, base, direction, length, width=0.2, thick=0.05, twist=0.0):
    """long thin crystal shard (stretched diamond), from base outward along direction"""
    d = Vector(direction).normalized()
    side = d.cross(Vector((0, 0, 1)))
    if side.length < 1e-3: side = d.cross(Vector((1, 0, 0)))
    side.normalize()
    up = side.cross(d).normalized()
    side, up = (side * math.cos(twist) + up * math.sin(twist)), (up * math.cos(twist) - side * math.sin(twist))
    b = Vector(base)
    tip = b + d * length
    mid = b + d * (length * 0.28)
    root = b - d * 0.05
    a = mb.vert(root); t = mb.vert(tip)
    l = mb.vert(mid + side * width); r = mb.vert(mid - side * width)
    u = mb.vert(mid + up * thick); dn = mb.vert(mid - up * thick)
    for (p, q, cell) in ((l, u, 2), (u, r, 2), (r, dn, 3), (dn, l, 3)):
        mb.face([a, p, q], cell); mb.face([p, t, q], cell)

def vertebra(name, blades=(), length=0.62):
    """one plated vertebra, centred on origin, forward +Y. blades = [(roll_deg, sweep_deg, len)]
    rounded spool with a raised dorsal ridge and a flared front rim that overlaps the next plate (scale look)"""
    mb = MB(); n = 10
    hy = length / 2
    ridge = lambda a: 1 + 0.34 * max(0.0, math.sin(a)) ** 4      # raised spine ridge on top
    rot = math.pi / 2                                              # a vertex sits exactly on top
    r0 = mb.ring(-hy, 0.25, 0.23, n, rot=rot, squash=ridge)
    r1 = mb.ring(-hy * 0.35, 0.36, 0.34, n, rot=rot, squash=ridge)
    r2 = mb.ring(hy * 0.45, 0.42, 0.40, n, rot=rot, squash=ridge)
    r3 = mb.ring(hy * 0.80, 0.45, 0.43, n, rot=rot, squash=ridge)    # plate rim
    r4 = mb.ring(hy, 0.34, 0.32, n, rot=rot, squash=ridge)
    under = lambda i: 1 if 3 <= i <= 6 else 0
    mb.bridge(r0, r1, lambda i: 1)
    mb.bridge(r1, r2, lambda i: 1 if under(i) else 0)
    mb.bridge(r2, r3, lambda i: 1 if under(i) else 0)
    mb.bridge(r3, r4, lambda i: 1)                                  # soft crease under the rim
    mb.cap(r0, 7, flip=True); mb.cap(r4, 1)
    for (roll, sweep, ln) in blades:
        rr = math.radians(roll); sw = math.radians(sweep)
        radial = Vector((math.cos(rr), 0, math.sin(rr)))
        direction = (radial * math.cos(sw) - Vector((0, 1, 0)) * math.sin(sw))
        base = radial * 0.34
        blade(mb, base, direction, ln, width=0.17 + 0.03 * ln, thick=0.05, twist=0.25)
    return mb.build(name)

def head(name="GarudaHead"):
    mb = MB()
    n = 10
    # skull profile along Y: (y, rx, rz, cz) -- big rounded cranium at the back, narrowing snout to the front
    prof = [(-0.95, 0.18, 0.16, 0.05), (-0.85, 0.42, 0.40, 0.10), (-0.62, 0.62, 0.58, 0.14), (-0.30, 0.70, 0.64, 0.16),
            (0.05, 0.64, 0.56, 0.12), (0.38, 0.48, 0.40, 0.06), (0.66, 0.30, 0.26, 0.02), (0.86, 0.22, 0.20, 0.0),
            (0.98, 0.20, 0.18, 0.0)]
    crown = lambda k: (lambda a: 1 + (0.22 if k <= 4 else 0.08) * max(0.0, math.sin(a)) ** 3 - 0.06 * abs(math.cos(a)) ** 6)
    rings = [mb.ring(y, rx, rz, n, cz=cz, rot=math.pi / 2, squash=crown(k)) for k, (y, rx, rz, cz) in enumerate(prof)]
    for k in range(len(rings) - 1):
        mb.bridge(rings[k], rings[k + 1], lambda i: 1 if 3 <= i <= 6 else 0)
    mb.cap(rings[0], 1, flip=True); mb.cap(rings[-1], 7)
    # eyes: black socket disc + orange pupil, on both sides, slightly forward of centre
    for sx in (-1, 1):
        ex = sx * 0.62
        er = mb.ring(0, 0.25, 0.25, 10)
        # turn the ring to face sideways
        for vi in er:
            p = mb.v[vi]
            mb.v[vi] = Vector((ex + sx * 0.04, -0.02 + p.x, 0.16 + p.z))
        c = mb.vert((ex + sx * 0.10, -0.02, 0.16))
        for i in range(10):
            j = (i + 1) % 10
            mb.face([er[i], er[j], c] if sx > 0 else [er[j], er[i], c], 4)
        pr = []
        for i in range(6):
            a = 2 * math.pi * i / 6
            pr.append(mb.vert((ex + sx * 0.115, 0.02 + math.cos(a) * 0.06, 0.16 + math.sin(a) * 0.06)))
        mb.face(pr if sx > 0 else list(reversed(pr)), 5)
    # prongs: two long flat rods out of the snout, stacked, opening slightly (tweezers)
    for sz, ang in ((1, 4.0), (-1, -4.0)):
        rot = Matrix.Rotation(math.radians(ang), 3, 'X')
        L = 2.5
        ctr = Vector((0, 0.98 + L / 2, sz * 0.09))
        ctr = Vector((0, 0.98, sz * 0.09)) + rot @ Vector((0, L / 2, 0))
        mb.box(tuple(ctr), (0.24, L, 0.08), rot, cell=6)
    return mb.build(name)

def tail(name="GarudaTail"):
    mb = MB(); n = 8
    r0 = mb.ring(0.25, 0.22, 0.20, n, rot=math.pi / 8)
    r1 = mb.ring(-0.10, 0.18, 0.16, n, rot=math.pi / 8)
    r2 = mb.ring(-0.30, 0.12, 0.10, n, rot=math.pi / 8)
    mb.bridge(r0, r1, lambda i: 0); mb.bridge(r1, r2, lambda i: 1)
    mb.cap(r0, 0); mb.cap(r2, 1, flip=True)
    for sx, ang in ((1, 6), (-1, -6)):
        rot = Matrix.Rotation(math.radians(ang), 3, 'Z')
        L = 1.9
        ctr = Vector((sx * 0.06, -0.30, 0)) + rot @ Vector((0, -L / 2, 0))
        mb.box(tuple(ctr), (0.09, L, 0.06), rot, cell=6)
    return mb.build(name)

# ------------------------------------------------------------------ assembly
N_SEG = 34
SPACING = 0.50          # studs between vertebra centres at full size (scaled by each vertebra's size)
HEAD_GAP = 1.05         # head centre -> first vertebra
def seg_scale(i):
    """thickness profile: thin neck, full chest, long taper to the tail"""
    u = i / (N_SEG - 1)
    neck = 0.82 + 0.18 * min(1, i / 3)
    return 1.12 * neck * (1.0 - 0.66 * max(0, (u - 0.28) / 0.72) ** 1.1)
# blade layout (refs: shards stick out radially in all directions, swept back, more of them near the front)
BLADES = {1: [(20, 35, 1.9), (160, 35, 1.9)], 4: [(-35, 40, 2.2), (215, 40, 2.2)], 7: [(70, 45, 2.0), (110, 45, 2.0)],
          10: [(0, 38, 2.3), (180, 38, 2.3)], 13: [(-60, 42, 1.9), (240, 42, 1.9)], 16: [(35, 45, 2.0), (145, 45, 2.0)],
          19: [(-20, 45, 1.8), (200, 45, 1.8)], 22: [(80, 50, 1.7), (100, 50, 1.7)], 25: [(10, 50, 1.6), (170, 50, 1.6)],
          29: [(-45, 50, 1.6), (225, 50, 1.6)]}
VARIANTS = {}   # blade layout -> mesh name (so identical layouts share a mesh)

def build_scene():
    sc = bpy.data.scenes.get("Garuda") or bpy.data.scenes.new("Garuda")
    bpy.context.window.scene = sc
    for o in list(sc.collection.all_objects): bpy.data.objects.remove(o)
    sc.render.fps = 30
    pal = palette_image(os.path.join(D, "GarudaPalette.png"))
    mat = bpy.data.materials.get("GarudaMat") or bpy.data.materials.new("GarudaMat")
    mat.use_nodes = True
    nt = mat.node_tree; bsdf = nt.nodes["Principled BSDF"]
    tex = nt.nodes.get("PalTex") or nt.nodes.new("ShaderNodeTexImage"); tex.name = "PalTex"; tex.image = pal
    tex.interpolation = 'Closest'
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.55
    col = bpy.data.collections.get("GarudaParts") or bpy.data.collections.new("GarudaParts")
    if col.name not in sc.collection.children: sc.collection.children.link(col)
    def put(ob):
        ob.data.materials.clear(); ob.data.materials.append(mat); col.objects.link(ob); return ob
    parts = {"head": put(head())}
    plain = put(vertebra("GarudaVert"))
    plain.hide_render = True; plain.hide_viewport = True
    parts["vert"] = plain
    segs = []
    for i in range(N_SEG):
        if i in BLADES:
            ob = put(vertebra(f"GarudaVertB{i:02d}", BLADES[i]))
        else:
            ob = bpy.data.objects.new(f"GarudaSeg{i:02d}", plain.data); col.objects.link(ob)
        s = seg_scale(i); ob.scale = (s, s, s)
        segs.append(ob)
    tl = put(tail()); tl.scale = (seg_scale(N_SEG - 1),) * 3
    parts["segs"] = segs; parts["tail"] = tl
    # render setup
    sc.render.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE_NEXT'
    w = bpy.data.worlds.get("GarudaWorld") or bpy.data.worlds.new("GarudaWorld"); w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.92, 0.92, 0.95, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.8
    sc.world = w
    if not sc.camera:
        cd = bpy.data.cameras.new("GCam"); co = bpy.data.objects.new("GCam", cd); sc.collection.objects.link(co); sc.camera = co
    sun = bpy.data.lights.new("GSun", "SUN"); sun.energy = 3.2
    so = bpy.data.objects.new("GSun", sun); sc.collection.objects.link(so); so.rotation_euler = (math.radians(40), math.radians(10), math.radians(35))
    sc.render.resolution_x = 640; sc.render.resolution_y = 480
    return parts

def lay_straight(parts):
    """static pose for the model sheet: body laid out in a gentle S along -Y behind the head"""
    parts["head"].location = (0, 0, 0); parts["head"].rotation_euler = (0, 0, 0)
    for i, ob in enumerate(parts["segs"]):
        y = -(HEAD_GAP + i * SPACING)
        ob.location = (math.sin(i * 0.25) * 0.8, y, 0); ob.rotation_euler = (0, 0, math.cos(i * 0.25) * 0.2)
    k = N_SEG
    parts["tail"].location = (math.sin(k * 0.25) * 0.8, -(HEAD_GAP + k * SPACING) + 0.05, 0)

def cam(pos, look, lens=35):
    sc = bpy.context.scene; co = sc.camera
    co.location = pos; co.rotation_euler = (Vector(look) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); co.data.lens = lens

def render(path):
    sc = bpy.context.scene; sc.render.filepath = path
    bpy.ops.render.render(write_still=True, scene=sc.name)

# ================================================================== ANIMATION: circling dragon loop
# Everything is in PLAYER space: origin on the ground under the player, Blender Z up, HRP at z = 3.
# 1) a closed loop path around the player (radius ~5.2, weaving up/down 3x per lap + in/out)
# 2) the path is resampled by ARC LENGTH, so the head glides at a constant speed
# 3) each piece sits a fixed arc distance behind the head -> every curve the head draws flows down the body
# 4) a travelling wave (lateral + vertical) runs head -> tail on top, growing toward the tail (whip)
# 5) the body banks into the turn (roll from curvature) and the head pitches a touch toward the player
# The exact same math runs in Roblox (Shared.GarudaPath), fed by the baked arc-length table.
LOOP_T = 7.0            # seconds per lap
HRP_Z = 3.0
M = 240                 # arc-length samples in the baked table
WAVE = dict(lat_amp=0.24, lat_k=2.1, lat_w=4.6, vert_amp=0.16, vert_k=1.6, vert_w=3.7, tail_gain=0.9)
BANK_GAIN, BANK_MAX = 2.0, math.radians(30)

def raw_path(phi):
    r = 5.5 + 0.85 * math.sin(2 * phi + 0.6) + 0.30 * math.sin(5 * phi)
    z = HRP_Z + 1.0 + 1.35 * math.sin(3 * phi) + 0.30 * math.sin(7 * phi + 1.0)
    return Vector((math.cos(phi) * r, math.sin(phi) * r, z))     # counter-clockwise seen from above

def build_table():
    dense = [raw_path(2 * math.pi * k / 4000) for k in range(4000)]
    cum = [0.0]
    for k in range(1, 4001):
        cum.append(cum[-1] + (dense[k % 4000] - dense[k - 1]).length)
    L = cum[-1]
    pts = []; j = 0
    for m in range(M):
        s = L * m / M
        while cum[j + 1] < s: j += 1
        t = (s - cum[j]) / (cum[j + 1] - cum[j])
        pts.append(dense[j % 4000].lerp(dense[(j + 1) % 4000], t))
    return pts, L

TABLE, LOOP_LEN = None, None
def table():
    global TABLE, LOOP_LEN
    if TABLE is None: TABLE, LOOP_LEN = build_table()
    return TABLE, LOOP_LEN

def path_at(s):
    """Catmull-Rom on the closed arc-length table (s in studs, wraps)"""
    pts, L = table()
    u = (s % L) / L * M
    i = int(math.floor(u)); t = u - i
    p0, p1, p2, p3 = pts[(i - 1) % M], pts[i % M], pts[(i + 1) % M], pts[(i + 2) % M]
    t2, t3 = t * t, t * t * t
    return 0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3)

def body_point(s_head, d, time, u):
    """point d studs behind the head; u = 0 (head) .. 1 (tail) for the wave gain"""
    s = s_head - d
    p = path_at(s)
    f = (path_at(s + 0.2) - path_at(s - 0.2)).normalized()
    side = f.cross(Vector((0, 0, 1))).normalized()
    g = (0.35 + WAVE["tail_gain"] * u)
    lat = WAVE["lat_amp"] * g * math.sin(WAVE["lat_k"] * d - WAVE["lat_w"] * time)
    ver = WAVE["vert_amp"] * g * math.sin(WAVE["vert_k"] * d - WAVE["vert_w"] * time + 1.0)
    return p + side * lat + Vector((0, 0, ver))

def piece_offsets():
    """arc distance of each piece behind the head; spacing shrinks with the vertebra size so plates always overlap"""
    offs = [0.0, HEAD_GAP]
    for i in range(1, N_SEG):
        offs.append(offs[-1] + SPACING * 0.5 * (seg_scale(i - 1) + seg_scale(i)))
    offs.append(offs[-1] + SPACING * seg_scale(N_SEG - 1) * 0.8)
    return offs

def frame_matrices(time):
    """world (player-space) matrices for head, segs..., tail at a time (seconds)"""
    pts, L = table()
    s_head = (time / LOOP_T) * L
    offs = piece_offsets(); n = len(offs); total = offs[-1]
    P = [body_point(s_head, d, time, d / total) for d in offs]
    ahead = body_point(s_head + 0.5, -0.5, time, 0)
    mats = []
    for k in range(n):
        a = ahead if k == 0 else P[k - 1]
        b = P[k + 1] if k + 1 < n else P[k] + (P[k] - P[k - 1])
        f = (a - b).normalized()
        # bank from horizontal curvature around this piece
        fa = (path_at(s_head - offs[k] + 0.6) - path_at(s_head - offs[k])).normalized()
        fb = (path_at(s_head - offs[k]) - path_at(s_head - offs[k] - 0.6)).normalized()
        kappa = (fb.cross(fa)).z / 0.6
        bank = max(-BANK_MAX, min(BANK_MAX, kappa * BANK_GAIN))
        up0 = Vector((0, 0, 1))
        right = f.cross(up0).normalized()
        up = (up0 * math.cos(bank) - right * math.sin(bank))
        right = f.cross(up).normalized(); up = right.cross(f).normalized()
        R = Matrix((right, f, up)).transposed()          # columns: X=right, Y=forward, Z=up
        if k == 0:                                         # head peeks a touch toward the player (down/in)
            to_c = (Vector((0, 0, HRP_Z + 0.5)) - P[0]); to_c.normalize()
            yaw_in = max(-0.1, min(0.1, f.cross(to_c).z * 0.15))
            R = Matrix.Rotation(yaw_in, 3, Vector(up)) @ R
        mats.append(Matrix.Translation(P[k]) @ R.to_4x4())
    return mats

def player_dummy():
    sc = bpy.context.scene
    col = bpy.data.collections.get("GarudaPlayer") or bpy.data.collections.new("GarudaPlayer")
    if col.name not in sc.collection.children: sc.collection.children.link(col)
    for o in list(col.objects): bpy.data.objects.remove(o)
    m = bpy.data.materials.get("DummyMat") or bpy.data.materials.new("DummyMat")
    m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.05, 0.05, 0.06, 1)
    for (c, s) in (((0, 0, 3), (2, 1, 2)), ((0, 0, 4.6), (1.2, 1.2, 1.2)), ((1.5, 0, 3), (1, 1, 2)), ((-1.5, 0, 3), (1, 1, 2)),
                   ((0.5, 0, 1), (1, 1, 2)), ((-0.5, 0, 1), (1, 1, 2))):
        bpy.ops.mesh.primitive_cube_add(size=1, location=c); o = bpy.context.active_object; o.scale = s
        for cc in o.users_collection: cc.objects.unlink(o)
        col.objects.link(o); o.data.materials.append(m)
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0)); fl = bpy.context.active_object
    for cc in fl.users_collection: cc.objects.unlink(fl)
    col.objects.link(fl)
    fm = bpy.data.materials.get("GFloor") or bpy.data.materials.new("GFloor"); fm.use_nodes = True
    fm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.32, 0.33, 0.36, 1)
    fl.data.materials.append(fm)

def animate(parts):
    """keyframe every piece for one seamless lap (frames 0..LOOP_T*30-1, cyclic)"""
    sc = bpy.context.scene
    nfr = int(round(LOOP_T * 30))
    objs = [parts["head"]] + parts["segs"] + [parts["tail"]]
    scales = [1.0] + [seg_scale(i) for i in range(N_SEG)] + [seg_scale(N_SEG - 1)]
    for o in objs:
        o.animation_data_clear(); o.rotation_mode = 'QUATERNION'
    last = {}
    for fr in range(nfr + 1):
        mats = frame_matrices(fr / 30.0)
        for k, o in enumerate(objs):
            loc, rot, _ = mats[k].decompose()
            if o.name in last and last[o.name].dot(rot) < 0: rot.negate()
            last[o.name] = rot.copy()
            o.location = loc; o.rotation_quaternion = rot; o.scale = (scales[k],) * 3
            o.keyframe_insert("location", frame=fr); o.keyframe_insert("rotation_quaternion", frame=fr)
    sc.frame_start = 0; sc.frame_end = nfr - 1
    return nfr

# ================================================================== EXPORT (meshes -> FBX, motion -> Luau data)
def unique_meshes(parts):
    """one object per unique mesh, all at the origin with identity transforms (so Roblox offsets are exact)"""
    seen = {}
    for o in [parts["head"], parts["vert"], parts["tail"]] + parts["segs"]:
        if o.data.name not in seen: seen[o.data.name] = o.data
    return seen

def export_fbx(parts, path):
    sc = bpy.context.scene
    col = bpy.data.collections.get("GarudaExport") or bpy.data.collections.new("GarudaExport")
    if col.name not in sc.collection.children: sc.collection.children.link(col)
    for o in list(col.objects): bpy.data.objects.remove(o)
    objs = []
    for name, me in unique_meshes(parts).items():
        o = bpy.data.objects.new(name, me); col.objects.link(o); objs.append(o)
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.export_scene.fbx(filepath=path, use_selection=True, apply_unit_scale=True, apply_scale_options='FBX_SCALE_ALL',
                             axis_forward='-Z', axis_up='Y', object_types={'MESH'}, mesh_smooth_type='FACE',
                             path_mode='COPY', embed_textures=False, bake_space_transform=False)
    info = {}
    for o in objs:
        vs = [v.co for v in o.data.vertices]
        mn = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
        mx = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
        info[o.name] = {"center": list((mn + mx) / 2), "size": list(mx - mn), "tris": sum(len(p.vertices) - 2 for p in o.data.polygons)}
    for o in objs: bpy.data.objects.remove(o)
    return info

def bake_data(parts):
    pts, L = table()
    offs = piece_offsets()
    mesh_of = [parts["head"].data.name] + [o.data.name for o in parts["segs"]] + [parts["tail"].data.name]
    scales = [1.0] + [seg_scale(i) for i in range(N_SEG)] + [seg_scale(N_SEG - 1)]
    # path in PLAYER space, roblox axes, relative to the HRP: (x, z - HRP_Z, -y)
    rpts = [(p.x, p.z - HRP_Z, -p.y) for p in pts]
    return {"loop_t": LOOP_T, "loop_len": L, "points": rpts, "offsets": offs, "mesh": mesh_of, "scale": scales,
            "wave": WAVE, "bank_gain": BANK_GAIN, "bank_max": BANK_MAX}
