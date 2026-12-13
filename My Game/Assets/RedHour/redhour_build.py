# Red Hour cutscene: scene builder (rooftop set, city, cursed finger, R15 cast rigs).
# Blender units = Roblox studs. Blender (x, y, z) = Roblox (-X, Z, Y). Characters face Blender -Y (= Roblox forward -Z).
# Re-run safely: everything it makes lives in RH_* collections that get wiped first.
import bpy, bmesh, math, random
from mathutils import Vector, Matrix, Euler

R = random.Random(1031)

# ---------------------------------------------------------------- helpers
def coll(name):
    c = bpy.data.collections.get(name)
    if c:
        for o in list(c.objects):
            bpy.data.objects.remove(o, do_unlink=True)
    else:
        c = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(c)
    return c

def mat(name, color, emit=0.0, rough=0.8, metal=0.0, alpha=1.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    col = (color[0] / 255, color[1] / 255, color[2] / 255, 1)
    b.inputs["Base Color"].default_value = col
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit > 0:
        b.inputs["Emission Color"].default_value = col
        b.inputs["Emission Strength"].default_value = emit
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
    m.diffuse_color = col
    return m

class Group:
    """Collects primitives and builds ONE mesh object (one MeshPart in Roblox)."""
    def __init__(self, name, material, collection):
        self.name, self.material, self.collection = name, material, collection
        self.bm = bmesh.new()

    def box(self, center, size, rot=(0, 0, 0)):
        m = Matrix.Translation(Vector(center)) @ Euler([math.radians(a) for a in rot]).to_matrix().to_4x4() @ Matrix.Diagonal((size[0], size[1], size[2], 1))
        bmesh.ops.create_cube(self.bm, size=1.0, matrix=m)

    def cyl(self, center, radius, depth, rot=(0, 0, 0), seg=16, r2=None):
        m = Matrix.Translation(Vector(center)) @ Euler([math.radians(a) for a in rot]).to_matrix().to_4x4()
        bmesh.ops.create_cone(self.bm, cap_ends=True, segments=seg, radius1=radius, radius2=r2 if r2 is not None else radius, depth=depth, matrix=m)

    def quad(self, center, w, h, normal):
        # a flat window quad on a facade; normal is a unit Vector (x/y plane)
        n = Vector(normal).normalized()
        side = Vector((-n.y, n.x, 0))
        c = Vector(center)
        vs = [self.bm.verts.new(c + side * sx * w / 2 + Vector((0, 0, sz * h / 2))) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        self.bm.faces.new(vs)

    def build(self, origin=None):
        if len(self.bm.verts) == 0:
            self.bm.free()
            return None
        me = bpy.data.meshes.new(self.name)
        self.bm.to_mesh(me)
        self.bm.free()
        me.materials.append(self.material)
        o = bpy.data.objects.new(self.name, me)
        self.collection.objects.link(o)
        # put the object origin at its bounds centre (Roblox MeshPart pivots there anyway)
        if origin is None:
            vs = [v.co for v in me.vertices]
            lo = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
            hi = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
            origin = (lo + hi) / 2
        me.transform(Matrix.Translation(-Vector(origin)))
        o.location = origin
        return o

# ---------------------------------------------------------------- materials
M = {
    "concrete": mat("RH_Concrete", (104, 106, 112)),
    "concrete_dark": mat("RH_ConcreteDark", (78, 80, 88)),
    "seam": mat("RH_Seam", (62, 64, 70)),
    "metal": mat("RH_Metal", (64, 74, 72), rough=0.5, metal=0.6),
    "ac": mat("RH_AC", (176, 178, 172), rough=0.5, metal=0.3),
    "fence": mat("RH_FenceMesh", (70, 86, 80), alpha=0.25),
    "puddle": mat("RH_Puddle", (22, 24, 34), rough=0.05),
    "rust": mat("RH_Rust", (120, 82, 60)),
    "wood": mat("RH_Wood", (122, 96, 62)),
    "cone": mat("RH_Cone", (255, 110, 30)),
    "tower": mat("RH_Tower", (40, 40, 56)),
    "win_warm": mat("RH_WinWarm", (255, 206, 150), emit=4),
    "win_cool": mat("RH_WinCool", (150, 205, 255), emit=4),
    "win_pink": mat("RH_WinPink", (255, 120, 190), emit=4),
    "neon_pink": mat("RH_NeonPink", (255, 70, 170), emit=8),
    "neon_cyan": mat("RH_NeonCyan", (60, 220, 255), emit=8),
    "neon_orange": mat("RH_NeonOrange", (255, 160, 80), emit=8),
    "neon_red": mat("RH_NeonRed", (255, 40, 40), emit=10),
    "sign": mat("RH_SignBoard", (16, 14, 22)),
    "lamp": mat("RH_Lamp", (255, 214, 160), emit=12),
    "street": mat("RH_Street", (255, 150, 80), emit=1.5),
    "finger": mat("RH_Finger", (132, 20, 32), rough=0.55),
    "nail": mat("RH_Nail", (34, 24, 28), rough=0.2),
    "bone": mat("RH_Bone", (214, 196, 170)),
}

# ---------------------------------------------------------------- the rooftop
SET = coll("RH_Set")
ROOF_Y0, ROOF_Y1 = -30.0, 34.0        # roof spans x -36..36, y -30..34, top at z = 0
RCX, RCY = 0.0, (ROOF_Y0 + ROOF_Y1) / 2

g = Group("Set_Concrete", M["concrete"], SET)
g.box((RCX, RCY, -1), (72, 64, 2))                       # roof slab (collides in Roblox)
g.build()

g = Group("Set_Body", M["concrete_dark"], SET)
g.box((RCX, RCY, -62), (71.8, 63.8, 120))                # the building under the roof
g.box((0, ROOF_Y0 + .45, .7), (72, .9, 1.4)); g.box((0, ROOF_Y1 - .45, .7), (72, .9, 1.4))
g.box((35.55, RCY, .7), (.9, 64, 1.4)); g.box((-35.55, RCY, .7), (.9, 64, 1.4))
for (cx, cy, sx, sy) in ((0, ROOF_Y0 + .45, 72, 1.1), (0, ROOF_Y1 - .45, 72, 1.1), (35.55, RCY, 1.1, 64), (-35.55, RCY, 1.1, 64)):
    g.box((cx, cy, 1.48), (sx, sy, .16))                 # parapet caps
# stairwell hut (behind the BugMan landing spot, left)
g.box((-24, 28, 5), (12, 9, 10)); g.box((-24, 28, 10.3), (12.6, 9.6, .6))
g.build()

g = Group("Set_Seams", M["seam"], SET)
for x in range(-30, 31, 6):
    g.box((x, RCY, .02), (.12, 63.6, .04))
for y in range(int(ROOF_Y0) + 4, int(ROOF_Y1), 6):
    g.box((0, y, .02), (71.6, .12, .04))
g.build()

g = Group("Set_Puddles", M["puddle"], SET)
for i in range(7):
    g.box((R.uniform(-30, 30), R.uniform(ROOF_Y0 + 4, ROOF_Y1 - 4), .035), (R.uniform(3, 8), R.uniform(2, 6), .05), (0, 0, R.uniform(0, 170)))
g.build()

# fence
g = Group("Set_Fence", M["metal"], SET)
gm = Group("Set_FenceMesh", M["fence"], SET)
def fence_run(a, b):
    a, b = Vector(a), Vector(b)
    d = b - a
    n = int(d.length // 5)
    for i in range(n + 1):
        p = a + d * (i / n)
        g.box((p.x, p.y, 3.9), (.22, .22, 5))
    mid = (a + b) / 2
    ang = math.degrees(math.atan2(d.y, d.x))
    g.box((mid.x, mid.y, 6.35), (d.length, .16, .16), (0, 0, ang))
    g.box((mid.x, mid.y, 3.6), (d.length, .12, .12), (0, 0, ang))
    gm.box((mid.x, mid.y, 3.95), (d.length, .05, 4.6), (0, 0, ang))
fence_run((-35.5, ROOF_Y0 + .5, 0), (35.5, ROOF_Y0 + .5, 0))
fence_run((-35.5, ROOF_Y1 - .5, 0), (35.5, ROOF_Y1 - .5, 0))
fence_run((35.5, ROOF_Y0 + .5, 0), (35.5, ROOF_Y1 - .5, 0))
fence_run((-35.5, ROOF_Y0 + .5, 0), (-35.5, ROOF_Y1 - .5, 0))
# water tank + antenna (metal)
for ox, oy in ((-2.6, -2.6), (2.6, -2.6), (-2.6, 2.6), (2.6, 2.6)):
    g.box((26 + ox, 28 + oy, 3), (.5, .5, 6))
g.cyl((26, 28, 10.2), 4, 8.4)
g.box((30, -26, 9), (.4, .4, 18))
for i in range(1, 5):
    g.box((30, -26, 10 + i * 2), (3 - i * .5, .15, .15))
g.box((-26.5, -14, .45), (.5, 30, .5)); g.box((-27.3, -14, .45), (.5, 30, .5))   # floor pipes
g.box((-21, 23.45, 3.3), (3.4, .2, 6.6))                                       # hut door
g.build(); gm.build()

g = Group("Set_Rust", M["rust"], SET)
for i in range(3):
    g.box((-28.5 + i * 4.8, 23.47, 6.5), (.6, .06, R.uniform(3, 6)))
g.build()

g = Group("Set_Lamp", M["lamp"], SET)
g.box((-21, 23.3, 7.4), (1.2, .6, .5))
g.build()

g = Group("Set_Blink", M["neon_red"], SET)
g.cyl((30, -26, 18.4), .3, .6)
g.build()

# props that react to the landing: each one its own object
def prop_ac(name, x, y, yaw):
    gg = Group(name, M["ac"], SET)
    gg.box((0, 0, 1.5), (4, 2.6, 3))
    gg.cyl((.8, -1.32, 1.5), 1.15, .2, (90, 0, 0))
    gg.box((-1.4, 1.6, .4), (.35, 3, .35))
    o = gg.build(origin=(0, 0, 0))
    o.location = (x, y, 0); o.rotation_euler = (0, 0, math.radians(yaw))
    o["React"] = 1.0
for i, (x, y, yaw) in enumerate(((-13, 6, 10), (14, 24, -25), (18, -8, 80), (-26, 4, 170))):
    prop_ac("Prop_AC_%d" % (i + 1), x, y, yaw)
for i, (x, y, z, s) in enumerate(((9, 4, 0, 2.2), (11.4, 5.8, 0, 1.6), (9.2, 4.1, 2.2, 1.4))):
    gg = Group("Prop_Crate_%d" % (i + 1), M["wood"], SET)
    gg.box((0, 0, s / 2), (s, s, s), (0, 0, R.uniform(0, 80)))
    o = gg.build(origin=(0, 0, 0)); o.location = (x, y, z); o["React"] = 1.6
for i, (x, y) in enumerate(((-6, 4), (5.5, 1), (-9.5, 22))):
    gg = Group("Prop_Cone_%d" % (i + 1), M["cone"], SET)
    gg.box((0, 0, .1), (1.4, 1.4, .2))
    gg.cyl((0, 0, 1.05), .5, 1.8, r2=.12)
    o = gg.build(origin=(0, 0, 0)); o.location = (x, y, 0); o["React"] = 2.4

# ---------------------------------------------------------------- the city
CITY = coll("RH_City")
towers = [Group("City_Towers_%d" % i, M["tower"], CITY) for i in range(3)]
wins = {"warm": [], "cool": [], "pink": []}
for k in wins:
    wins[k] = [Group("Win_%s_%d" % (k.capitalize(), i), M["win_" + k], CITY) for i in range(3)]
neon = {k: Group("Neon_%s" % k.capitalize(), M["neon_" + k], CITY) for k in ("pink", "cyan", "orange")}
beacons = Group("Neon_Red", M["neon_red"], CITY)
signs = []
TEXTS = ["渋谷", "居酒屋", "カラオケ", "ラーメン", "ホテル", "薬局", "麻雀", "焼肉", "BAR", "二十四時", "寿司", "映画"]
centre = Vector((RCX, RCY, 0))
ti = 0
for ring, (radius, count) in enumerate(((78, 14), (132, 20), (205, 26))):
    for i in range(count):
        a = (i / count) * math.pi * 2 + R.uniform(-.12, .12)
        rr = radius * R.uniform(.93, 1.1)
        cx, cy = RCX + math.cos(a) * rr, RCY + math.sin(a) * rr
        w, d = R.uniform(18, 30), R.uniform(18, 30)
        top = R.uniform(-40, 25 if ring == 0 else 90)
        h = top + 170
        yaw = math.degrees(a)
        tg = towers[ti % 3]; ti += 1
        tg.box((cx, cy, top - h / 2), (w, d, h), (0, 0, yaw))
        # local axes of this tower
        rot = Euler((0, 0, math.radians(yaw))).to_matrix()
        ax, ay = rot @ Vector((1, 0, 0)), rot @ Vector((0, 1, 0))
        to_c = (centre - Vector((cx, cy, 0))).normalized()
        faces = sorted([(ax, w, d), (-ax, w, d), (ay, d, w), (-ay, d, w)], key=lambda f: -f[0].dot(to_c))
        tone = R.random()
        kind = "warm" if tone < .55 else ("cool" if tone < .85 else "pink")
        for fi, (n, half_depth, face_w) in enumerate(faces[:2]):
            if fi == 1 and n.dot(to_c) < .25:
                break
            fc = Vector((cx, cy, 0)) + n * (half_depth / 2 + .06)
            cols = max(3, int(face_w // 3.6))
            rows = min(26, int(min(h, 110) // 3.2))
            lit = .35 + R.random() * .35
            for r in range(rows):
                if R.random() > .85:
                    continue
                for c in range(cols):
                    if R.random() < lit:
                        off = (c + .5) * face_w / cols - face_w / 2
                        side = Vector((-n.y, n.x, 0))
                        p = fc + side * off
                        p.z = top - 3 - r * 3.2
                        k = kind if R.random() > .2 else R.choice(["warm", "cool", "pink"])
                        wins[k][R.randrange(3)].quad(p, 2.0, 1.6, n)
        if R.random() < .5:
            nk = R.choice(["pink", "cyan", "orange"])
            neon[nk].box((cx, cy, top - .6), (w + .3, d + .3, .35), (0, 0, yaw))
        if R.random() < .4:
            beacons.cyl((cx, cy, top + .4), .35, .7)
        if R.random() < .55 and ring < 2:
            n = faces[0][0]
            side = Vector((-n.y, n.x, 0))
            sh = R.uniform(8, 16)
            p = Vector((cx, cy, 0)) + n * (faces[0][1] / 2 + 1.0) + side * R.uniform(-faces[0][2] / 4, faces[0][2] / 4)
            p.z = top - sh / 2 - 4
            signs.append((p, n, sh, R.choice(TEXTS), R.choice(["pink", "cyan", "orange"])))
for t in towers: t.build()
for k in wins:
    for gg in wins[k]: gg.build()
for gg in neon.values(): gg.build()
beacons.build()
# sign boards: separate objects (Studio puts the Japanese text on them with SurfaceGuis)
for i, (p, n, sh, text, col) in enumerate(signs):
    gg = Group("Sign_%02d" % i, M["sign"], CITY)
    yaw = math.degrees(math.atan2(n.y, n.x)) + 90
    gg.box((0, 0, 0), (sh * .3, .5, sh))
    o = gg.build(origin=(0, 0, 0)); o.location = p; o.rotation_euler = (0, 0, math.radians(yaw))
    o["Text"] = text; o["Glow"] = col
    fr = Group("SignGlow_%02d" % i, M["neon_" + col], CITY)
    fr.box((0, 0, 0), (sh * .3 + .3, .3, sh + .3))
    o2 = fr.build(origin=(0, 0, 0)); o2.location = p; o2.rotation_euler = o.rotation_euler
# big screen facing the roof from in front of the vessel's view (-Y side)
gg = Group("Sign_Screen", M["sign"], CITY)
gg.box((0, 0, 0), (40, 1, 22))
o = gg.build(origin=(0, 0, 0)); o.location = (-6, -96, 24); o["Text"] = "渋谷"; o["Glow"] = "pink"
gg = Group("Street_Glow", M["street"], CITY)
gg.box((0, 0, -118), (700, 700, 1))
gg.build()

# ---------------------------------------------------------------- the cursed finger
FIN = coll("RH_Finger")
def finger_mesh():
    bm = bmesh.new()
    L, SEG, AROUND = 1.3, 54, 18
    rng = random.Random(9)
    def centre_at(t):
        # finger points along -Y from the grip; curls downward and slightly sideways
        return Vector((.05 * math.sin(t * 2.2), -L * t, -.22 * t * t))
    def radius_at(t):
        r = .17 * (1 - .32 * t)
        for k in (.3, .62):                                   # knuckles
            r += .045 * math.exp(-((t - k) / .05) ** 2)
        r += .012 * math.sin(t * 72)                         # wrinkle rings
        if t > .9:
            r *= math.sqrt(max(0.0, 1 - ((t - .9) / .1) ** 2)) # rounded tip
        return max(r, .004)
    rings = []
    for i in range(SEG + 1):
        t = i / SEG
        c = centre_at(t)
        tangent = (centre_at(min(1, t + .01)) - centre_at(max(0, t - .01))).normalized()
        up = Vector((0, 0, 1))
        side = tangent.cross(up).normalized()
        up = side.cross(tangent).normalized()
        ring = []
        for j in range(AROUND):
            a = j / AROUND * math.pi * 2
            r = radius_at(t) * (1 + rng.uniform(-.06, .06)) * (1 - .12 * math.cos(a) ** 2)  # slightly flat
            ring.append(bm.verts.new(c + side * math.cos(a) * r + up * math.sin(a) * r))
        rings.append(ring)
    for i in range(SEG):
        for j in range(AROUND):
            a, b = rings[i][j], rings[i][(j + 1) % AROUND]
            c, d = rings[i + 1][(j + 1) % AROUND], rings[i + 1][j]
            bm.faces.new((a, b, c, d))
    bm.faces.new(list(reversed(rings[0])))                    # ragged stump cap
    bm.faces.new(rings[-1])
    me = bpy.data.meshes.new("Finger")
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.materials.append(M["finger"])
    return me
fo = bpy.data.objects.new("Finger", finger_mesh()); FIN.objects.link(fo)
gg = Group("Finger_Nail", M["nail"], FIN)
gg.box((0, 0, 0), (.2, .26, .05))
o = gg.build(origin=(0, 0, 0)); o.location = (.04, -1.17, -.21); o.rotation_euler = (math.radians(-28), 0, 0); o.parent = fo
gg = Group("Finger_Bone", M["bone"], FIN)
gg.cyl((0, 0, 0), .09, .12, (90, 0, 0), seg=10)
o = gg.build(origin=(0, 0, 0)); o.location = (0, .03, 0); o.parent = fo
fo.location = (0, 0, -50)   # parked; the animation script attaches it to the feeder's hand

# ---------------------------------------------------------------- R15 cast rigs (proxies for the real avatars)
CAST = coll("RH_Cast")
FLOOR = 3.006  # HumanoidRootPart centre height of a default R15 above the floor
def rb(x, y, z):  # Roblox rig-space point (HRP at origin) -> Blender, standing on z = 0
    return Vector((-x, z, y + FLOOR))
R15 = {  # name: (parent, joint (Roblox, from parent C0), tail, part centre, part size)
    "LowerTorso": ("HumanoidRootPart", (0, -1, 0), (0, -.6, 0), (0, -.8, 0), (1.991, .401, 1.004)),
    "UpperTorso": ("LowerTorso", (0, -.6, 0), (0, 1.049, 0), (0, .2, 0), (1.943, 1.698, 1.004)),
    "Head": ("UpperTorso", (0, 1.049, 0), (0, 2.18, 0), (0, 1.586, 0), (1.159, 1.182, 1.161)),
    "RightUpperArm": ("UpperTorso", (.972, .798, 0), (1.5, .014, 0), (1.5, .369, 0), (1.001, 1.242, 1.002)),
    "RightLowerArm": ("RightUpperArm", (1.5, .014, 0), (1.5, -.756, 0), (1.5, -.224, 0), (1.001, 1.118, 1.002)),
    "RightHand": ("RightLowerArm", (1.5, -.756, 0), (1.5, -1.0, 0), (1.5, -.85, 0), (.984, .316, 1.028)),
    "LeftUpperArm": ("UpperTorso", (-.972, .798, 0), (-1.5, .014, 0), (-1.5, .369, 0), (1.001, 1.242, 1.002)),
    "LeftLowerArm": ("LeftUpperArm", (-1.5, .014, 0), (-1.5, -.756, 0), (-1.5, -.224, 0), (1.001, 1.118, 1.002)),
    "LeftHand": ("LeftLowerArm", (-1.5, -.756, 0), (-1.5, -1.0, 0), (-1.5, -.85, 0), (.984, .316, 1.028)),
    "RightUpperLeg": ("LowerTorso", (.498, -1.0, 0), (.5, -1.87, 0), (.5, -1.421, 0), (.993, 1.363, .973)),
    "RightLowerLeg": ("RightUpperLeg", (.5, -1.87, 0), (.5, -2.797, 0), (.5, -2.201, 0), (.993, 1.301, .973)),
    "RightFoot": ("RightLowerLeg", (.5, -2.797, 0), (.5, -2.85, -.5), (.5, -2.85, 0), (1.009, .312, 1.001)),
    "LeftUpperLeg": ("LowerTorso", (-.498, -1.0, 0), (-.5, -1.87, 0), (-.5, -1.421, 0), (.993, 1.363, .973)),
    "LeftLowerLeg": ("LeftUpperLeg", (-.5, -1.87, 0), (-.5, -2.797, 0), (-.5, -2.201, 0), (.993, 1.301, .973)),
    "LeftFoot": ("LeftLowerLeg", (-.5, -2.797, 0), (-.5, -2.85, -.5), (-.5, -2.85, 0), (1.009, .312, 1.001)),
}
ORDER = ["LowerTorso", "UpperTorso", "Head", "RightUpperArm", "RightLowerArm", "RightHand", "LeftUpperArm", "LeftLowerArm", "LeftHand",
         "RightUpperLeg", "RightLowerLeg", "RightFoot", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot"]

def make_r15(name, colors):
    arm = bpy.data.armatures.new(name + "_Arm")
    rig = bpy.data.objects.new(name + "_Rig", arm)
    CAST.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm.edit_bones
    hrp = eb.new("HumanoidRootPart"); hrp.head = rb(0, -1, 0) - Vector((0, 0, 1)); hrp.tail = rb(0, -1, 0)
    for n in ORDER:
        par, j, tail, _, _ = R15[n]
        b = eb.new(n); b.head = rb(*j); b.tail = rb(*tail)
        if (b.tail - b.head).length < .05:
            b.tail = b.head + Vector((0, 0, -.2))
        b.parent = eb[par]
        b.use_connect = False
    bpy.ops.object.mode_set(mode="OBJECT")
    # blocky Roblox body parts, rigidly bone-parented
    mats = {k: mat("RH_%s_%s" % (name, k), v) for k, v in colors.items()}
    for n in ORDER:
        _, _, _, c, s = R15[n]
        part = "skin" if n in ("Head", "RightHand", "LeftHand") else ("shirt" if ("Arm" in n or "Torso" in n) else "pants")
        if n == "LowerTorso": part = "pants"
        gg = Group("%s_%s" % (name, n), mats[part], CAST)
        gg.box((0, 0, 0), (s[0], s[2], s[1]))
        o = gg.build(origin=(0, 0, 0))
        o.location = rb(*c)
        if n == "Head":   # simple Roblox face for the previews
            fg = Group("%s_Face" % name, mats["face"], CAST)
            for sx in (-.2, .2):
                fg.box((sx, -.585, .1), (.12, .02, .2))
            fg.box((0, -.585, -.2), (.36, .02, .06))
            fo2 = fg.build(origin=(0, 0, 0)); fo2.location = rb(*c)
            fo2.parent = rig; fo2.parent_type = "BONE"; fo2.parent_bone = n
            fo2.matrix_world = Matrix.Translation(rb(*c))
        o.parent = rig; o.parent_type = "BONE"; o.parent_bone = n
        o.matrix_world = Matrix.Translation(rb(*c))
    return rig

feeder = make_r15("Feeder", {"skin": (234, 184, 146), "shirt": (28, 30, 44), "pants": (22, 22, 30), "face": (20, 20, 20)})
vessel = make_r15("Vessel", {"skin": (226, 172, 136), "shirt": (60, 64, 90), "pants": (36, 38, 54), "face": (20, 20, 20)})

result_info = {"set": len(SET.objects), "city": len(CITY.objects), "signs": len(signs), "finger_tris": sum(len(p.vertices) - 2 for p in fo.data.polygons)}
print(result_info)
