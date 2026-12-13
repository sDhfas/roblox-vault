# Assets/SukunaOutfit/sukuna_outfit_build.py
# Phase 1 boss: 3D layered clothing for the R6 body (the user's catalog head is kept, not modelled here).
# Run inside Blender:  exec(open(r"<vault>/Assets/SukunaOutfit/sukuna_outfit_build.py").read())
#
# Authored in ROBLOX units/axes, R6 at scale 1 (Torso 2x2x1 at the origin, arms 1x2x1 at x=+-1.5,
# legs 1x2x1 at (x=+-0.5, y=-2)). Character faces Roblox -Z. Mapping to Blender: B(x,y,z) = (x, -z, y)
# (so the character faces Blender +Y). Each piece's object origin = the centre of the body part it welds to.
#
# Pieces (one colour each, so Studio sets Color + Fabric material, no textures):
#   Torso: Robe_Torso (white robe, cross-collar lapels)   Trim_Torso (black: V under-layer, lapel lining, obi + knot)
#   Arms:  Sleeve_R / Sleeve_L (wide kimono sleeves)        Cuff_R / Cuff_L (black sleeve hems)
#   Legs:  Hakama_R / Hakama_L (dark pleated trouser legs)
# Budget: ~2.5k tris for the whole outfit (mobile rule ~3k near).

import bpy, bmesh, math, json, os

OUT_DIR = os.path.dirname(os.path.abspath(__file__)) if "__file__" in dir() else r"C:\Users\doosm\Downloads\obsidian claude\roblox\My Game\Assets\SukunaOutfit"

def B(x, y, z):
    return (x, -z, y)

PART_CENTER = {
    "Torso": (0, 0, 0),
    "RightArm": (1.5, 0, 0), "LeftArm": (-1.5, 0, 0),
    "RightLeg": (0.5, -2, 0), "LeftLeg": (-0.5, -2, 0),
}

# ------------------------------------------------------------------ helpers
def rrect(w, d, r, n_side=2, folds=0, fold_amp=0.0, fold_front_only=True, cx=0.0, cz=0.0):
    """Rounded-rectangle ring in the XZ plane (Roblox). Returns list of (x, z). Optional cloth folds."""
    pts = []
    hw, hd = w / 2 - r, d / 2 - r
    corners = [(hw, hd, 0), (-hw, hd, 90), (-hw, -hd, 180), (hw, -hd, 270)]
    for (ox, oz, a0) in corners:
        for k in range(n_side + 1):
            a = math.radians(a0 + 90 * k / n_side)
            pts.append((ox + r * math.cos(a), oz + r * math.sin(a)))
    # densify the straight runs a little so folds have vertices to move
    dense = []
    for i in range(len(pts)):
        p, q = pts[i], pts[(i + 1) % len(pts)]
        dense.append(p)
        # fixed count on the straight runs (end of one corner -> start of the next) so every ring
        # has the same vertex count and rings of different sizes can be lofted together
        extra = 2 if (i % (n_side + 1)) == n_side else 0
        for e in range(1, extra + 1):
            t = e / (extra + 1)
            dense.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    out = []
    for (x, z) in dense:
        if folds and fold_amp:
            ang = math.atan2(z, x)
            s = math.sin(ang * folds)
            amp = fold_amp
            if fold_front_only and z > 0:   # back (+Z) gets softer folds
                amp *= 0.4
            rr = math.hypot(x, z)
            k = 1 + amp * s / max(rr, .2)
            x, z = x * k, z * k
        out.append((x + cx, z + cz))
    return out

def loft(name, rings, cap_top=False, cap_bottom=False, origin=(0, 0, 0)):
    """rings: list of (y, [(x,z)...]) all same length. Builds a mesh object at the part origin."""
    bm = bmesh.new()
    vrings = []
    for (y, pts) in rings:
        vrings.append([bm.verts.new(B(x, y, z)) for (x, z) in pts])
    n = len(vrings[0])
    for a, b in zip(vrings[:-1], vrings[1:]):
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((a[i], a[j], b[j], b[i]))
    if cap_top:
        bm.faces.new(list(reversed(vrings[-1])))
    if cap_bottom:
        bm.faces.new(vrings[0])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return finish(name, bm, origin)

def finish(name, bm, origin):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = B(*origin)
    for p in me.polygons:
        p.use_smooth = True
    return ob

def slab(bm, quad, thick):
    """Thin board from 4 Roblox-space corners (front face), extruded backwards (+Z) by thick."""
    f = [bm.verts.new(B(*p)) for p in quad]
    b = [bm.verts.new(B(p[0], p[1], p[2] + thick)) for p in quad]
    bm.faces.new(f)
    bm.faces.new(list(reversed(b)))
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((f[i], b[i], b[j], f[j]))

def box(bm, c, s, rot_z=0.0):
    cx, cy, cz = c; sx, sy, sz = s[0] / 2, s[1] / 2, s[2] / 2
    cr, sr = math.cos(rot_z), math.sin(rot_z)
    def P(x, y, z):
        return B(cx + x * cr - y * sr, cy + x * sr + y * cr, cz + z)
    v = [bm.verts.new(P(x, y, z)) for x in (-sx, sx) for y in (-sy, sy) for z in (-sz, sz)]
    for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
        bm.faces.new([v[i] for i in f])

def clear():
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    for me in list(bpy.data.meshes):
        bpy.data.meshes.remove(me)

def mat(name, rgb):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.diffuse_color = (*rgb, 1)
    bsdf = m.node_tree.nodes.get("Principled BSDF") if m.node_tree else None
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*rgb, 1)
        bsdf.inputs["Roughness"].default_value = .85
    return m

# ------------------------------------------------------------------ build
clear()
WHITE = mat("Robe_White", (0.86, 0.85, 0.82))
BLACK = mat("Trim_Black", (0.025, 0.025, 0.03))
DARK = mat("Hakama_Dark", (0.06, 0.06, 0.075))

# --- robe body (torso): slightly oversized shell, soft folds below the chest, closed shoulders
rings = []
for (y, w, d, fa) in [(-1.02, 2.22, 1.26, .05), (-0.6, 2.18, 1.22, .04), (-0.1, 2.16, 1.20, .025),
                      (0.45, 2.16, 1.18, .01), (0.86, 2.14, 1.16, 0), (1.0, 1.96, 1.04, 0)]:
    rings.append((y, rrect(w, d, .2, folds=7, fold_amp=fa)))
robe = loft("Robe_Torso", rings, cap_top=True, origin=PART_CENTER["Torso"])
robe.data.materials.append(WHITE)

# lapels (white, layered on the front): wearer's left panel crosses over the right. Front = -Z.
bm = bmesh.new()
FZ = -0.615  # just in front of the robe surface
# Cross-collar V: both lapels run from the sides of the neck down to the chest; the wearer's left
# (over) panel keeps going past the centre towards the right hip, the right (under) panel stops at the centre.
# right panel (under): neck-right -> centre of the chest
slab(bm, [(0.46, 1.0, FZ), (0.22, 1.0, FZ), (-0.02, -0.05, FZ), (0.2, -0.05, FZ)], 0.035)
# left panel (over): neck-left -> crosses the centre -> right hip, sitting a hair further out
slab(bm, [(-0.46, 1.0, FZ - .04), (-0.22, 1.0, FZ - .04), (0.42, -0.45, FZ - .04), (0.16, -0.45, FZ - .04)], 0.035)
# back collar band
slab(bm, [(-0.45, 1.0, 0.6), (0.45, 1.0, 0.6), (0.45, 0.78, 0.6), (-0.45, 0.78, 0.6)], 0.04)
lap = finish("Robe_Lapels_tmp", bm, PART_CENTER["Torso"])
lap.data.materials.append(WHITE)

# trim (black): V under-layer, thin lapel lining, obi sash + knot at the back
bm = bmesh.new()
# dark under-layer filling the V between the lapels
slab(bm, [(0.24, 0.99, FZ + .012), (-0.24, 0.99, FZ + .012), (0.04, -0.02, FZ + .012), (0.04, -0.02, FZ + .012)], 0.01)
# thin black lining on the inner edge of each lapel
slab(bm, [(0.22, 1.0, FZ - .03), (0.18, 1.0, FZ - .03), (-0.04, -0.03, FZ - .03), (0.0, -0.03, FZ - .03)], 0.012)
slab(bm, [(-0.22, 1.0, FZ - .085), (-0.18, 1.0, FZ - .085), (0.2, -0.44, FZ - .085), (0.16, -0.44, FZ - .085)], 0.012)
# obi knot at the back (+Z) and its two tails
box(bm, (0, -0.62, 0.70), (0.55, 0.34, 0.2))
box(bm, (-0.16, -0.98, 0.68), (0.16, 0.55, 0.05), rot_z=math.radians(8))
box(bm, (0.17, -1.02, 0.68), (0.16, 0.62, 0.05), rot_z=math.radians(-10))
trim = finish("Trim_Torso", bm, PART_CENTER["Torso"])
# obi band as its own loft, then join
obi_rings = [(y, rrect(2.28, 1.32, .22)) for y in (-0.82, -0.44)]
obi = loft("Obi_tmp", obi_rings, origin=PART_CENTER["Torso"])
for o in (trim, obi):
    o.data.materials.append(BLACK)

def join(target, others):
    bpy.ops.object.select_all(action="DESELECT")
    for o in others + [target]:
        o.select_set(True)
    bpy.context.view_layer.objects.active = target
    bpy.ops.object.join()
    return target

robe = join(robe, [lap])
trim = join(trim, [obi])

# --- sleeves: wide kimono sleeves, open at the bottom; forearms (tattoo shirt texture) stay visible
def sleeve(side):
    s = 1 if side == "R" else -1
    part = "RightArm" if side == "R" else "LeftArm"
    rings = []
    # (y, width, depth, x-offset outward) -- the sleeve hangs wider and deeper towards the hem
    for (y, w, d, ox) in [(1.02, 1.12, 1.14, 0), (0.6, 1.22, 1.34, .03), (-0.05, 1.34, 1.56, .07), (-0.6, 1.42, 1.72, .1)]:
        rings.append((y, rrect(w, d, .24, folds=5, fold_amp=.045, cx=s * ox)))
    sl = loft("Sleeve_" + side, rings, cap_top=True, origin=PART_CENTER[part])
    sl.data.materials.append(WHITE)
    # black hem: a short band just inside the open end
    hem = loft("Cuff_" + side, [(y, rrect(1.43, 1.73, .24, cx=s * .1)) for y in (-0.66, -0.54)], origin=PART_CENTER[part])
    hem.data.materials.append(BLACK)
    return sl, hem

sleeve("R"); sleeve("L")

# --- hakama legs: wide, pleated, nudged outward so the two legs barely overlap at the crotch
def hakama(side):
    s = 1 if side == "R" else -1
    part = "RightLeg" if side == "R" else "LeftLeg"
    rings = []
    for (y, w, d, fa, ox) in [(1.0, 1.12, 1.14, .02, .03), (0.4, 1.22, 1.24, .05, .05),
                              (-0.4, 1.34, 1.32, .07, .07), (-0.97, 1.42, 1.38, .08, .08)]:
        rings.append((y, rrect(w, d, .22, folds=8, fold_amp=fa, cx=s * ox)))
    hk = loft("Hakama_" + side, rings, origin=PART_CENTER[part])
    hk.data.materials.append(DARK)
    return hk

hakama("R"); hakama("L")

# give every open tube some thickness so back faces never show (Studio renders single-sided)
for ob in bpy.data.objects:
    if ob.type != "MESH":
        continue
    m = ob.modifiers.new("Solid", "SOLIDIFY")
    m.thickness = 0.03
    m.offset = -1
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.select_all(action="DESELECT"); ob.select_set(True)
    bpy.ops.object.modifier_apply(modifier="Solid")

# simple R6 stand-in body (preview only, not exported)
col = bpy.data.collections.get("R6_Preview") or bpy.data.collections.new("R6_Preview")
if col.name not in bpy.context.scene.collection.children:
    bpy.context.scene.collection.children.link(col)
SKIN = mat("Skin_FFDBAC", (1.0, 0.71, 0.42))
for name, c, sz in [("Torso", (0, 0, 0), (2, 2, 1)), ("RightArm", (1.5, 0, 0), (1, 2, 1)), ("LeftArm", (-1.5, 0, 0), (1, 2, 1)),
                    ("RightLeg", (.5, -2, 0), (1, 2, 1)), ("LeftLeg", (-.5, -2, 0), (1, 2, 1)), ("Head", (0, 1.5, 0), (1.2, 1.2, 1.2))]:
    bm = bmesh.new(); box(bm, (0, 0, 0), sz)
    ob = finish("R6_" + name, bm, c)
    for c2 in ob.users_collection:
        c2.objects.unlink(ob)
    col.objects.link(ob)
    ob.data.materials.append(SKIN)

# report
info = {}
tris = 0
for ob in bpy.data.objects:
    if ob.type == "MESH" and not ob.name.startswith("R6_"):
        t = sum(len(p.vertices) - 2 for p in ob.data.polygons)
        tris += t
        info[ob.name] = t
info["TOTAL"] = tris
print(json.dumps(info))
