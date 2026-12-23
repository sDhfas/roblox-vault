# Reggie Star - Phase 1 models (2026-12-21). Run inside Blender:  exec(open(path).read()); build_all()
# 1 Blender unit = 1 stud. Front of everything = +Y (Roblox -Z / LookVector), up = +Z.
# Every asset is a set of parts (one mesh per material). A tiny "PIVOT" cube marks its pivot and is dropped in Studio.
import bpy, bmesh, math, random, os, json
from mathutils import Vector as V, Matrix
pi, sin, cos = math.pi, math.sin, math.cos
MATS = {}   # part key -> (hex, roblox material, reflect/transparency)
ASSETS = {}

class Asset:
    def __init__(s, name): s.name = name; s.parts = {}; ASSETS[name] = s; s.pivot = V((0, 0, 0))
    def bm(s, part, hexcol=None, mat=None, tr=0):
        if part not in s.parts:
            s.parts[part] = bmesh.new(); MATS[s.name + "__" + part] = (hexcol, mat, tr)
        return s.parts[part]

# ------------------------------------------------------------ building blocks
def loft(bm, rings, cap0=True, cap1=True, closed=True):
    vs = [[bm.verts.new(p) for p in r] for r in rings]
    n = len(rings[0]); fs = []
    for a, b in zip(vs, vs[1:]):
        for i in range(n if closed else n - 1):
            j = (i + 1) % n
            q = []
            for v in (a[i], a[j], b[j], b[i]):
                if v not in q: q.append(v)
            if len(q) > 2: fs.append(bm.faces.new(q))
    if cap0: fs.append(bm.faces.new(vs[0][::-1]))
    if cap1: fs.append(bm.faces.new(vs[-1]))
    return fs
def box(bm, c, s, bev=0, rot=None):
    x, y, z = s[0] / 2, s[1] / 2, s[2] / 2
    t = bmesh.new(); bmesh.ops.create_cube(t, size=1)
    for v in t.verts: v.co = V((v.co.x * s[0], v.co.y * s[1], v.co.z * s[2]))
    if bev: bmesh.ops.bevel(t, geom=t.edges[:], offset=bev, segments=1, affect='EDGES', clamp_overlap=True)
    m = Matrix.Translation(V(c)) @ (rot.to_4x4() if rot else Matrix.Identity(4))
    add(bm, t, m)
def add(bm, t, m=None):
    if m: t.transform(m)
    me = bpy.data.meshes.new("t"); t.to_mesh(me); t.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
def basis(d):
    d = V(d).normalized(); u = V((0, 0, 1)) if abs(d.z) < .9 else V((1, 0, 0)); a = d.cross(u).normalized(); return a, a.cross(d).normalized()
def circle(c, d, r, n, ry=None, ph=0):
    a, b = basis(d); ry = ry or r
    return [V(c) + a * r * cos(ph + 2 * pi * i / n) + b * ry * sin(ph + 2 * pi * i / n) for i in range(n)]
def cyl(bm, p0, p1, r0, r1=None, n=12, bev=0):
    r1 = r0 if r1 is None else r1; p0, p1 = V(p0), V(p1); d = (p1 - p0).normalized()
    if bev: loft(bm, [circle(p0, d, r0 - bev, n), circle(p0 + d * bev, d, r0, n), circle(p1 - d * bev, d, r1, n), circle(p1, d, r1 - bev, n)])
    else: loft(bm, [circle(p0, d, r0, n), circle(p1, d, max(r1, .002), n)])
def revolve(bm, prof, n=16, axis='Z', at=(0, 0, 0)):
    rings = []
    for r, z in prof:
        r = max(r, .003)
        rings.append([V(at) + (V((r * cos(2 * pi * i / n), r * sin(2 * pi * i / n), z)) if axis == 'Z' else V((z, r * cos(2 * pi * i / n), r * sin(2 * pi * i / n)))) for i in range(n)])
    loft(bm, rings)
def strut(bm, p0, p1, w, n=4): cyl(bm, p0, p1, w, w, n)
def tube(bm, pts, r, n=4, close=False):
    P = [V(p) for p in pts]; rings = []; ref = None
    for i, p in enumerate(P):
        a = P[i - 1] if (i or close) else p; b = P[(i + 1) % len(P)] if (i < len(P) - 1 or close) else p
        d = (b - a).normalized()
        if ref is None: ref = basis(d)[0]
        ref = (ref - d * ref.dot(d)).normalized(); o = d.cross(ref)
        rings.append([p + ref * r * cos(2 * pi * k / n) + o * r * sin(2 * pi * k / n) for k in range(n)])
    if close: loft(bm, rings + [rings[0]], False, False)
    else: loft(bm, rings)
def panel(bm, pts, th):  # flat plate from 3-4 corner points, pushed out along its normal
    P = [V(p) for p in pts]; nrm = (P[1] - P[0]).cross(P[2] - P[0]).normalized()
    loft(bm, [[p - nrm * .06 for p in P], [p + nrm * th for p in P]])
def text(bm, s, size, m, ext=.02, res=1):
    c = bpy.data.curves.new("txt", 'FONT'); c.body = s; c.size = size; c.extrude = ext; c.resolution_u = res; c.align_x = 'CENTER'; c.align_y = 'CENTER'
    o = bpy.data.objects.new("txt", c); bpy.context.scene.collection.objects.link(o)
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    me.transform(m); bm.from_mesh(me)
    bpy.data.objects.remove(o); bpy.data.curves.remove(c); bpy.data.meshes.remove(me)
def cut(bm, cutters):
    def ob(b, nm):
        me = bpy.data.meshes.new(nm); bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); b.to_mesh(me); o = bpy.data.objects.new(nm, me); bpy.context.scene.collection.objects.link(o); return o
    a = ob(bm, "a"); c = ob(cutters, "c"); md = a.modifiers.new("b", 'BOOLEAN'); md.object = c; md.operation = 'DIFFERENCE'; md.solver = 'EXACT'; md.use_self = True
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(a.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bm.clear(); bm.from_mesh(me); cutters.free()
    for o in (a, c): d = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(d)
    bpy.data.meshes.remove(me)

STEEL, EDGE, DARK, BRASS = ("8E959E", "Metal"), ("D9DEE4", "Metal"), ("24262B", "SmoothPlastic"), ("B08D4A", "Metal")
# ------------------------------------------------------------ knives (blade up +Z, cutting edge +Y, grip centre = pivot)
def blade(a, st, t, edge_t=None):
    B, E = a.bm("Blade", *STEEL), a.bm("Edge", *EDGE)
    rb, re = [], []
    for i, (sp, bv, ed, k) in enumerate(st):
        h = t / 2 * k; s, b, e = V((0, *sp)), V((0, *bv)), V((0, *ed)); x = V((h, 0, 0))
        rb.append([s + x * .7, s.lerp(b, .25) + x, b + x, b - x, s.lerp(b, .25) - x, s - x * .7]); re.append([b + x, e, b - x])
    loft(B, rb); loft(E, re)
def grip(a, prof, col, mat, part="Grip", n=10, y0=lambda z: 0):
    loft(a.bm(part, col, mat), [[V((rx * cos(2 * pi * i / n + pi / n), y0(z) + ry * sin(2 * pi * i / n + pi / n), z)) for i in range(n)] for z, rx, ry in prof])
def knives():
    # 1 traditional tactical knife: clip point, fuller, crossguard, ribbed rubber handle
    a = Asset("Knife1_Tactical"); L = 1.35; st = []
    for z in (.36, .5, .8, 1.1, 1.3, 1.45, 1.58, 1.68, 1.74):
        sp = -.17 if z < 1.2 else -.17 + .27 * ((z - 1.2) / .54) ** .8; ed = .17 if z < 1.3 else .17 - .06 * ((z - 1.3) / .44) ** 2
        st.append(((sp, z), (min(sp + (ed - sp) * .62, ed - .012), z), (ed, z), 1 if z < 1.5 else max(.25, 1 - (z - 1.5) * 3)))
    blade(a, st, .075)
    for s in (-1, 1): box(a.bm("Dark", *DARK), (s * .036, -.07, .82), (.012, .05, .72), .004)
    box(a.bm("Guard", "3A3D44", "Metal"), (0, 0, .33), (.16, .56, .07), .02)
    prof = []
    for i in range(13): z = -.42 + i * .0585; b = .012 if i % 2 else 0; prof.append((z, .085 + b, .125 + b + .012 * sin(i * .5)))
    grip(a, prof, "1E2024", "SmoothPlastic"); box(a.bm("Guard"), (0, 0, -.46), (.17, .25, .08), .025)
    # 2 curved combat knife: hooked blade and finger ring
    a = Asset("Knife2_Curved"); st = []; R = 1.15
    for i in range(12):
        u = i / 11; an = u * 1.15; w = .30 * (1 - u ** 2.2) + .012; c = V((-R + R * cos(an), .32 + R * sin(an)))
        out = V((cos(an), sin(an))); sp = c - out * w * .5; ed = c + out * w * .5; bv = sp.lerp(ed, .55)
        # mirrored so the edge sits on the inside of the hook
        f = lambda p: (-p.x, p.y)
        st.append((f(ed), f(ed.lerp(sp, .55)), f(sp), 1 - .7 * u))
    blade(a, st, .085)
    prof = [(z, .075 + .012 * sin(z * 14), .13 + .022 * cos(z * 13)) for z in [-.4 + .06 * i for i in range(13)]]
    grip(a, prof, "5A3A22", "Wood", y0=lambda z: -.10 * ((z + .02) / .4) ** 2)
    for z in (-.2, 0.02, .2): cyl(a.bm("Brass", *BRASS), (-.1, -.03, z), (.1, -.03, z), .032, n=8)
    tube(a.bm("Ring", "6E747D", "Metal"), [(0, -.13 + .17 * cos(t * pi / 9), -.58 + .17 * sin(t * pi / 9)) for t in range(18)], .042, 6, True)
    box(a.bm("Ring"), (0, 0, .33), (.17, .33, .07), .02)
    # 3 slim throwing dagger: one piece of steel, double edged, holes in the tang
    a = Asset("Knife3_Throwing"); B, E = a.bm("Blade", "A9B0B9", "Metal"), a.bm("Edge", *EDGE)
    ws = [(.18, .06), (.3, .15), (.42, .125), (.75, .115), (1.2, .1), (1.6, .062), (1.86, .008)]
    loft(B, [[(0.034, w * .5, z), (.034, -w * .5, z), (-.034, -w * .5, z), (-.034, w * .5, z)] for z, w in ws])
    for s in (-1, 1): loft(E, [[(.034, s * w * .5, z), (0, s * w, z), (-.034, s * w * .5, z)] for z, w in ws])
    T = bmesh.new(); loft(T, [[(x, y, z) for x, y in ((.032, w), (.032, -w), (-.032, -w), (-.032, w))] for z, w in ((-.62, .05), (-.56, .10), (-.44, .115), (-.3, .07), (.1, .06), (.2, .075))])
    H = bmesh.new()
    for z, r in ((-.47, .055), (-.2, .026), (-.05, .026), (.09, .026)): cyl(H, (-.2, 0, z), (.2, 0, z), r, n=10)
    cut(T, H); add(B, T)
    cord = a.bm("Cord", "8C1D26", "Fabric")
    for i in range(6): z = -.3 + i * .085; tube(cord, [(.052 * cos(k * pi / 4), .085 * sin(k * pi / 4), z + .035 * (k / 8)) for k in range(8)], .02, 4, True)
    # 4 heavy butcher blade: tall cleaver with a hanging hole, riveted wood scales
    a = Asset("Knife4_Cleaver"); st = []
    for z, y0, y1 in ((.3, -.16, .1), (.36, -.2, .3), (.42, -.21, .46), (.9, -.22, .49), (1.4, -.24, .5), (1.5, -.235, .49), (1.56, -.2, .45)):
        st.append(((y0, z), (y0 + (y1 - y0) * .8, z), (y1, z), 1))
    blade(a, st, .1)
    H = bmesh.new(); cyl(H, (-.3, -.08, 1.36), (.3, -.08, 1.36), .075, n=12); cut(a.parts["Blade"], H)
    box(a.bm("Bolster", "5B616A", "Metal"), (0, -.03, .27), (.17, .28, .1), .02)
    prof = [(-.62, .07, .11), (-.58, .09, .16), (-.48, .092, .165), (-.3, .085, .125), (-.1, .088, .13), (.1, .088, .14), (.23, .085, .135)]
    grip(a, prof, "7A4A27", "Wood", y0=lambda z: .05 * (z + .1) ** 2 * (1 if z < -.1 else 0))
    for z in (-.42, -.12, .14): cyl(a.bm("Brass", *BRASS), (-.103, 0.01, z), (.103, 0.01, z), .035, n=8)
    # 5 serrated knife: saw teeth on the edge, hooked spine, cord-wrapped handle
    a = Asset("Knife5_Serrated"); st = []
    for i in range(18):          # straight saw-toothed run
        z = .36 + i * .06; ed = .2 + .035 * sin(i * .18) - (.085 if i % 2 else 0); sp = -.13 - .05 * sin(i * .17)
        st.append(((sp, z), (.03, z), (ed, z), 1))
    for z, sp, ed, k in ((1.42, -.13, .2, 1), (1.52, -.05, .19, .9), (1.6, .0, .165, .75), (1.67, .035, .125, .5), (1.72, .062, .085, .3)):
        st.append(((sp, z), (sp + (ed - sp) * .5, z), (ed, z), k))
    blade(a, st, .08)
    for z in (.62, .8): loft(a.bm("Blade"), [[(x, -.17, z - .07), (x, -.28, z + .05), (x, -.17, z + .06)] for x in (-.03, .03)])
    box(a.bm("Guard", "2C2F36", "Metal"), (0, .03, .32), (.16, .46, .08), .025); loft(a.bm("Guard"), [[(x, .2, .28), (x, .3, .28), (x, .33, .16), (x, .24, .24)] for x in (-.05, .05)])
    grip(a, [(-.45, .07, .11), (.28, .075, .12)], "15161A", "SmoothPlastic", "Core")
    w = a.bm("Wrap", "3F4A33", "Fabric")
    for i in range(9): z = -.38 + i * .075; tube(w, [(.082 * cos(k * pi / 4), .128 * sin(k * pi / 4), z + .02 * cos(k * pi / 4 + i * pi)) for k in range(8)], .034, 4, True)
    loft(a.bm("Guard"), [circle((0, 0, -.45), (0, 0, -1), .12, 6), circle((0, 0, -.52), (0, 0, -1), .12, 6), circle((0, 0, -.66), (0, 0, -1), .03, 6)])

# ------------------------------------------------------------ receipt (stands up, print faces +Y, pivot = centre)
def receipt():
    a = Asset("Receipt"); R = random.Random(4); P = a.bm("Paper", "EFE6CF", "SmoothPlastic"); K = a.bm("Print", "3A3430", "SmoothPlastic"); S = a.bm("Stamp", "B3262E", "SmoothPlastic")
    Hh, Wd = 2.3, 1.0; ny, nx = 15, 6
    def surf(x, z):  # folds, curl and a lifted corner
        u = z / Hh; y = .045 * sin(u * 9.5) + .16 * u * u + .03 * sin(x * 5 + u * 4)
        for f in (-.33, .02, .36): y -= .05 * max(0, 1 - abs(u - f) / .05)
        return y + .10 * max(0, x / Wd + .2) * max(0, -u - .3) * 4
    def edge(z, s): return s * (Wd / 2) + s * -.018 * abs(sin(z * 13.7 + s)) - s * (.03 if abs(z - .63) < .06 and s > 0 else 0)
    top, bot = [], []
    for side, off in ((1, .007), (-1, -.007)):
        g = [];
        for j in range(ny + 1):
            z0 = -Hh / 2 + Hh * j / ny; row = []
            for i in range(nx * 2 + 1):
                t = i / (nx * 2); x = edge(z0, -1) * (1 - t) + edge(z0, 1) * t; z = z0
                if j == 0: z += .045 if i % 2 else 0     # torn zigzag bottom
                if j == ny: z += -.03 * abs(sin(i * 2.3))
                row.append(P.verts.new((x, surf(x, z) + off, z)))
            g.append(row)
        for A, B in zip(g, g[1:]):
            for i in range(nx * 2): f = (A[i], A[i + 1], B[i + 1], B[i]); P.faces.new(f if side < 0 else f[::-1])
    def mark(x, z, w, h, bm=K):
        o = .024; c = [(x - w / 2, z - h / 2), (x + w / 2, z - h / 2), (x + w / 2, z + h / 2), (x - w / 2, z + h / 2)]
        bm.faces.new([bm.verts.new((px, surf(px, pz) + o, pz)) for px, pz in c][::-1])
    def word(s, size, x, z, bm=K, rot=0):
        t = bmesh.new(); text(t, s, size, Matrix.Rotation(rot, 4, 'Z'), 0, 1)
        for v in t.verts: px, pz = -v.co.x + x, v.co.y + z; v.co = V((px, surf(px, pz) + .026, pz))
        me = bpy.data.meshes.new("w"); t.to_mesh(me); t.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    word("RECEIPT", .19, 0, .93); mark(0, .79, .8, .012); mark(0, .765, .8, .012)
    z = .67
    for i in range(8):   # item lines: name on the left, price on the right (mirrored: we look at it from +Y)
        w = R.uniform(.2, .42); mark(.4 - w / 2, z, w, .032)
        if R.random() > .4: w2 = R.uniform(.08, .16); mark(.4 - w - .04 - w2 / 2, z, w2, .032)
        w = R.uniform(.1, .17); mark(-.4 + w / 2, z, w, .032); z -= .105
    mark(0, z + .02, .8, .012); word("TOTAL", .13, .22, z - .09); word("$99", .13, -.27, z - .09); z -= .23
    x = .38
    while x > -.36: w = R.choice([.012, .02, .035]); mark(x - w / 2, z - .1, w, .19); x -= w + R.choice([.014, .025])
    word("PAID", .26, -.12, .28, S, .35)
    for sx in (-1, 1): pass

def receipt_burn():   # the same sheet cut into irregular scraps, so a burn can eat across it piece by piece
    a = Asset("ReceiptBurn"); R = random.Random(9); Hh, Wd = 2.3, 1.0; nx, ny = 3, 7
    def surf(x, z):
        u = z / Hh; y = .045 * sin(u * 9.5) + .16 * u * u + .03 * sin(x * 5 + u * 4)
        for f in (-.33, .02, .36): y -= .05 * max(0, 1 - abs(u - f) / .05)
        return y + .10 * max(0, x / Wd + .2) * max(0, -u - .3) * 4
    G = [[(-Wd / 2 + Wd * i / nx + (R.uniform(-.09, .09) if 0 < i < nx else R.uniform(-.015, .015)), -Hh / 2 + Hh * j / ny + (R.uniform(-.09, .09) if 0 < j < ny else 0)) for i in range(nx + 1)] for j in range(ny + 1)]
    edge = {}
    def mid(p, q):  # ragged shared edge
        k = tuple(sorted((p, q)))
        if k not in edge: edge[k] = ((p[0] + q[0]) / 2 + R.uniform(-.05, .05), (p[1] + q[1]) / 2 + R.uniform(-.05, .05))
        return edge[k]
    for j in range(ny):
        for i in range(nx):
            c = [G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i]]; ring = []
            for k in range(4): ring += [c[k], mid(c[k], c[(k + 1) % 4])]
            ce = (sum(p[0] for p in c) / 4, sum(p[1] for p in c) / 4); bm = a.bm("P%02d" % (j * nx + i), "EFE6CF", "SmoothPlastic")
            for off, fl in ((.007, 1), (-.007, 0)):
                vs = [bm.verts.new((x, surf(x, z) + off, z)) for x, z in ring]; m = bm.verts.new((ce[0], surf(*ce) + off, ce[1]))
                for k in range(8): t = (m, vs[k], vs[(k + 1) % 8]); bm.faces.new(t[::-1] if fl else t)

# ------------------------------------------------------------ vehicles
def car(name, paint, body, cab, wheels, r, arch=1.17, rim="C9CED6", spokes=5, tint="1B2530", trim="1A1C20", walls=None, door=(), belt=None):
    a = Asset(name); P = a.bm("Paint", *paint); T = a.bm("Trim", trim, "SmoothPlastic"); G = a.bm("Glass", tint, "Glass", .15); M = a.bm("Metal", rim, "Metal"); K = a.bm("Tyre", "141416", "SmoothPlastic")
    rings = []
    for y, hw, zb, zs, zt in body:
        h = zs - zb; q = [(0, zb), (hw * .86, zb), (hw * .97, zb + .22 * h), (hw, zb + .6 * h), (hw * .985, zs - .08 * h), (hw * .93, zs), (hw * .62, zs + (zt - zs) * .8), (0, zt)]
        rings.append([V((x, y, z)) for x, z in q] + [V((-x, y, z)) for x, z in q[-2:0:-1]])
    loft(P, rings)
    if walls:
        for c, s in walls: box(P, c, s, .07)
    H = bmesh.new(); hw = max(b[1] for b in body)
    for y in wheels:
        for s in (-1, 1): cyl(H, (s * (hw + .6), y, r), (s * (hw - 1.05), y, r), r * arch, n=20)
    cut(P, H)
    # wheels
    for y in wheels:
        for s in (-1, 1):
            xo = s * (hw - .02); xi = s * (hw - .82); c = lambda x: (x, y, r)
            cyl(K, c(xi), c(xo), r, n=16, bev=.13)
            cyl(T, c(xi + s * .05), c(xi - s * .12), r * arch * .97, n=14)   # dark inner arch
            cyl(M, c(xo - s * .05), c(xo + s * .03), r * .66, r * .62, 14); cyl(T, c(xo), c(xo + s * .035), r * .54, n=16)
            for k in range(spokes):
                an = 2 * pi * k / spokes; d = V((0, cos(an), sin(an)))
                loft(M, [[V(c(xo + s * e)) + d * rr + V((0, -d.z, d.y)) * w for rr, w in ((.08, -.1), (r * .58, -.07), (r * .58, .07), (.08, .1))] for e in (.0, .085)])
            cyl(M, c(xo), c(xo + s * .12), r * .17, n=8)
    # greenhouse: glass block, painted roof and pillars
    y0, y1, t0, t1, h0, h1, z0, z1 = cab
    b = [(h0, y0), (h0, y1), (-h0, y1), (-h0, y0)]; t = [(h1, t0), (h1, t1), (-h1, t1), (-h1, t0)]
    loft(G, [[(x * .985, y, z0) for x, y in b], [(x * .985, y, z1) for x, y in t]])
    ov = .1; rf = lambda k, z: [(x * k + math.copysign(ov, x) * (k > .95), (t0 + t1) / 2 + (y - (t0 + t1) / 2) * k + math.copysign(ov, y - (t0 + t1) / 2) * (k > .95), z) for x, y in t]
    loft(P, [rf(1, z1 - .07), rf(1, z1 + .07), rf(.86, z1 + .2)])
    for (bx, by), (tx, ty) in zip(b, t): strut(P, (bx, by, z0 - .1), (tx, ty, z1 + .02), .15)
    for yb in door:
        k = (yb - y0) / (y1 - y0); yt = t0 + (t1 - t0) * min(max((yb - t0) / (t1 - t0), .05), .95)
        for s in (-1, 1): strut(P, (s * h0, yb, z0 - .1), (s * h1, yt, z1), .11)
    return a, P, T, G, M
def lamp(a, part, col, pts, s): 
    for x, y, z in pts: box(a.bm(part, col, "Neon" if part != "Amber" else "SmoothPlastic"), (x, y, z), s, .04)
def seams(T, hw, ys, z0, z1, sill):
    for s in (-1, 1):
        for y in ys: box(T, (s * hw, y, (z0 + z1) / 2), (.07, .045, z1 - z0))
        box(T, (s * hw * .985, (ys[0] + ys[-1]) / 2, sill), (.1, ys[-1] - ys[0] + .8, .16), .03)
        for y in ys[1:]: box(T, (s * (hw + .02), y - .45, z1 - .28), (.1, .42, .1), .03)
def mirrors(P, G, hw, y, z):
    for s in (-1, 1): box(P, (s * (hw + .3), y, z), (.42, .3, .34), .08); strut(P, (s * (hw - .15), y, z - .15), (s * (hw + .2), y, z - .05), .06); box(G, (s * (hw + .3), y - .15, z), (.32, .04, .24))
def vehicles():
    # A: small rounded hatchback
    B = [(-6, 2.2, 1.05, 2.45, 2.65), (-5.75, 2.55, .85, 2.8, 3), (-4.6, 2.75, .75, 2.92, 3.12), (-2, 2.8, .72, 2.9, 3.1), (1, 2.8, .72, 2.86, 3.08), (3.2, 2.75, .74, 2.68, 3), (4.9, 2.6, .8, 2.36, 2.66), (5.75, 2.32, .9, 2, 2.25), (6, 2, 1.1, 1.8, 1.98)]
    a, P, T, G, M = car("CarA_Hatchback", ("E0A526", "SmoothPlastic"), B, (-5.5, 2.9, -4.3, .9, 2.48, 2.02, 2.85, 5), (-3.75, 3.75), 1.1, spokes=7, door=(-1.3,))
    seams(T, 2.78, (-3, -1.3, 1.7), 1.15, 2.75, .82); mirrors(P, G, 2.6, 1.9, 3.15)
    lamp(a, "Head", "FFF3D6", [(s * 1.72, 5.7, 2) for s in (-1, 1)], (.8, .4, .5)); lamp(a, "Tail", "C81E28", [(s * 2.05, -5.88, 2.35) for s in (-1, 1)], (.45, .35, .85))
    box(T, (0, 5.93, 1.35), (2.7, .3, .42), .06); box(T, (0, -5.95, 1.2), (3.8, .3, .45), .08); box(M, (0, -6.1, 1.95), (1.3, .08, .4), .02); box(M, (0, 6.1, 1.35), (1.2, .06, .3), .02)
    for i in range(3): box(M, (0, 6.03, 1.22 + i * .13), (2.4, .1, .035))
    box(P, (0, -4.55, 5.05), (3.6, .9, .12), .04); cyl(M, (1.5, -6.2, .95), (1.5, -5.6, .95), .13, n=8)
    # B: lifted pickup
    B = [(-7.5, 3, 1.35, 2.35, 2.4), (-1.25, 3.05, 1.25, 2.35, 2.4), (-1.2, 3.1, 1.25, 3.62, 3.75), (2.6, 3.1, 1.25, 3.62, 3.85), (5, 3.05, 1.3, 3.5, 3.78), (7, 2.95, 1.45, 3.32, 3.55), (7.4, 2.8, 1.6, 3.1, 3.28)]
    W = [((s * 2.83, -4.36, 3), (.42, 6.3, 1.35)) for s in (-1, 1)] + [((0, -7.38, 2.98), (5.4, .3, 1.3))]
    a, P, T, G, M = car("CarB_Pickup", ("8E2323", "SmoothPlastic"), B, (-1.1, 3.05, -.8, 1.5, 2.82, 2.4, 3.65, 5.95), (-4.7, 4.75), 1.42, 1.14, "7D838C", 6, walls=W, door=())
    seams(T, 3.07, (-.7, 2.3), 1.7, 3.5, 1.4); mirrors(P, G, 2.9, 2.2, 4.05)
    box(T, (0, 7.38, 2.62), (3.6, .3, .95), .05)
    for i in range(4): box(M, (0, 7.55, 2.3 + i * .21), (3.4, .06, .07))
    lamp(a, "Head", "FFF3D6", [(s * 2.25, 7.32, 2.75) for s in (-1, 1)], (.72, .35, .72)); lamp(a, "Tail", "C81E28", [(s * 2.8, -7.52, 3.05) for s in (-1, 1)], (.36, .16, 1))
    box(M, (0, 7.75, 1.65), (5.9, .45, .5), .1); box(M, (0, -7.72, 1.6), (5.7, .4, .42), .08)
    for s in (-1, 1): tube(T, [(s * 1.5, 7.7, 1.6), (s * 1.5, 8.02, 2), (s * 1.45, 8, 3.25), (0, 8, 3.4)], .11, 6); box(T, (s * 3.2, .9, 1.25), (.5, 3.6, .14), .04)
    tube(T, [(-2.35, -1.55, 3.6), (-2.1, -1.55, 5.9), (2.1, -1.55, 5.9), (2.35, -1.55, 3.6)], .13, 6)
    lamp(a, "Head", "FFF3D6", [(x, -1.4, 6.15) for x in (-1.35, -.45, .45, 1.35)], (.55, .3, .4))
    for s in (-1, 1): box(P, (s * 2.3, -4.7, 2.72), (.95, 3.4, .85), .12)
    for i in range(6): box(T, (-2.1 + i * .84, -4.4, 2.42), (.16, 5.9, .07))
    # C: low wedge sports car with a wing
    B = [(-6.7, 2.5, 1.15, 2.5, 2.6), (-6.45, 2.85, .8, 2.72, 2.88), (-4.2, 3.05, .6, 2.78, 2.98), (-1.6, 2.9, .5, 2.45, 2.75), (1.6, 2.92, .5, 2.36, 2.62), (4.2, 3, .55, 2.3, 2.42), (6.1, 2.72, .6, 1.62, 1.76), (6.8, 2.2, .72, 1.2, 1.32)]
    a, P, T, G, M = car("CarC_Sports", ("1D3F8F", "SmoothPlastic"), B, (-4.7, 2.7, -2.3, -.1, 2.42, 1.82, 2.55, 4.05), (-4.1, 4.15), 1.15, 1.12, "D6B25A", 5, door=(-1.9,))
    seams(T, 2.93, (-1.7, 1.5), .95, 2.35, .55); mirrors(P, G, 2.65, 1.6, 2.8)
    box(T, (0, -6.2, 4), (5.7, .95, .12), .04)
    for s in (-1, 1): box(T, (s * 2.8, -6.2, 3.95), (.08, 1.15, .5), .02); strut(T, (s * 1.5, -5.9, 2.7), (s * 1.5, -6.15, 3.98), .09); cyl(M, (s * 1.1, -6.95, 1.05), (s * 1.1, -6.3, 1.05), .22, n=10); box(T, (s * 1.95, 6.35, .95), (.95, .5, .4), .05); box(T, (s * 2.95, -2.35, 1.75), (.18, 1, .7), .05)
    box(T, (0, 6.55, .62), (4.9, 1, .1), .03); box(T, (0, -6.72, 1.15), (4, .3, .5), .06)
    W2 = a.bm("Stripe", "F0F0EC", "SmoothPlastic")
    for s in (-1, 1): loft(W2, [[(s * .28, y, z + .0), (s * .72, y, z - .0), (s * .72, y, z + .05), (s * .28, y, z + .05)] for y, z in ((2.6, 2.57), (4.2, 2.37), (6.1, 1.71), (6.72, 1.33))]); box(W2, (s * .5, -1.2, 4.24), (.44, 1.9, .05))
    for s in (-1, 1): panel(a.bm("Head", "FFF3D6", "Neon"), [(s * 1.35, 6.08, 1.72), (s * 2.35, 5.85, 1.72), (s * 2.3, 5.2, 1.98), (s * 1.6, 5.45, 1.98)][::s], .05)
    lamp(a, "Tail", "FF2A30", [(0, -6.72, 2.2)], (4.4, .2, .2))
    # Rental Agreement: moving truck with a box body
    B = [(-8.5, 2.9, 1.55, 2.1, 2.15), (2.7, 2.9, 1.55, 2.1, 2.15), (2.75, 3.25, 1.2, 4, 4.2), (5.2, 3.25, 1.2, 4, 4.25), (7.7, 3.1, 1.3, 3.55, 3.9), (8.5, 2.85, 1.5, 3.15, 3.4)]
    a, P, T, G, M = car("RentalTruck", ("F2EFE6", "SmoothPlastic"), B, (2.8, 6.7, 3, 5.1, 3, 2.7, 4.05, 6.9), (-4.6, 5.7), 1.42, 1.14, "B9BEC6", 8, door=())
    seams(T, 3.22, (3.1, 5), 1.7, 3.9, 1.3); mirrors(T, G, 3.2, 5.7, 5)
    box(P, (0, -3.05, 5.85), (7.3, 11, 7), .16); C = a.bm("Orange", "E8661C", "SmoothPlastic")
    for s in (-1, 1):
        box(C, (s * 3.66, -3.05, 3.35), (.1, 10.9, 1)); box(C, (s * 3.66, -3.05, 8.75), (.1, 10.9, .35))
        for i in range(12): box(P, (s * 3.67, -8.1 + i * .92, 6.1), (.1, .12, 4.4))
        text(a.bm("Letter", "1E2B45", "SmoothPlastic"), "RENTAL", 2.5, Matrix.Translation((s * 3.76, -3.05, 6.2)) @ Matrix.Rotation(s * pi / 2, 4, 'Z') @ Matrix.Rotation(pi / 2, 4, 'X'), .05)
    box(T, (0, -8.6, 5.7), (6.6, .1, 6.2)); 
    for i in range(7): box(P, (0, -8.66, 3.05 + i * .88), (6.4, .1, .8), .03)
    box(M, (0, -8.78, 2.95), (1.2, .12, .22), .03); box(M, (0, -8.85, 1.75), (6.4, .5, .35), .06)
    lamp(a, "Tail", "C81E28", [(s * 2.7, -8.75, 2.2) for s in (-1, 1)], (.7, .2, .35)); lamp(a, "Head", "FFF3D6", [(s * 2.2, 8.42, 2.75) for s in (-1, 1)], (.95, .35, .6)); lamp(a, "Amber", "FF9A2A", [(s * 2.2, 8.42, 2.25) for s in (-1, 1)] + [(x, 2.4, 9.2) for x in (-2.6, 0, 2.6)], (.6, .3, .2))
    box(T, (0, 8.42, 2.6), (2.7, .35, 1), .05); 
    for i in range(4): box(M, (0, 8.63, 2.27 + i * .22), (2.5, .05, .07))
    box(T, (0, 8.6, 1.55), (6, .5, .5), .1); box(M, (0, 8.88, 1.55), (1.3, .05, .34), .02)
    for s in (-1, 1): box(T, (s * 3.1, 1.6, 1.75), (.5, 1.6, .7), .06)

# ------------------------------------------------------------ heavy drops (pivot = bottom centre)
def heavy():
    a = Asset("Anvil"); I = a.bm("Iron", "3C4048", "Metal"); F = a.bm("Face", "8A919B", "Metal"); D = a.bm("Dark", "17181B", "SmoothPlastic")
    r4 = lambda hx, hy, z, c=.16: [(hx - c, hy, z), (hx, hy - c, z), (hx, -hy + c, z), (hx - c, -hy, z), (-hx + c, -hy, z), (-hx, -hy + c, z), (-hx, hy - c, z), (-hx + c, hy, z)]
    loft(I, [r4(1.9, 2.3, 0), r4(1.95, 2.35, .15), r4(1.95, 2.35, .62), r4(1.75, 2.1, .85), r4(1.2, 1.45, 1.15), r4(.92, 1.15, 1.65), r4(.95, 1.2, 2.1), r4(1.15, 1.9, 2.6), r4(1.3, 2.75, 2.95), r4(1.32, 2.8, 3.9)])
    loft(F, [r4(1.34, 2.82, 3.88), r4(1.34, 2.82, 4.05), r4(1.24, 2.72, 4.13)])
    horn = []
    for i in range(8): u = i / 7; horn.append([V((1.12 * (1 - u ** 1.7) * cos(k * pi / 6) + .001, 2.7 + 3.1 * u, 3.3 + .38 * u + .62 * (1 - u ** 1.5) * sin(k * pi / 6))) for k in range(12)])
    loft(I, horn); loft(I, [r4(1.2, .5, 3.3), r4(1.2, .5, 3.95)] and [[(x, y - 3.1, z) for x, y, z in r4(1.15, .75, zz)] for zz in (3.35, 3.98)])
    box(D, (.0, -2.95, 4.0), (.45, .45, .05)); cyl(D, (.55, -2.2, 4.1), (.55, -2.2, 4.145), .16, n=10)
    for s in (-1, 1): box(D, (s * 1.96, 0, .38), (.06, 2.6, .12)); text(F, "100T", .62, Matrix.Translation((s * 1.33, 0, 3.4)) @ Matrix.Rotation(s * pi / 2, 4, 'Z') @ Matrix.Rotation(pi / 2, 4, 'X'), .04)
    a = Asset("Barbell"); a.pivot = V((0, 0, 0)); S = a.bm("Steel", "B4BAC2", "Metal"); Pl = a.bm("Plate", "26282D", "Metal"); Rd = a.bm("Red", "A8222A", "SmoothPlastic"); z = 3.3
    cyl(S, (-9.2, 0, z), (9.2, 0, z), .3, n=12, bev=.06)
    for s in (-1, 1):
        cyl(S, (s * 5.2, 0, z), (s * 9.3, 0, z), .46, n=14, bev=.08); cyl(S, (s * 5, 0, z), (s * 5.35, 0, z), .75, n=14, bev=.08); cyl(S, (s * 8.55, 0, z), (s * 8.95, 0, z), .72, n=8, bev=.08); box(S, (s * 8.75, 0, z + .85), (.28, .24, .6), .05)
        for x, r, w, bm in ((5.75, 3.3, .7, Rd), (6.6, 3.3, .7, Pl), (7.4, 2.5, .6, Pl), (8.1, 1.8, .5, Rd)):
            x0, x1 = s * (x - w / 2), s * (x + w / 2); d = V((s, 0, 0)); cc = lambda q, rr: circle((q, 0, z), d, rr, 20)
            loft(bm, [cc(x0, .4), cc(x0, .8), cc(x0 + s * .12, .85), cc(x0 + s * .12, r * .8), cc(x0, r * .86), cc(x0, r - .1), cc(x0 + s * .1, r), cc(x1 - s * .1, r), cc(x1, r - .1), cc(x1, .4)])
        for k in range(5): cyl(a.bm("Grip", "6B7078", "DiamondPlate"), (s * (1.2 + k * .62), 0, z), (s * (1.6 + k * .62), 0, z), .335, n=12)
        text(a.bm("White", "EDEBE3", "SmoothPlastic"), "500", 1.05, Matrix.Translation((s * 7.72, 0, z + 1.62)) @ Matrix.Rotation(s * pi / 2, 4, 'Z') @ Matrix.Rotation(pi / 2, 4, 'X'), .03) if False else None

# ------------------------------------------------------------ baseball gear
def baseball():
    a = Asset("Helmet")   # pivot = centre of an R6 head (1.2 wide)
    H = a.bm("Shell", "1C4FB4", "SmoothPlastic"); n = 32; m = 9; R0 = V((.70, .76, .74))
    def low(az):  # how far down the shell reaches (0 = +Y front)
        s = abs(sin(az)); f = cos(az); return math.radians(92 + 42 * max(0, s - .35) ** .8 * (1 if f < .55 else .4) + (14 if f < -.3 else 0))
    def P(az, u, k): th = low(az) * u; q = min(th, math.radians(92)); d = max(0, th - q); return V((R0.x * k * sin(q) * sin(az), R0.y * k * sin(q) * cos(az), .1 + R0.z * k * cos(q) - d * .72))
    outer = [[P(2 * pi * i / n, max(j / m, .02), 1) for i in range(n)] for j in range(m + 1)]; inner = [[P(2 * pi * i / n, max(j / m, .02), .92) for i in range(n)] for j in range(m, -1, -1)]
    loft(H, outer + inner)
    br = []
    for i in range(13):
        u = -1 + i / 6; az = u * .95; b = P(az, 1, .97); o = V((b.x * 1.02, b.y + .52 * (1 - u * u) ** .6 + .02, b.z - .1 * (1 - u * u))); br.append([b + V((0, 0, .045)), o + V((0, 0, .03)), o - V((0, 0, .02)), b - V((0, 0, .02))])
    loft(H, br); revolve(a.bm("Button", "123A8A", "SmoothPlastic"), [(.0, .90), (.075, .89), (.085, .85), (.08, .8)], 10)
    for s in (-1, 1): cyl(a.bm("Dark", "0E1B38", "SmoothPlastic"), (s * .66, 0, -.12), (s * .712, 0, -.12), .1, n=12)
    for k in range(-2, 3):   # vents, set into the shell
        th = .62; az = k * .5; q = V((R0.x * sin(th) * sin(az), R0.y * sin(th) * cos(az), .1 + R0.z * cos(th))); d = V((q.x, q.y, q.z - .1)).normalized(); cyl(a.parts["Dark"], q - d * .03, q + d * .006, .04, n=8)
    text(a.bm("Logo", "F4F1E8", "SmoothPlastic"), "R", .36, Matrix.Translation((0, .70, .37)) @ Matrix.Rotation(.36, 4, 'X') @ Matrix.Rotation(pi, 4, 'Z') @ Matrix.Rotation(pi / 2, 4, 'X'), .04, 2)
    a = Asset("Bat")      # pivot = the hands
    revolve(a.bm("Wood", "C08A4E", "Wood"), [(.075, .28), (.085, .7), (.11, 1.2), (.155, 1.75), (.2, 2.3), (.215, 2.75), (.21, 3.0), (.17, 3.1), (.1, 3.12), (.06, 3.06)], 18)
    revolve(a.bm("Knob", "A87440", "Wood"), [(.05, -.56), (.13, -.54), (.145, -.49), (.12, -.43), (.075, -.4)], 14)
    g = [(.074, -.42)]
    for i in range(12): z = -.4 + i * .06; g += [(.088, z), (.078, z + .035)]
    revolve(a.bm("Tape", "1F2023", "Fabric"), g + [(.074, .32)], 12); revolve(a.bm("Band", "7A2A22", "SmoothPlastic"), [(.2, 2.18), (.207, 2.2), (.212, 2.34), (.206, 2.36)], 18); revolve(a.parts["Band"], [(.208, 2.42), (.2165, 2.43), (.2175, 2.47), (.21, 2.48)], 18)
    a = Asset("Baseball"); r = .3
    revolve(a.bm("Leather", "F1EBDC", "SmoothPlastic"), [(r * sin(pi * i / 12), -r * cos(pi * i / 12)) for i in range(13)], 18)
    pts = []
    for i in range(48): t = 2 * pi * i / 48; k = .44; p = V((cos(t) * (1 - k) + k * cos(3 * t), sin(t) * (1 - k) - k * sin(3 * t), 2 * math.sqrt(k * (1 - k)) * sin(2 * t))); pts.append(p.normalized() * r * 1.004)
    Se = a.bm("Seam", "B8232B", "Fabric"); tube(Se, pts, .011, 3, True)
    for i in range(0, 48): p = pts[i]; d = (pts[(i + 1) % 48] - pts[i - 1]).normalized(); q = p.normalized().cross(d); tube(Se, [p * 1.004 - q * .035 + d * .012, p * 1.012, p * 1.004 + q * .035 + d * .012], .006, 3)

# ------------------------------------------------------------ small house (pivot = bottom centre of the foundation)
def house():
    a = Asset("House"); Wl = a.bm("Wall", "D8CBB0", "WoodPlanks"); Tr = a.bm("Frame", "F3EEE2", "SmoothPlastic"); Rf = a.bm("Roof", "8A3A2C", "Slate"); Fo = a.bm("Stone", "7C7A76", "Cobblestone"); Gl = a.bm("Glass", "F6C871", "Glass", .1); Do = a.bm("Door", "2F5D50", "Wood"); Br = a.bm("Brass", *BRASS); Bk = a.bm("Brick", "9A4F3C", "Brick"); Dk = a.bm("Dark", "4A3426", "Wood")
    X, Y, z0, z1, zr = 9, 7.5, 1.4, 10.4, 17      # half sizes, floor, eaves, ridge (ridge runs along X)
    R = random.Random(3); rg = lambda k, z, j: [(sx * (X + .5) * k + R.uniform(-j, j), sy * (Y + .5) * k + R.uniform(-j, j), z) for sx, sy in ((1, 1), (.35, 1.02), (-.35, 1), (-1, 1), (-1.02, 0), (-1, -1), (0, -1.02), (1, -1), (1.02, 0))]
    loft(Fo, [rg(.9, -.9, .5), rg(1, -.1, .12), rg(1, 1.2, 0), rg(.98, z0, 0)])
    loft(Wl, [[(x, sy * Y, z) for sy, z in ((1, z0 - .1), (1, z1), (0, zr - .35), (-1, z1), (-1, z0 - .1))] for x in (-X, X)])
    for i in range(9):   # clapboards
        z = z0 + .5 + i
        for s in (-1, 1): box(Wl, (0, s * (Y + .06), z), (2 * X, .16, .1)); box(Wl, (s * (X + .06), 0, z), (.16, 2 * Y, .1))
    for i in range(6): z = z1 + .5 + i; hy = Y * (zr - z) / (zr - z1); [box(Wl, (s * (X + .06), 0, z), (.16, 2 * hy - .3, .1)) for s in (-1, 1)]
    for sx in (-1, 1):
        for sy in (-1, 1): box(Tr, (sx * (X + .08), sy * (Y + .08), (z0 + z1) / 2), (.7, .7, z1 - z0 + .3), .05)
    sl = V((0, Y, z1 - zr)); ln = sl.length; ang = math.atan2(zr - z1, Y); rows = 8
    for s in (-1, 1):    # overlapping tile rows on a solid deck
        rot = Matrix.Rotation(-s * ang, 3, 'X')
        for i in range(rows):
            u = (i + .5) / rows * 1.16; c = V((0, s * Y * u, zr - (zr - z1) * u + .28)); box(Rf, c, (2 * X + 2.4, ln * 1.16 / rows + .35, .36), .05, Matrix.Rotation(-s * (ang - .07), 3, 'X'))
        for sx in (-1, 1): box(Tr, V((sx * (X + 1.05), s * Y * .58, zr - (zr - z1) * .58 - .12)), (.28, ln * 1.17, .75), .04, rot)
        box(Tr, (0, s * (Y * 1.16 + .1), z1 - (zr - z1) * .16 + .1), (2 * X + 2.3, .35, .4), .08)
    cyl(Rf, (-X - 1.25, 0, zr + .42), (X + 1.25, 0, zr + .42), .42, n=8)
    def window(c, w, h, ax, sh=True):  # ax: outward direction
        o = V(ax); t = V((-o.y, o.x, 0)); c = V(c)
        def b(bm, du, dz, dn, su, sz, sn, bv=.04): p = c + t * du + o * dn + V((0, 0, dz)); box(bm, p, (su if t.x else sn, su if t.y else sn, sz), bv)
        b(Gl, 0, 0, .1, w, h, .12, 0)
        for s in (-1, 1): b(Tr, s * (w / 2 + .15), 0, .16, .36, h + .6, .36); sh and b(Do, s * (w / 2 + .85), 0, .14, .95, h + .3, .2)
        b(Tr, 0, h / 2 + .17, .18, w + .9, .4, .42); b(Tr, 0, -h / 2 - .17, .26, w + 1, .32, .62); b(Tr, 0, 0, .17, .16, h, .2, 0); b(Tr, 0, 0, .17, w, .16, .2, 0)
    for x in (-5.6, 5.6): window((x, Y, 6), 2.6, 3.4, (0, 1, 0)); window((x, -Y, 6), 2.6, 3.4, (0, -1, 0))
    for s in (-1, 1): window((s * X, -3.4, 6), 2.4, 3.2, (s, 0, 0), False); window((s * X, 3.4, 6), 2.4, 3.2, (s, 0, 0), False); window((s * X, 0, 12.6), 1.9, 2.1, (s, 0, 0), False)
    window((0, -Y, 6), 2.2, 3, (0, -1, 0), False)
    # door, porch, steps
    box(Do, (0, Y + .14, z0 + 3.1), (3, .3, 6.2), .05)
    for dx in (-.7, .7): box(Do, (dx, Y + .32, z0 + 1.6), (1, .14, 1.9), .05); box(Do, (dx, Y + .32, z0 + 3.55), (1, .14, 1.3), .05); box(Gl, (dx, Y + .3, z0 + 5.15), (.95, .12, 1.1))
    for s in (-1, 1): box(Tr, (s * 1.75, Y + .2, z0 + 3.2), (.5, .45, 6.5), .05); cyl(Tr, (s * 2.9, Y + 3, .9), (s * 2.9, Y + 3, z0 + 7.2), .26, n=8); box(Tr, (s * 2.9, Y + 3, 1.6), (.8, .8, .5), .06)
    box(Tr, (0, Y + .22, z0 + 6.5), (4.2, .5, .5), .06); cyl(Br, (1.1, Y + .3, z0 + 2.9), (1.1, Y + .62, z0 + 2.9), .16, n=8)
    box(Fo, (0, Y + 1.9, .55), (7.2, 3.8, 1.3), .08)
    for i in range(2): box(Fo, (0, Y + 4.1 + i * .7, .3 - i * .3), (4.6, .8, .75), .06)
    loft(Rf, [[(x, Y - .2, z0 + 9.2), (x, Y + 3.8, z0 + 7.3), (x, Y + 3.8, z0 + 7.65), (x, Y - .2, z0 + 9.6)] for x in (-3.7, 3.7)]); box(Tr, (0, Y + 3.05, z0 + 7.3), (6.6, .4, .5), .05)
    lm = a.bm("Lamp", "FFD890", "Neon"); box(lm, (2.35, Y + .45, z0 + 4.9), (.35, .35, .6), .05); box(Dk, (2.35, Y + .4, z0 + 5.3), (.55, .55, .15), .04)
    box(Bk, (5.2, -3, 15.6), (2.2, 2.2, 7), .05); box(Fo, (5.2, -3, 19.2), (2.7, 2.7, .5), .08); [cyl(Dk, (5.2 + s * .5, -3, 19.4), (5.2 + s * .5, -3, 20.1), .32, .26, 8) for s in (-1, 1)]

# ------------------------------------------------------------ finish: scene objects, pivots, preview, export
def build_all():
    global ASSETS, MATS
    ASSETS.clear(); MATS.clear()
    for b in ("Reggie",):
        if b in bpy.data.scenes: 
            sc = bpy.data.scenes[b]
            for o in list(sc.objects): bpy.data.objects.remove(o)
            bpy.data.scenes.remove(sc)
    sc = bpy.data.scenes.new("Reggie"); bpy.context.window.scene = sc
    knives(); receipt(); receipt_burn(); vehicles(); heavy(); baseball(); house()
    x = 0; rep = {}; info = {}
    for nm, a in ASSETS.items():
        lo, hi = V((1e9,) * 3), V((-1e9,) * 3); tris = 0; obs = []
        for pn, bm in a.parts.items():
            bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=.0004)
            bmesh.ops.dissolve_degenerate(bm, edges=bm.edges[:], dist=.0004)
            if not nm.startswith("Receipt"): bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
            bmesh.ops.triangulate(bm, faces=bm.faces[:])
            for f in bm.faces: f.smooth = True
            for e in bm.edges: e.smooth = len(e.link_faces) == 2 and e.calc_face_angle(3) < math.radians(38)
            for v in bm.verts: lo = V(map(min, lo, v.co)); hi = V(map(max, hi, v.co))
            tris += len(bm.faces); me = bpy.data.meshes.new(nm + "__" + pn); bm.to_mesh(me); bm.free()
            hx, mt, tr = MATS[nm + "__" + pn]; ma = bpy.data.materials.get("RG_" + hx) or bpy.data.materials.new("RG_" + hx)
            c = [int(hx[i:i + 2], 16) / 255 for i in (0, 2, 4)]; ma.diffuse_color = (*[v ** 2.2 for v in c], 1); ma.metallic = .75 if mt == "Metal" else 0; ma.roughness = .35 if mt == "Metal" else .55
            me.materials.append(ma); o = bpy.data.objects.new(nm + "__" + pn, me); sc.collection.objects.link(o); obs.append(o)
        pm = bpy.data.meshes.new(nm + "__PIVOT"); t = bmesh.new(); bmesh.ops.create_cube(t, size=.02); t.to_mesh(pm); t.free(); o = bpy.data.objects.new(nm + "__PIVOT", pm); o.location = a.pivot; sc.collection.objects.link(o); obs.append(o); o.hide_render = True
        rep[nm] = {"tris": tris, "parts": len(a.parts), "size": [round(v, 2) for v in hi - lo], "lo": [round(v, 2) for v in lo]}; info[nm] = (lo, hi, obs)
    return rep, info


def export(path, step=40):
    sc = bpy.context.scene
    for o in sc.objects: o.select_set(False)
    names = list(ASSETS); keep = []
    for i, nm in enumerate(names):
        for o in sc.objects:
            if o.name.startswith(nm + "__") and "~" not in o.name: o.location = V((i % 4 * step, i // 4 * step, 0)) + (ASSETS[nm].pivot if o.name.endswith("PIVOT") else V((0, 0, 0))); o.select_set(True); keep.append(o)
    bpy.context.view_layer.objects.active = keep[0]
    bpy.ops.export_scene.fbx(filepath=path, use_selection=True, object_types={'MESH'}, global_scale=.01, apply_unit_scale=True, bake_space_transform=True, axis_forward='-Z', axis_up='Y', mesh_smooth_type='OFF', use_tspace=False, bake_anim=False, use_triangles=True)
    for o in keep: o.location = ASSETS[o.name.split("__")[0]].pivot if o.name.endswith("PIVOT") else V((0, 0, 0))
    return len(keep), {k: v for k, v in MATS.items()}
