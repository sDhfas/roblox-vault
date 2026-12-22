# Noritoshi Kamo - Phase 5/6 models (2026-12-21). Uses the toolkit in Assets/ReggieStar/reggie_models.py.
#   import kamo_models as KM; KM.build(); KM.sheet(path); KM.export(path)
# 1 unit = 1 stud, front = +Y (Roblox LookVector), up = +Z.
import bpy, bmesh, math, random, os, sys
from mathutils import Vector as V, Matrix
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "ReggieStar"))
import reggie_models as T
from reggie_models import Asset, loft, box, cyl, tube, circle, pi, sin, cos
LACQ, BONE, GOLD, WRAP, VEIN = ("1C1216", "SmoothPlastic"), ("D8C9A8", "SmoothPlastic"), ("C79A46", "Metal"), ("8E1220", "Fabric"), ("FF2A36", "Neon")
BLOOD, DEEP, HOT = ("A80E1C", "SmoothPlastic"), ("4E0610", "SmoothPlastic"), ("FF5A52", "Neon")

def curve(pts, n):   # Catmull-Rom through (y, z, half width, half thickness)
    out = []; P = [pts[0]] + list(pts) + [pts[-1]]; m = len(pts) - 1
    for i in range(n + 1):
        u = i / n * m; k = min(int(u), m - 1); u -= k; a, b, c, d = P[k:k + 4]
        out.append([.5 * (2 * b[j] + (c[j] - a[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * u ** 3) for j in range(len(b))])
    return out
def sweep(bm, C, s=1, prof=((1, .35), (.55, 1), (-.55, 1), (-1, .35), (-1, -.35), (-.55, -1), (.55, -1), (1, -.35))):
    rings = []
    for i, (y, z, w, t) in enumerate(C):
        a, b = C[max(i - 1, 0)], C[min(i + 1, len(C) - 1)]; d = V((0, b[0] - a[0], (b[1] - a[1]) * s)).normalized(); nrm = V((0, d.z, -d.y)) * s
        rings.append([V((px * w, y, z * s)) + nrm * py * t for px, py in prof])
    loft(bm, rings if s > 0 else rings[::-1])
LIMB = [(.04, .34, .10, .10), (.10, .62, .115, .085), (.05, 1.0, .125, .06), (-.13, 1.42, .115, .05), (-.37, 1.82, .095, .042), (-.52, 2.12, .075, .038), (-.50, 2.36, .06, .036), (-.36, 2.54, .045, .034)]

def bow():
    a = Asset("KamoBow"); L = a.bm("Limbs", *LACQ); B = a.bm("Horn", *BONE); G = a.bm("Gold", *GOLD); R = a.bm("Grip", *WRAP); N = a.bm("Vein", *VEIN)
    C = curve(LIMB, 22)
    for s in (1, -1):
        sweep(L, C[:19], s); sweep(B, C[18:], s)
        # layered horn plate on the face of the limb + a vein of blood running through the lacquer
        for x in (-.05, .05):
            tube(N, [(x * (1 - i / 26) + .012 * sin(i * 1.7), c[0] + c[3] + .004, c[1] * s) for i, c in enumerate(C[3:18])], .014, 4)
        for i in (2, 9, 16, 18):
            c = C[i]; box(G, (0, c[0], c[1] * s), (c[2] * 2 + .05, c[3] * 2 + .05, .075), .015, Matrix.Rotation(-math.atan2(C[i + 1][0] - C[i - 1][0], C[i + 1][1] - C[i - 1][1]) * s, 3, 'X'))
        # hardened blood thorns where the limb leaves the riser
        for k, (z, ln, tilt) in enumerate(((.60, .30, .9), (.78, .22, 1.0), (.94, .15, 1.1))):
            y = .10 + .06 - k * .012; base = V((0, y, z * s)); tip = base + V((0, ln * sin(tilt), ln * cos(tilt) * s)); cyl(a.bm("Thorn", *BLOOD), base, tip, .045 - .008 * k, 0, 5)
        # string groove
        box(G, (0, -.53, 2.10 * s), (.19, .05, .05), .01)
    # riser: swept back at the hand, shelf for the arrow, gold cheeks
    RZ = [(.04, -.36, .10, .10), (.0, -.24, .105, .115), (-.05, -.08, .10, .125), (-.05, .08, .10, .125), (.0, .24, .105, .115), (.04, .36, .10, .10)]
    sweep(L, curve(RZ, 14))
    for i in range(9):    # wrapped grip, each turn overlaps the last
        z = -.245 + i * .061; box(R, (0, -.045 + abs(i - 4) * .006, z), (.25, .30, .07), .03, Matrix.Rotation(.22, 3, 'Y'))
    box(G, (.02, .045, .335), (.27, .28, .05), .02); box(G, (0, .045, -.335), (.25, .28, .05), .02); box(L, (.135, .03, .30), (.10, .20, .05), .015)
    for s in (-1, 1): cyl(G, (s * .10, .06, .46), (s * .135, .06, .46), .075, .06, 10); cyl(N, (s * .13, .06, .46), (s * .15, .06, .46), .038, .02, 8)
    # braided cord and tassel hanging from the lower band
    tube(R, [(.10 + .02 * sin(i), .10 + .012 * i, -.42 - .055 * i) for i in range(8)], .022, 5); cyl(G, (.10, .185, -.82), (.10, .19, -.90), .05, .04, 8)
    for i in range(7): an = i / 7 * 2 * pi; tube(R, [(.10 + .03 * cos(an), .19 + .03 * sin(an), -.89), (.10 + .055 * cos(an), .20 + .05 * sin(an), -1.06), (.10 + .05 * cos(an), .20 + .05 * sin(an), -1.22 - .03 * (i % 3))], .017, 4)

def arrow():   # pivot = nock (the end that sits on the string), points +Y, 2.75 long
    a = Asset("BloodArrow"); S = a.bm("Shaft", *DEEP); H = a.bm("Head", *BLOOD); N = a.bm("Vein", *VEIN); F = a.bm("Fletch", "B31526", "Fabric"); G = a.bm("Gold", *GOLD)
    cyl(S, (0, .02, 0), (0, 2.2, 0), .034, .030, 8); cyl(G, (0, .0, 0), (0, .09, 0), .045, .042, 8); cyl(G, (0, 2.10, 0), (0, 2.20, 0), .055, .045, 8)
    # blood runs up the shaft in two strands and hardens into the head
    for k in range(2): tube(N, [(.040 * cos(i * .75 + k * pi), .75 + i * .058, .040 * sin(i * .75 + k * pi)) for i in range(25)], .012, 4)
    prof = [(2.14, .05, .04), (2.24, .15, .055), (2.34, .175, .06), (2.52, .10, .045), (2.75, .004, .004)]
    loft(H, [[(w, y, 0), (w * .3, y, t), (-w * .3, y, t), (-w, y, 0), (-w * .3, y, -t), (w * .3, y, -t)] for y, w, t in prof])
    for s in (-1, 1):   # barbs
        loft(H, [[(s * .14, 2.30, .03), (s * .17, 2.30, 0), (s * .14, 2.30, -.03)], [(s * .245, 2.08, .008), (s * .25, 2.08, 0), (s * .245, 2.08, -.008)]])
        tube(N, [(s * .165, 2.32, 0), (s * .10, 2.50, 0), (0, 2.72, 0)], .012, 4)
    for k in range(3):  # swept vanes with a notched trailing edge
        an = pi / 2 + k * 2 * pi / 3; d = V((cos(an), 0, sin(an))); o = V((-sin(an), 0, cos(an))) * .008
        for i in range(5):
            y0 = .16 + i * .105; h = .15 - .017 * i; P = [d * .03 + V((0, y0, 0)), d * (.03 + h) + V((0, y0 - .10, 0)), d * (.03 + h * .92) + V((0, y0 + .0, 0)), d * .03 + V((0, y0 + .11, 0))]
            loft(F, [[p - o for p in P], [p + o for p in P]])

def blade():   # hardened blood blade (Blood Edge): pivot = middle, points +Y
    a = Asset("BloodBlade"); B = a.bm("Body", *BLOOD); E = a.bm("Edge", *HOT); D = a.bm("Core", *DEEP)
    ST = []   # (y, spine x, edge x, thickness)
    for i in range(12):
        u = i / 11; y = -1.0 + 2.1 * u; bend = .34 * sin(u * pi * .9); w = .30 * (sin(min(1, u * 2.4 + .22) * pi / 2)) * (1 - u ** 3.2) + .006
        ST.append((y, bend - w * .55, bend + w * .55, .07 * (1 - u ** 3) + .006))
    loft(B, [[(sx, y, 0), (sx * .55 + ex * .45, y, t), (sx * .22 + ex * .78, y, t * .45), (sx * .22 + ex * .78, y, -t * .45), (sx * .55 + ex * .45, y, -t)] for y, sx, ex, t in ST])
    loft(E, [[(sx * .22 + ex * .78, y, t * .46), (ex + .03, y, 0), (sx * .22 + ex * .78, y, -t * .46)] for y, sx, ex, t in ST])
    loft(D, [[(sx - .035, y, 0), (sx + .05, y, t * .8), (sx + .05, y, -t * .8)] for y, sx, ex, t in ST[:9]])
    for k, (y, x, l) in enumerate(((-.62, .05, .34), (-.30, .14, .30), (.02, .20, .24))): cyl(B, (x, y, 0), (x - .20, y - l, 0), .05, 0, 5)   # back spurs
    for i in range(5): cyl(E, (-.05 + .03 * i, -1.02 - .07 * i, .03 * sin(i * 2)), (-.05 + .03 * i, -1.10 - .07 * i, .03 * sin(i * 2)), .05 - .008 * i, .02, 6)

def needle():   # Piercing Blood: a spindle of compressed blood, pivot = tip, 5 long
    a = Asset("BloodNeedle"); C = a.bm("Core", "FFD9D2", "Neon"); S = a.bm("Shell", *VEIN); D = a.bm("Wrap", *BLOOD)
    T.revolve(C, [(.002, 0), (.05, -.35), (.085, -1.0), (.07, -2.4), (.002, -4.6)], 8, 'X')
    for k in range(3):
        rings = []
        for i in range(34):
            u = i / 33; x = -.12 - 4.7 * u; r = .19 * sin(min(1, u * 3.2) * pi / 2) * (1 - u) ** .55 + .02; an = i * .52 + k * 2 * pi / 3; w = .16 * (1 - u * .6)
            rings.append([V((x, r * cos(an + q) * rr, r * sin(an + q) * rr)) for q, rr in ((-w * 3, 1), (0, 1.28), (w * 3, 1), (0, .86))])
        loft(S if k else D, rings)
    for bm in (C, S, D):   # built along X, the game wants +Y
        bm.transform(Matrix.Rotation(pi / 2, 4, 'Z'))

def thorn():   # Crimson Snare: curved spike, pivot = ground, 3.4 high, hooks toward +Y
    a = Asset("BloodThorn"); B = a.bm("Body", *BLOOD); D = a.bm("Root", *DEEP); E = a.bm("Edge", *HOT)
    pts = []
    for i in range(12):
        u = i / 11; pts.append((V((0, 1.15 * u ** 2.2, 3.45 * u - .15)), .36 * (1 - u) ** .8 + .004, u))
    def ring(c, r, u, n=7): return [c + V((r * cos(2 * pi * k / n + u * 1.2) * (1 + .16 * (k % 2)), r * sin(2 * pi * k / n + u * 1.2) * (1 + .16 * (k % 2)), 0)) for k in range(n)]
    loft(B, [ring(*p) for p in pts])
    tube(E, [p[0] + V((0, -p[1] * 1.02, .02)) for p in pts[1:]], .028, 4)
    for k, (i, s, l) in enumerate(((3, 1, .95), (5, -1, .80), (7, 1, .60))): c, r, u = pts[i]; cyl(B, c, c + V((s * l * .8, .12, l * .75)), r * .42, 0, 5)
    for k in range(7): an = k * .9; cyl(D, (.3 * cos(an), .3 * sin(an), -.1), (.62 * cos(an), .62 * sin(an), .32 + .14 * (k % 3)), .15, 0, 5)

def ring():   # Crimson Snare: the seal on the floor, radius 1 at the outer line (scaled in game), flat
    a = Asset("SnareSeal"); N = a.bm("Line", *VEIN); P = a.bm("Pool", "5E0812", "SmoothPlastic"); random.seed(4)
    n = 40; R0 = [.90 + .055 * sin(i * 2 * pi / n * 7) + .03 * sin(i * 2 * pi / n * 13 + 1) for i in range(n)]
    loft(P, [[(R0[i] * cos(2 * pi * i / n), R0[i] * sin(2 * pi * i / n), z) for i in range(n)] for z in (0, .012)])
    def flat(p, q, w, z=.022): p, q = V((*p, 0)), V((*q, 0)); d = (q - p).normalized(); o = V((-d.y, d.x, 0)) * w; loft(N, [[p - o, q - o, q + o, p + o], [x + V((0, 0, z)) for x in (p - o, q - o, q + o, p + o)]])
    def arc(r, w, a0, a1, m, z=.022): loft(N, [[(r0 * cos(t), r0 * sin(t), zz) for r0, zz in ((r - w, 0), (r - w, z), (r + w, z), (r + w, 0))] for t in [a0 + (a1 - a0) * i / m for i in range(m + 1)]])
    for k in range(6): arc(.985, .014, k * pi / 3 + .06, (k + 1) * pi / 3 - .06, 8)
    arc(.80, .008, 0, 2 * pi, 40); arc(.36, .010, 0, 2 * pi, 24)
    for k in range(6):
        t = k * pi / 3; f = lambda r, d=0: (r * cos(t + d), r * sin(t + d))
        flat(f(.36), f(.80), .008); flat(f(.80, .0), f(.80, 2 * pi / 3), .006)          # hexagram
        for s in (-1, 1): flat(f(.985), f(.87, s * .10), .010)                               # barbs pointing in
        c = V((*f(.58, pi / 6), 0)); an = t + pi / 6
        flat((c.x + .06 * cos(an), c.y + .06 * sin(an)), (c.x - .06 * cos(an), c.y - .06 * sin(an)), .009); flat((c.x + .045 * sin(an), c.y - .045 * cos(an)), (c.x - .045 * sin(an), c.y + .045 * cos(an)), .009)

def coil():   # a stream of blood circling a body: open ring, radius 1.75, tapering tail, beads breaking off
    a = Asset("BloodCoil"); B = a.bm("Stream", "C4101F", "Glass"); N = a.bm("Core", *VEIN); random.seed(9)
    rings, core = [], []
    for i in range(37):
        u = i / 36; an = u * 5.2; r = 1.75 + .10 * sin(u * 17); z = .55 * (u - .5) + .10 * sin(u * 11); w = (.17 + .05 * sin(u * 23)) * sin(min(1, u * 5) * pi / 2) * (1 - u ** 4) + .008
        c = V((r * cos(an), r * sin(an), z)); o = V((cos(an), sin(an), 0)); rings.append([c + o * w * cos(q) * .62 + V((0, 0, 1)) * w * sin(q) for q in [k * pi / 3 for k in range(6)]]); core.append(c)
    loft(B, rings); tube(N, core[2:-3], .035, 4)
    for i in range(8): an = 5.25 + i * .10; c = V((1.75 * cos(an) + random.uniform(-.1, .1), 1.75 * sin(an) + random.uniform(-.1, .1), .3 + random.uniform(-.1, .1))); T.revolve(B, [(.004, -.07 + .005 * i), (.06 - .005 * i, 0), (.004, .07 - .005 * i)], 6, at=c)

def build():
    T.ASSETS.clear(); T.MATS.clear()
    sc = bpy.data.scenes.get("Kamo")
    if sc:
        for o in list(sc.objects): bpy.data.objects.remove(o)
        bpy.data.scenes.remove(sc)
    sc = bpy.data.scenes.new("Kamo"); bpy.context.window.scene = sc
    for f in (bow, arrow, blade, needle, thorn, ring, coil): f()
    rep = {}
    for nm, a in T.ASSETS.items():
        lo, hi = V((1e9,) * 3), V((-1e9,) * 3); tris = 0
        for pn, bm in a.parts.items():
            bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=.0004); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges[:], dist=.0004)
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.triangulate(bm, faces=bm.faces[:])
            for f in bm.faces: f.smooth = True
            for e in bm.edges: e.smooth = len(e.link_faces) == 2 and e.calc_face_angle(3) < math.radians(38)
            for v in bm.verts: lo = V(map(min, lo, v.co)); hi = V(map(max, hi, v.co))
            tris += len(bm.faces); me = bpy.data.meshes.new(nm + "__" + pn); bm.to_mesh(me); bm.free()
            hx, mt, tr = T.MATS[nm + "__" + pn]; ma = bpy.data.materials.get("KM_" + hx + mt) or bpy.data.materials.new("KM_" + hx + mt); ma.use_nodes = True
            c = [int(hx[i:i + 2], 16) / 255 for i in (0, 2, 4)]; c = (*[v ** 2.2 for v in c], 1); ma.diffuse_color = c; bs = ma.node_tree.nodes["Principled BSDF"]; bs.inputs["Base Color"].default_value = c
            bs.inputs["Metallic"].default_value = .8 if mt == "Metal" else 0; bs.inputs["Roughness"].default_value = .35 if mt in ("Metal", "SmoothPlastic", "Glass") else .8
            if mt == "Neon": bs.inputs["Emission Color"].default_value = c; bs.inputs["Emission Strength"].default_value = 1.6
            me.materials.append(ma); o = bpy.data.objects.new(nm + "__" + pn, me); sc.collection.objects.link(o)
        pm = bpy.data.meshes.new(nm + "__PIVOT"); t = bmesh.new(); bmesh.ops.create_cube(t, size=.02); t.to_mesh(pm); t.free(); o = bpy.data.objects.new(nm + "__PIVOT", pm); sc.collection.objects.link(o); o.hide_render = True
        rep[nm] = {"tris": tris, "size": [round(v, 2) for v in hi - lo], "lo": [round(v, 2) for v in lo]}
    return rep
VIEWS = [("KamoBow", (4.6, 2.6, .6), 5.6), ("KamoBow", (2.0, 1.4, .5), 1.7), ("BloodArrow", (2.6, 3.6, 1.8), 3.0), ("BloodBlade", (1.2, -1.6, 2.6), 2.5), ("BloodNeedle", (3.2, 1.4, 1.6), 5.2), ("BloodThorn", (4.4, 1.6, 2.4), 4.4), ("SnareSeal", (0, -1.4, 2.4), 2.3), ("BloodCoil", (2.6, 3.6, 3.0), 4.4)]
def sheet(path, w=480):
    import numpy as np, tempfile
    sc = bpy.data.scenes["Kamo"]; bpy.context.window.scene = sc; sc.render.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE_NEXT'
    sc.render.resolution_x = sc.render.resolution_y = w; sc.render.image_settings.file_format = 'PNG'
    wd = bpy.data.worlds.get("KamoWorld") or bpy.data.worlds.new("KamoWorld"); wd.use_nodes = True; wd.node_tree.nodes["Background"].inputs[0].default_value = (.30, .32, .37, 1); sc.world = wd
    for nm, tp in (("KSun", "SUN"), ("KCam", "CAMERA")):
        if nm not in bpy.data.objects:
            d = bpy.data.lights.new(nm, "SUN") if tp == "SUN" else bpy.data.cameras.new(nm); o = bpy.data.objects.new(nm, d); sc.collection.objects.link(o)
    su, ca = bpy.data.objects["KSun"], bpy.data.objects["KCam"]; su.data.energy = 3.2; su.rotation_euler = (.8, .3, .9); sc.camera = ca; ca.data.type = 'ORTHO'
    tiles = []; d = tempfile.mkdtemp()
    for i, (nm, c, sz) in enumerate(VIEWS):
        obs = [o for o in sc.objects if o.name.startswith(nm + "__") and not o.name.endswith("PIVOT")]
        for o in sc.objects:
            if o.type == 'MESH': o.hide_render = o not in obs
        P = [o.matrix_world @ V(b) for o in obs for b in o.bound_box]; mid = sum(P, V((0, 0, 0))) / len(P) if sz > 2 else V((0, 0, .1))
        ca.location = mid + V(c).normalized() * 12; ca.rotation_euler = (mid - ca.location).to_track_quat('-Z', 'Y').to_euler(); ca.data.ortho_scale = sz
        p = os.path.join(d, "%d.png" % i); sc.render.filepath = p; bpy.ops.render.render(write_still=True, scene=sc.name)
        im = bpy.data.images.load(p); px = np.array(im.pixels[:], np.float32).reshape(w, w, 4); bpy.data.images.remove(im); tiles.append(px)
    big = np.vstack([np.hstack(tiles[4:8]), np.hstack(tiles[0:4])]); im = bpy.data.images.new("ks", big.shape[1], big.shape[0]); im.pixels = big.ravel(); im.file_format = 'JPEG'; im.filepath_raw = path; im.save(); bpy.data.images.remove(im)
    for o in sc.objects: o.hide_render = o.name.endswith("PIVOT")
def export(path):
    bpy.context.window.scene = bpy.data.scenes["Kamo"]; return T.export(path, 12)
