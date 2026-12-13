# guns.py -- Mai Zenin's weapons, modelled from the user's reference photos (2026-12-09).
# Units = Roblox studs. Gun axes: barrel points along -Y (Blender), up = +Z, right = +X.
# Each gun is a handful of meshes, one per COLOUR GROUP (Roblox MeshPart colour + material), so a gun is 3-5 MeshParts.
#   Revolver   : long-barrel silver revolver (Mai's, refs 1-7): steel / dark steel / wood grip / brass (rounds)
#   AR         : black M4-style rifle, 30-round curved mag (move 1)
#   Sniper     : Barrett-style heavy anti-materiel rifle with scope + bipod (refs 9-11, move 3)
#   Rocket     : olive single-shot launcher tube with flared rear, sight + grips (refs 12-15, move 4)
# Grip origin: every gun is modelled with the HAND GRIP at the origin (where the right hand holds it), so in Roblox
# the gun is welded to the hand at one CFrame and the offsets of every piece are read relative to that origin.
import bpy, bmesh, math, os, json
from mathutils import Vector, Matrix, Euler

OUT = r"C:\Users\doosm\Downloads\obsidian claude\roblox\My Game\Assets\Guns"
EXPORT = r"C:\Users\doosm\AppData\Local\Temp\GreenTreeExport"

# v2 (2026-12-09 user feedback): LOW-POLY CARTOON look -- 6-10 sided cylinders, chunky chamfered boxes, flat bright colours.
COLORS = {
    "steel": (0.80, 0.82, 0.86), "dark": (0.22, 0.23, 0.26), "wood": (0.58, 0.32, 0.15),
    "gold": (0.96, 0.74, 0.22), "black": (0.12, 0.12, 0.14), "olive": (0.44, 0.52, 0.26),
    "olive2": (0.31, 0.37, 0.18), "glass": (0.30, 0.65, 1.0), "tan": (0.80, 0.68, 0.46), "hole": (0.03, 0.03, 0.03),
    "red": (0.95, 0.22, 0.12), "yellow": (0.98, 0.78, 0.15), "grey": (0.5, 0.52, 0.55),
}

def mat(name):
    m = bpy.data.materials.get("G_" + name) or bpy.data.materials.new("G_" + name)
    m.diffuse_color = (*COLORS[name], 1)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*COLORS[name], 1)
        bsdf.inputs["Metallic"].default_value = 0.8 if name in ("steel", "dark", "brass") else 0.1
        bsdf.inputs["Roughness"].default_value = 0.35 if name in ("steel", "brass") else 0.6
    return m

class Gun:
    def __init__(self, name):
        self.name = name
        self.groups = {}       # colour -> bmesh
        self.scale = 1.0       # uniform scale about the grip (origin), applied in build()

    def bm(self, color):
        if color not in self.groups:
            self.groups[color] = bmesh.new()
        return self.groups[color]

    def box(self, color, center, size, bevel=0.0, rot=(0, 0, 0)):
        b = bmesh.new()
        bmesh.ops.create_cube(b, size=1.0)
        bmesh.ops.scale(b, vec=Vector(size), verts=b.verts)
        if bevel > 0:
            bmesh.ops.bevel(b, geom=b.edges[:], offset=bevel, segments=1, affect='EDGES', profile=0.5)
        self._put(b, color, center, rot)

    def cyl(self, color, center, radius, length, axis="Y", segs=16, rot=(0, 0, 0), r2=None, cap=True):
        b = bmesh.new()
        bmesh.ops.create_cone(b, cap_ends=cap, cap_tris=False, segments=segs, radius1=radius,
                              radius2=(radius if r2 is None else r2), depth=length)
        if axis == "Y":
            bmesh.ops.rotate(b, verts=b.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.radians(90), 3, 'X'))
        elif axis == "X":
            bmesh.ops.rotate(b, verts=b.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.radians(90), 3, 'Y'))
        self._put(b, color, center, rot)

    def tube(self, color, center, r_out, r_in, length, axis="Y", segs=20, r_out2=None, r_in2=None, liner=None):
        """hollow tube, OPEN at both ends. r_out2/r_in2 flare the +end. liner = colour of a dark inner sleeve (reads as a hole)"""
        b = bmesh.new()
        ro2 = r_out if r_out2 is None else r_out2
        ri2 = r_in if r_in2 is None else r_in2
        if liner:
            self.tube(liner, center, r_in * 0.985, r_in * 0.9, length * 0.995, axis, segs, ri2 * 0.985, ri2 * 0.9)
        outer = bmesh.ops.create_cone(b, cap_ends=False, segments=segs, radius1=r_out, radius2=ro2, depth=length)
        inner = bmesh.ops.create_cone(b, cap_ends=False, segments=segs, radius1=r_in, radius2=ri2, depth=length)
        bmesh.ops.reverse_faces(b, faces=[f for f in b.faces if all(v in inner['verts'] for v in f.verts)])
        # rings joining outer and inner at both ends
        ov, iv = outer['verts'], inner['verts']
        for zsign in (1, -1):
            o = sorted([v for v in ov if (v.co.z > 0) == (zsign > 0)], key=lambda v: math.atan2(v.co.y, v.co.x))
            i = sorted([v for v in iv if (v.co.z > 0) == (zsign > 0)], key=lambda v: math.atan2(v.co.y, v.co.x))
            n = len(o)
            for k in range(n):
                quad = [o[k], o[(k + 1) % n], i[(k + 1) % n], i[k]]
                if zsign < 0: quad.reverse()
                try: b.faces.new(quad)
                except ValueError: pass
        if axis == "Y":
            bmesh.ops.rotate(b, verts=b.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.radians(90), 3, 'X'))
        self._put(b, color, center, (0, 0, 0))

    def bar(self, color, p1, p2, thick, bevel=0.03):
        """box stretched from p1 to p2 (legs, struts) -- ends land exactly where asked"""
        p1, p2 = Vector(p1), Vector(p2)
        d = p2 - p1
        b = bmesh.new()
        bmesh.ops.create_cube(b, size=1.0)
        bmesh.ops.scale(b, vec=Vector((thick, thick, d.length)), verts=b.verts)
        if bevel > 0:
            bmesh.ops.bevel(b, geom=b.edges[:], offset=bevel, segments=1, affect='EDGES', profile=0.5)
        q = d.normalized().to_track_quat('Z', 'Y')
        bmesh.ops.rotate(b, verts=b.verts, cent=(0, 0, 0), matrix=q.to_matrix())
        bmesh.ops.translate(b, vec=(p1 + p2) / 2, verts=b.verts)
        me = bpy.data.meshes.new("tmp"); b.to_mesh(me); b.free()
        self.bm(color).from_mesh(me); bpy.data.meshes.remove(me)

    def prism(self, color, profile, width, x=0.0, bevel=0.015):
        """side-profile polygon [(y, z), ...] extruded `width` along X, centred at x.
        Lets stocks / bodies have real silhouettes (slopes, chamfers) instead of stacked boxes."""
        b = bmesh.new()
        vs = [b.verts.new((x - width / 2, y, z)) for (y, z) in profile]
        f = b.faces.new(vs)
        ext = bmesh.ops.extrude_face_region(b, geom=[f])
        top = [e for e in ext["geom"] if isinstance(e, bmesh.types.BMVert)]
        bmesh.ops.translate(b, vec=(width, 0, 0), verts=top)
        bmesh.ops.recalc_face_normals(b, faces=b.faces[:])
        if bevel > 0:
            try:
                bmesh.ops.bevel(b, geom=b.edges[:], offset=bevel, segments=1, affect='EDGES', profile=0.5, clamp_overlap=True)
            except Exception:
                pass
        bmesh.ops.triangulate(b, faces=b.faces[:], quad_method='BEAUTY', ngon_method='BEAUTY')
        me = bpy.data.meshes.new("tmp"); b.to_mesh(me); b.free()
        self.bm(color).from_mesh(me); bpy.data.meshes.remove(me)

    def _put(self, b, color, center, rot):
        R = Euler([math.radians(a) for a in rot], 'XYZ').to_matrix()
        bmesh.ops.rotate(b, verts=b.verts, cent=(0, 0, 0), matrix=R)
        bmesh.ops.translate(b, vec=Vector(center), verts=b.verts)
        me = bpy.data.meshes.new("tmp"); b.to_mesh(me); b.free()
        self.bm(color).from_mesh(me)
        bpy.data.meshes.remove(me)

    def build(self, coll):
        objs = []
        for color, b in self.groups.items():
            bmesh.ops.recalc_face_normals(b, faces=b.faces[:])
            if self.scale != 1.0:
                bmesh.ops.scale(b, vec=Vector((self.scale,) * 3), verts=b.verts)
            me = bpy.data.meshes.new(f"{self.name}_{color}")
            b.to_mesh(me); b.free()
            for p in me.polygons: p.use_smooth = False
            o = bpy.data.objects.new(f"{self.name}_{color}", me)
            o.data.materials.append(mat(color))
            coll.objects.link(o)
            objs.append(o)
        return objs

# ------------------------------------------------------------------ the guns
# v2 low-poly cartoon remodel. Grip at origin, barrel along -Y, muzzle heights kept so Roblox attachments line up.
def revolver():
    # v3 (user refs 2026-12-09: Colt Python / Rossi / Taurus 66): stainless frame, fluted round cylinder, long barrel
    # with full-length underlug + vented rib, red front sight, curved wood grip. Low-poly cartoon.
    g = Gun("Revolver")
    def along(c, d, th):                 # point d studs DOWN a grip raked back by th degrees, from c
        t = math.radians(th)
        return (c[0], c[1] + d * math.sin(t), c[2] - d * math.cos(t))
    gc = (0, 0.02, -0.02)
    g.box("wood", gc, (0.22, 0.3, 0.52), 0.05, rot=(14, 0, 0))                       # upper grip
    g.box("wood", along(gc, 0.3, 20), (0.23, 0.33, 0.3), 0.05, rot=(20, 0, 0))       # mid
    g.box("wood", along(gc, 0.46, 28), (0.24, 0.36, 0.16), 0.05, rot=(28, 0, 0))     # flared heel, curls back
    g.cyl("steel", (0.13, 0.05, -0.02), 0.05, 0.02, "X", 6)                          # grip medallion
    g.cyl("steel", (-0.13, 0.05, -0.02), 0.05, 0.02, "X", 6)
    g.box("steel", (0, -0.18, 0.32), (0.24, 0.72, 0.32), 0.07)                       # frame
    g.box("steel", (0, 0.12, 0.27), (0.22, 0.24, 0.3), 0.07, rot=(14, 0, 0))         # back strap into grip
    g.cyl("steel", (0, -0.28, 0.33), 0.22, 0.44, "Y", 12)                            # round cylinder
    for k in range(6):                                                               # flutes
        a = math.radians(30 + k * 60)
        g.box("dark", (0.215 * math.cos(a), -0.28, 0.33 + 0.215 * math.sin(a)), (0.035, 0.3, 0.07), 0.0, rot=(0, -math.degrees(a), 0))
    g.cyl("dark", (0, -0.28, 0.33), 0.06, 0.46, "Y", 6)                              # ejector rod centre
    # barrel: square-ish top with vent rib, full underlug (Python), round muzzle
    g.cyl("steel", (0, -1.12, 0.38), 0.1, 1.3, "Y", 8)
    g.box("steel", (0, -1.12, 0.27), (0.16, 1.3, 0.16), 0.04)                        # full-length underlug
    g.box("steel", (0, -1.12, 0.5), (0.08, 1.3, 0.08), 0.02)                         # vent rib
    for k in range(3):
        g.box("dark", (0, -0.75 - k * 0.32, 0.5), (0.085, 0.14, 0.05), 0.0)          # vents
    g.cyl("hole", (0, -1.775, 0.38), 0.05, 0.02, "Y", 8)                             # bore
    g.box("red", (0, -1.68, 0.57), (0.05, 0.16, 0.08), 0.015)                        # red front sight
    g.box("dark", (0, 0.08, 0.53), (0.1, 0.08, 0.06), 0.01)                          # rear sight
    g.box("steel", (0, 0.24, 0.46), (0.08, 0.1, 0.16), 0.02, rot=(-35, 0, 0))        # hammer
    g.box("steel", (0, 0.31, 0.55), (0.1, 0.1, 0.05), 0.02, rot=(-35, 0, 0))         # hammer spur
    g.box("steel", (0, -0.1, 0.08), (0.05, 0.07, 0.17), 0.02, rot=(18, 0, 0))        # trigger
    g.box("steel", (0, -0.12, -0.04), (0.06, 0.3, 0.05), 0.015)                      # guard bottom
    g.box("steel", (0, -0.29, 0.07), (0.06, 0.05, 0.22), 0.015, rot=(-15, 0, 0))     # guard front
    return g

def ar():
    # v3 (user AR-15 refs 2026-12-09): black M4/AR-15 -- flip rear sight, A-frame front sight, slotted handguard,
    # ONE curved 30-rd mag, buffer tube + collapsible stock. Low-poly cartoon.
    g = Gun("AR")
    g.box("black", (0, 0.06, -0.1), (0.2, 0.26, 0.5), 0.05, rot=(22, 0, 0))          # pistol grip (raked back)
    g.box("dark", (0, -0.22, 0.2), (0.24, 0.9, 0.24), 0.05)                          # lower receiver
    g.box("black", (0, -0.28, 0.43), (0.25, 1.0, 0.26), 0.05)                        # upper receiver
    g.box("black", (0, -0.28, 0.6), (0.15, 0.95, 0.07), 0.015)                       # top rail
    for k in range(6):
        g.box("dark", (0, 0.1 - k * 0.15, 0.64), (0.16, 0.05, 0.03), 0.0)            # rail teeth
    g.box("black", (0, 0.08, 0.72), (0.12, 0.14, 0.16), 0.03)                        # flip rear sight
    g.cyl("dark", (0, -1.25, 0.43), 0.17, 0.95, "Y", 8)                              # handguard (octagon)
    for s_ in (-1, 1):
        for k in range(3):
            g.box("hole", (0.165 * s_, -0.95 - k * 0.28, 0.43), (0.02, 0.16, 0.07), 0.0)   # M-LOK slots
    g.box("black", (0, -1.78, 0.5), (0.12, 0.14, 0.14), 0.03)                        # front sight base
    g.box("black", (0, -1.8, 0.68), (0.06, 0.08, 0.3), 0.015, rot=(-12, 0, 0))       # A-frame post
    g.cyl("black", (0, -1.95, 0.43), 0.055, 0.5, "Y", 6)                             # barrel
    g.tube("black", (0, -2.22, 0.43), 0.085, 0.045, 0.18, "Y", 6, liner="hole")     # flash hider
    g.box("dark", (0, -0.5, -0.24), (0.17, 0.36, 0.72), 0.05, rot=(-10, 0, 0))       # ONE mag, upper half
    g.box("dark", (0, -0.6, -0.687), (0.17, 0.36, 0.2), 0.05, rot=(-22, 0, 0))       # mag curve (same piece, flush)
    g.box("black", (0, -0.645, -0.8), (0.2, 0.4, 0.06), 0.02, rot=(-22, 0, 0))       # base plate
    g.box("dark", (0, -0.06, 0.1), (0.05, 0.07, 0.13), 0.02, rot=(15, 0, 0))         # trigger
    g.box("black", (0, -0.12, 0.0), (0.06, 0.34, 0.05), 0.01)                        # guard
    g.cyl("black", (0, 0.5, 0.44), 0.08, 0.6, "Y", 8)                                # buffer tube
    g.box("black", (0, 0.88, 0.4), (0.22, 0.52, 0.32), 0.06)                         # stock body
    g.box("dark", (0, 1.15, 0.32), (0.24, 0.08, 0.5), 0.02)                          # butt pad
    return g

def sniper():
    # v3 (user refs 2026-12-09: Barrett M82 / .50 BMG + Fortnite heavy sniper): black/gunmetal, long skeleton stock
    # (v4 stock below), vented handguard, big boxy muzzle brake, fat scope, no bipod. Low-poly cartoon.
    g = Gun("Sniper")
    g.box("black", (0, 0.1, -0.24), (0.22, 0.28, 0.8), 0.05, rot=(18, 0, 0))          # pistol grip (user: longer)
    g.box("dark", (0, -0.55, 0.34), (0.36, 1.7, 0.44), 0.07)                          # upper receiver
    g.box("black", (0, -0.35, 0.06), (0.3, 1.1, 0.18), 0.04)                          # lower receiver
    g.box("dark", (0, -2.0, 0.4), (0.34, 1.2, 0.36), 0.06)                            # handguard
    for k in range(5):
        g.cyl("hole", (0.175, -1.55 - k * 0.22, 0.42), 0.055, 0.02, "X", 6)            # vent holes both sides
        g.cyl("hole", (-0.175, -1.55 - k * 0.22, 0.42), 0.055, 0.02, "X", 6)
    g.box("black", (0, -0.9, 0.6), (0.16, 2.0, 0.06), 0.01)                           # long top rail
    g.cyl("black", (0, -3.25, 0.4), 0.1, 1.5, "Y", 8)                                 # fat barrel
    g.box("black", (0, -4.1, 0.4), (0.4, 0.42, 0.32), 0.06)                           # big boxy brake
    g.box("hole", (0, -4.02, 0.4), (0.41, 0.1, 0.16), 0.0)                            # brake ports
    g.box("hole", (0, -4.2, 0.4), (0.41, 0.1, 0.16), 0.0)
    g.cyl("hole", (0, -4.315, 0.4), 0.075, 0.01, "Y", 8)
    # scope: fat black tube, bells, blue lens, turrets, rings
    g.cyl("black", (0, -0.45, 0.95), 0.13, 1.0, "Y", 8)
    g.cyl("black", (0, -1.1, 0.95), 0.21, 0.36, "Y", 8, r2=0.13)
    g.cyl("black", (0, 0.17, 0.95), 0.13, 0.26, "Y", 8, r2=0.17)
    g.cyl("glass", (0, -1.285, 0.95), 0.18, 0.02, "Y", 8)
    g.cyl("glass", (0, 0.305, 0.95), 0.14, 0.02, "Y", 8)
    g.cyl("dark", (0, -0.45, 1.13), 0.08, 0.16, "Z", 6)
    g.cyl("dark", (0.16, -0.45, 0.95), 0.07, 0.14, "X", 6)
    for y in (-0.8, -0.1):
        g.box("dark", (0, y, 0.75), (0.22, 0.14, 0.28), 0.03)
    # MAG v6 (user ref: Beretta Corvus 12.7): long, short, boxy grey mag sitting flush under the receiver in a dark
    # frame, slight forward slant on the front face, grooved side panel + black base lip.
    # (user: "a little too wide" -> ~25% shorter front-to-back; then "put the mag into the gun a little more" -> +0.15 up)
    g.prism("dark", [(-0.24, 0.2), (-0.24, 0.05), (-1.14, 0.05), (-1.18, 0.2)], 0.32)            # mag well frame
    g.prism("grey", [(-0.3, 0.15), (-0.34, -0.35), (-1.14, -0.35), (-1.08, 0.15)], 0.27)           # mag body
    g.prism("black", [(-0.3, -0.31), (-0.32, -0.43), (-1.18, -0.43), (-1.16, -0.31)], 0.3)        # base lip
    for zz in (-0.04, -0.17):
        g.prism("dark", [(-0.44, zz), (-0.44, zz - 0.05), (-1.0, zz - 0.05), (-1.0, zz)], 0.29, bevel=0.0)  # grooves
    g.prism("black", [(-0.46, 0.05), (-0.46, -0.01), (-0.6, -0.01), (-0.6, 0.05)], 0.33, bevel=0.0)      # release tab
    # SKELETON STOCK v4 (user: "make that stock 10x better", refs: Barrett M82 / Fortnite heavy): extruded side
    # profiles -> a comb/spine that rises to the cheek, an angled lower strut, the open triangle between them,
    # a tall chamfered butt + rubber recoil pad and a cheek riser. NO bipod (user).
    g.prism("dark", [(0.28, 0.2), (0.75, 0.27), (1.55, 0.33), (1.78, 0.33), (1.78, 0.64), (1.55, 0.64),
                     (0.9, 0.6), (0.28, 0.58)], 0.27)                                  # comb / spine
    g.prism("black", [(0.25, -0.06), (0.25, 0.14), (0.55, 0.14), (1.78, -0.1), (1.78, -0.3), (0.55, -0.06)],
            0.21)                                                                      # lower strut (grip -> butt)
    g.prism("dark", [(1.7, -0.44), (1.86, -0.52), (2.0, -0.44), (2.0, 0.56), (1.92, 0.7), (1.7, 0.7)], 0.31)  # butt
    g.prism("black", [(2.0, -0.42), (2.08, -0.38), (2.08, 0.54), (2.0, 0.6)], 0.33, bevel=0.01)              # recoil pad
    g.prism("black", [(0.95, 0.6), (1.55, 0.64), (1.6, 0.76), (1.05, 0.74)], 0.22)                            # cheek riser
    for y in (0.6, 1.3):
        g.cyl("steel", (0.14, y, 0.46), 0.045, 0.02, "X", 6)                           # bolt heads
        g.cyl("steel", (-0.14, y, 0.46), 0.045, 0.02, "X", 6)
    g.box("black", (0, 1.62, 0.04), (0.16, 0.14, 0.14), 0.03)                          # sling loop
    g.box("dark", (0, -0.08, 0.04), (0.05, 0.07, 0.13), 0.02, rot=(15, 0, 0))         # trigger
    g.box("black", (0, -0.12, -0.05), (0.06, 0.34, 0.05), 0.01)                       # guard
    g.box("black", (0.28, 0.0, 0.42), (0.18, 0.08, 0.08), 0.02)                       # charging handle
    return g

def rocket():
    # v3 (user refs 2026-12-09: AT4 / M72 LAW / RPG-22): olive tube OPEN at both ends, thicker mid body, octagonal
    # flared rear bell, octagonal front cap, tan straps, yellow band, pop-up sights. Low-poly cartoon.
    g = Gun("Rocket")
    z = 0.5
    g.tube("olive", (0, -0.4, z), 0.27, 0.22, 3.6, "Y", 8, liner="hole")              # main tube (-2.2 .. 1.4)
    g.tube("olive2", (0, -0.55, z), 0.34, 0.27, 1.5, "Y", 8)                          # thick mid body
    g.tube("olive2", (0, 1.62, z), 0.28, 0.22, 0.5, "Y", 8, r_out2=0.5, r_in2=0.43, liner="hole")  # rear bell
    g.tube("olive2", (0, 1.84, z), 0.53, 0.43, 0.1, "Y", 8)                            # bell rim
    g.tube("olive2", (0, -2.25, z), 0.36, 0.22, 0.3, "Y", 8)                          # front octagon cap
    g.tube("yellow", (0, -1.85, z), 0.285, 0.27, 0.14, "Y", 8)                        # yellow band
    for y in (-1.25, 0.15):
        g.tube("tan", (0, y, z), 0.355, 0.33, 0.09, "Y", 8)                           # straps
    g.box("black", (0, -0.55, 0.86), (0.18, 0.5, 0.06), 0.02)                         # top cover
    g.box("black", (0, 0.55, 0.82), (0.08, 0.1, 0.24), 0.02)                          # rear pop-up sight
    g.box("black", (0, 0.55, 0.95), (0.16, 0.06, 0.08), 0.02)
    g.box("black", (0, -1.7, 0.82), (0.06, 0.08, 0.22), 0.02)                         # front sight
    g.box("black", (0, 0.0, 0.03), (0.2, 0.26, 0.5), 0.05, rot=(15, 0, 0))            # pistol grip
    g.box("black", (0, -0.1, 0.24), (0.24, 0.5, 0.12), 0.02)                          # trigger block
    g.box("red", (0.12, -0.25, 0.26), (0.04, 0.1, 0.06), 0.01)                        # safety
    g.box("dark", (0, -0.1, 0.16), (0.05, 0.07, 0.12), 0.02)                          # trigger
    g.box("black", (0, -1.35, 0.06), (0.18, 0.22, 0.42), 0.05, rot=(6, 0, 0))         # front grip
    g.box("black", (0, -1.35, 0.24), (0.22, 0.3, 0.1), 0.02)
    g.box("olive2", (0, 0.85, 0.18), (0.26, 0.5, 0.12), 0.04)                         # shoulder rest
    return g

BUILDERS = {"Revolver": revolver, "AR": ar, "Sniper": sniper, "Rocket": rocket}

def build_all(spacing=6.0):
    sc = bpy.data.scenes.get("Guns") or bpy.data.scenes.new("Guns")
    bpy.context.window.scene = sc
    for o in list(sc.collection.all_objects):
        bpy.data.objects.remove(o)
    info = {}
    for i, (name, fn) in enumerate(BUILDERS.items()):
        coll = bpy.data.collections.get("Gun_" + name)
        if not coll:
            coll = bpy.data.collections.new("Gun_" + name); sc.collection.children.link(coll)
        for o in list(coll.objects):
            bpy.data.objects.remove(o)
        objs = fn().build(coll)
        pieces = {}
        for o in objs:
            bb = [Vector(c) for c in o.bound_box]
            mn = Vector((min(v.x for v in bb), min(v.y for v in bb), min(v.z for v in bb)))
            mx = Vector((max(v.x for v in bb), max(v.y for v in bb), max(v.z for v in bb)))
            pieces[o.name] = {"color": o.name.split("_", 1)[1], "size": list(mx - mn), "center": list((mx + mn) / 2),
                              "tris": sum(len(p.vertices) - 2 for p in o.data.polygons)}
        info[name] = pieces
        for o in objs:
            o.location.x = i * spacing      # side by side for the preview only
    return info

def export_fbx(name):
    """export one gun at the ORIGIN (grip = 0,0,0) to the approved upload folder"""
    os.makedirs(EXPORT, exist_ok=True)
    coll = bpy.data.collections["Gun_" + name]
    keep = {o: o.location.copy() for o in coll.objects}
    bpy.ops.object.select_all(action='DESELECT')
    for o in coll.objects:
        o.location = (0, 0, 0); o.select_set(True)
    path = os.path.join(EXPORT, f"Mai{name}.fbx")
    bpy.ops.export_scene.fbx(filepath=path, use_selection=True, apply_unit_scale=True, global_scale=1.0,
                             object_types={'MESH'}, use_mesh_modifiers=True, mesh_smooth_type='FACE',
                             bake_space_transform=False, add_leaf_bones=False)
    for o, loc in keep.items():
        o.location = loc
    return path
