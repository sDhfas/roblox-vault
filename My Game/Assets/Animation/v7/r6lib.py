# r6lib.py -- the R6 animation library (v7, 2026-12-22). Blender is where the animation LIVES, not where it is dumped:
#   * a control rig (hips, 2 fists, 2 feet, head). Each control has its OWN sparse keys on its OWN frames, as real Bezier curves
#     that can be opened in the Graph Editor and changed by hand. Save the .blend, run export7.py, the game has it.
#   * fists and feet are POINTS in space (arms and legs aim at them and slide in the joint, R6 has no elbow or knee), so the path of a
#     fist is a curve you can see and a planted foot stays planted whatever the body does.
#   * the original R6 rig (J_root, J_neck, J_rarm, J_larm, J_rleg, J_lleg + M_ meshes) is not changed: it hangs on the controls by constraints.
# Units: studs, 60 fps, Blender axes: x = right, y = forward (the enemy), z = up, floor = 0. Works in Blender 5.x and in `pip install bpy`.
import bpy, math
from mathutils import Matrix, Vector, Euler
FPS = 60
FIST, SOLE = 1.42, 2.0                      # shoulder -> fist, hip -> sole
ARM_IN, ARM_OUT, LEG_OUT = .80, .56, .14     # how far an arm may slide in (= the elbow goes back behind the body) / out, a leg out
CTRL = {"hips": "C_hips", "handR": "C_handR", "handL": "C_handL", "footR": "C_footR", "footL": "C_footL", "head": "C_head"}
ORDER = {"hips": "YZX", "head": "YXZ"}       # hips: tilt, turn, then lean towards the enemy | head: tilt, nod, then look round
rad, deg = math.radians, math.degrees
# ------------------------------------------------------------------ rig
def _link(sc, name, data=None, parent=None, loc=(0, 0, 0), show=None, size=.3):
    o = bpy.data.objects.new(name, data); sc.collection.objects.link(o); o.parent = parent; o.location = loc
    if data is None: o.empty_display_type = show or 'PLAIN_AXES'; o.empty_display_size = size; o.hide_viewport = show is None
    return o
def _mat(name, col, em=0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.diffuse_color = (*col, 1)
    try: m.use_nodes = True
    except Exception: pass
    b = m.node_tree.nodes.get("Principled BSDF"); b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = .75
    if em: b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = em
    return m
def _box(sc, name, parent, size, loc, mat, bevel=.05):
    v = [(x * size[0] / 2, y * size[1] / 2, z * size[2] / 2) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); me.materials.append(mat); me.update()
    o = _link(sc, name, me, parent, loc)
    if bevel: b = o.modifiers.new("Bevel", 'BEVEL'); b.width = bevel; b.segments = 2
    return o
def _skin(gray=False):
    """the picture of rig_skin.py, packed into the .blend. gray = the opponent. The lettered skin is packed too (image "R6_letters")"""
    import rig_skin, os, tempfile, cv2
    n = "R6_foe" if gray else "R6_skin"; m = bpy.data.materials.get(n)
    if m: return m
    def img(name, A): p = os.path.join(tempfile.gettempdir(), name + ".png"); cv2.imwrite(p, A[:, :, ::-1]); im = bpy.data.images.load(p); im.name = name; im.pack(); im.use_fake_user = True; return im
    if gray: im = img("R6_foe", rig_skin.foe())
    else: im = {k: img("R6_" + k, rig_skin.atlas(k)) for k in ("default", "letters")}[rig_skin.LOOK]
    m = _mat(n, (.35, .38, .45) if gray else (.62, .62, .63)); nt = m.node_tree; t = nt.nodes.new("ShaderNodeTexImage"); t.name = "Skin"; t.image = im
    nt.links.new(t.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"]); return m
def skin(look="default"):
    """switch the fighter between "default" and "letters" in an open file"""
    bpy.data.materials["R6_skin"].node_tree.nodes["Skin"].image = bpy.data.images["R6_" + look]
def _limb(sc, name, parent, size, loc, part, mat):
    """a rounded box with one picture cell per side"""
    from rig_skin import cell_uv
    X, Y, Z = (q / 2 for q in size); V = [(x * X, y * Y, z * Z) for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)]     # 0..3 bottom, 4..7 top; +y = front
    # corner order: lower left, lower right, upper right, upper left as you look AT that side
    Q = {"F": (3, 2, 6, 7), "B": (0, 1, 5, 4), "R": (1, 3, 7, 5), "L": (2, 0, 4, 6), "U": (4, 5, 7, 6), "D": (2, 3, 1, 0)}
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], list(Q.values())); uv = me.uv_layers.new(name="UV")
    for p, f in zip(me.polygons, Q):
        u0, v0, u1, v1 = cell_uv(part, f)
        for li, c in zip(p.loop_indices, ((u0, v0), (u1, v0), (u1, v1), (u0, v1))): uv.data[li].uv = c
    me.materials.append(mat); me.update(); me.validate(); o = _link(sc, name, me, parent, loc)
    b = o.modifiers.new("Bevel", 'BEVEL'); b.width = .055; b.segments = 3; b.limit_method = 'ANGLE'
    for p in me.polygons: p.use_smooth = True
    try: b.harden_normals = True
    except Exception: pass
    return o
HEAD = [(0, 0), (.40, 0), (.52, .035), (.59, .11), (.61, .22), (.61, 1.0), (.59, 1.11), (.52, 1.185), (.40, 1.22), (0, 1.22)]     # the Roblox head: (radius, height)
def _head(sc, name, parent, mat, n=32):
    from rig_skin import cell_uv
    V = [(0, 0, HEAD[0][1])]; F = []
    for r, z in HEAD[1:-1]: V += [(r * math.sin(2 * math.pi * i / n), r * math.cos(2 * math.pi * i / n), z) for i in range(n)]
    V.append((0, 0, HEAD[-1][1])); k = len(HEAD) - 2; I = lambda a, i: 1 + a * n + i % n
    for i in range(n): F.append((0, I(0, i), I(0, i + 1))); F.append((len(V) - 1, I(k - 1, i + 1), I(k - 1, i)))
    for a in range(k - 1):
        for i in range(n): F.append((I(a, i), I(a + 1, i), I(a + 1, i + 1), I(a, i + 1)))
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.materials.append(mat); uv = me.uv_layers.new(name="UV"); fu, su = cell_uv("head", "F"), cell_uv("head", "S")
    for p in me.polygons:
        p.use_smooth = True; front = p.center.y > .05; c = fu if front else su
        for li, vi in zip(p.loop_indices, p.vertices): v = V[vi]; uv.data[li].uv = (c[0] + (c[2] - c[0]) * (.5 - v[0] / 1.24), c[1] + (c[3] - c[1]) * min(1, max(0, v[2] / 1.22)))
    me.update(); o = _link(sc, name, me, parent); return o
def build(name="R6", dummy=3.7):
    """new empty file with the rig, floor, light, camera and (optionally) an opponent standing `dummy` studs in front"""
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.name = name; sc.render.fps = FPS; sc.sync_mode = 'NONE'
    skin = _skin()
    hrp = _link(sc, "HRP"); c = {}
    for k, n in CTRL.items():
        o = c[k] = _link(sc, n, None, hrp, show={"hips": 'CUBE', "head": 'CONE'}.get(k, 'SPHERE'), size={"hips": .75, "head": .5}.get(k, .32)); o.rotation_mode = ORDER.get(k, 'XYZ'); o.show_in_front = True
        o.lock_scale = (True,) * 3
        if k.startswith("hand"): o.lock_rotation = (True, True, False)
        if k == "head": o.lock_location = (True,) * 3
    J = {}; J["root"] = _link(sc, "J_root", None, hrp); J["root"].constraints.new('COPY_TRANSFORMS').target = c["hips"]
    J["neck"] = _link(sc, "J_neck", None, J["root"], (0, 0, 1)); r = J["neck"].constraints.new('COPY_ROTATION'); r.target = c["head"]
    _limb(sc, "M_root", J["root"], (2, 1, 2), (0, 0, 0), "torso", skin); _head(sc, "M_neck", J["neck"], skin)
    for s, S in ((1, "R"), (-1, "L")):
        l = S.lower()
        # arm: built from the fist back to the shoulder
        sh = _link(sc, "S_" + S, None, J["root"], (1.5 * s, 0, .5)); a = J[l + "arm"] = _link(sc, "J_%sarm" % l, None, J["root"])
        q = a.constraints.new('COPY_LOCATION'); q.target = c["hand" + S]
        for md, d in (('LIMITDIST_OUTSIDE', FIST - ARM_IN), ('LIMITDIST_INSIDE', FIST + ARM_OUT)): q = a.constraints.new('LIMIT_DISTANCE'); q.target = sh; q.limit_mode = md; q.distance = d
        q = a.constraints.new('COPY_ROTATION'); q.name = "Twist"; q.target = c["hand" + S]; q.use_x = q.use_y = False; q.target_space = q.owner_space = 'LOCAL'          # Z rotation of the hand control = twist of the arm
        q = a.constraints.new('DAMPED_TRACK'); q.target = sh; q.track_axis = 'TRACK_Z'
        _limb(sc, "M_%sarm" % l, a, (1, 1, 2), (0, 0, .92), "limb", skin)
        # leg: built from the sole up to the hip, its lowest corner on the floor
        hp = _link(sc, "H_" + S, None, J["root"], (.5 * s, 0, -1)); f = _link(sc, "F_" + S, None, c["foot" + S])
        dr = f.driver_add("location", 2).driver; dr.type = 'SCRIPTED'
        for v, ob, tt in (("hx", hp, 'LOC_X'), ("hy", hp, 'LOC_Y'), ("hz", hp, 'LOC_Z'), ("fx", c["foot" + S], 'LOC_X'), ("fy", c["foot" + S], 'LOC_Y'), ("fz", c["foot" + S], 'LOC_Z'), ("w", c["foot" + S], 'ROT_Z')):
            V = dr.variables.new(); V.name = v; V.type = 'TRANSFORMS'; V.targets[0].id = ob; V.targets[0].transform_type = tt; V.targets[0].transform_space = 'WORLD_SPACE'
        # (only words from Blender's safe list: it runs without "Allow Python scripts")
        dr.expression = "max(0,1-fz*1.6)*.5*(fabs((hx-fx)*cos(w)+(hy-fy)*sin(w))+fabs((hy-fy)*cos(w)-(hx-fx)*sin(w)))/max(1,sqrt((hx-fx)*(hx-fx)+(hy-fy)*(hy-fy)+(hz-fz-.2)*(hz-fz-.2)))"
        g = J[l + "leg"] = _link(sc, "J_%sleg" % l, None, f); q = g.constraints.new('LIMIT_DISTANCE'); q.target = hp; q.limit_mode = 'LIMITDIST_INSIDE'; q.distance = SOLE + LEG_OUT
        q = g.constraints.new('DAMPED_TRACK'); q.target = hp; q.track_axis = 'TRACK_Z'
        _limb(sc, "M_%sleg" % l, g, (1, 1, 2), (0, 0, 1), "limb", skin)
    fl = _mat("R6_floor", (.42, .44, .48)); li = _mat("R6_line", (.30, .32, .36))
    _box(sc, "Floor", None, (60, 60, .1), (0, 0, -.052), fl, 0)
    for i in range(-6, 7): _box(sc, "gx%d" % i, None, (.03, 24, .01), (i * 2, 0, 0), li, 0); _box(sc, "gy%d" % i, None, (24, .03, .01), (0, i * 2, 0), li, 0)
    if dummy:
        g = _skin(True); d = _link(sc, "Dummy", None, None, (0, dummy, 0)); d.rotation_euler = (0, 0, math.pi); hd = _link(sc, "Dummy_neck", None, d, (0, 0, 4))
        _limb(sc, "D_root", d, (2, 1, 2), (0, 0, 3), "torso", g); _head(sc, "D_neck", hd, g)
        for n, l in (("rarm", (1.5, 0, 3)), ("larm", (-1.5, 0, 3)), ("rleg", (.5, 0, 1)), ("lleg", (-.5, 0, 1))): _limb(sc, "D_" + n, d, (1, 1, 2), l, "limb", g)
    sun = bpy.data.lights.new("Sun", 'SUN'); sun.energy = 3.2; sun.angle = .1; o = _link(sc, "Sun", sun); o.rotation_euler = (rad(48), rad(-12), rad(-38))
    fill = bpy.data.lights.new("Fill", 'SUN'); fill.energy = 1.5; fill.angle = .6; fill.use_shadow = False; o = _link(sc, "Fill", fill); o.rotation_euler = (rad(56), 0, rad(142))
    cam = bpy.data.cameras.new("Cam"); o = _link(sc, "Cam", cam, loc=(-7, 6, 4.5)); sc.camera = o; w = bpy.data.worlds.new("W"); sc.world = w
    try: w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.62, .70, .82, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .55
    except Exception: w.color = (.62, .70, .82)
    return sc
# ------------------------------------------------------------------ curves
def curves(act):
    for l in act.layers:
        for s in l.strips:
            for cb in s.channelbags:
                for fc in cb.fcurves: yield cb, fc
class Take:
    """one clip = one Action with a slot per control. Keys are (frame, value, how):
       auto  eased, never swings past a key by itself
       load  the last frame of a wind-up: comes to rest, then leaves SLOWLY and speeds up
       hit   contact: arrives at full speed (no easing in), then keeps drifting towards the next key
       hold  rest on both sides        go  passes through fast (vector)
       drive between load and hit: the speed climbs steadily from the load, through this key, to the contact"""
    def __init__(self, name, end, loop=False):
        self.name, self.end, self.loop = name, end, loop; self.marks = {}; self.air = {}; self.act = bpy.data.actions.new(name); self.act.use_fake_user = True
        for k, n in CTRL.items():
            o = bpy.data.objects[n]; ad = o.animation_data_create(); ad.action = self.act; ad.action_slot = self.act.slots.new('OBJECT', n)
        bpy.context.scene.frame_start, bpy.context.scene.frame_end = 0, end
    def fc(self, ctrl, path, i): return self.act.fcurve_ensure_for_datablock(bpy.data.objects[CTRL[ctrl]], path, index=i)
    def put(self, ctrl, path, i, keys):
        """keys = [(frame, value, how)] on one single curve"""
        c = self.fc(ctrl, path, i); keys = sorted(keys); c.keyframe_points.clear(); c.keyframe_points.add(len(keys)); K = c.keyframe_points; n = len(keys)
        for k, (f, v, h) in zip(K, keys): k.co = (f, v); k.interpolation = 'BEZIER'; k.handle_left_type = k.handle_right_type = 'AUTO_CLAMPED'
        if self.loop and not c.modifiers: c.modifiers.new('CYCLES')
        c.update()
        for j, (f, v, h) in enumerate(keys):
            k = K[j]; dl, vl = (f - keys[j-1][0], v - keys[j-1][1]) if j else (1, 0); dr, vr = (keys[j+1][0] - f, keys[j+1][1] - v) if j < n - 1 else (1, 0)
            hp = keys[j-1][2] if j else ""; hn = keys[j+1][2] if j < n - 1 else ""
            def drive(i):          # speed at a "drive" key: twice the average so far = steady acceleration since the load; 0 where the direction turns round
                a, b = (keys[i][1] - keys[i-1][1]) / (keys[i][0] - keys[i-1][0]), (keys[i+1][1] - keys[i][1]) / (keys[i+1][0] - keys[i][0]); return 0 if a * b <= 0 else math.copysign(min(2 * abs(a), 1.5 * abs(b)), a)
            if h == "auto": continue
            if h == "drive":
                w = drive(j); k.handle_left_type = k.handle_right_type = 'FREE'; k.handle_left = (f - dl / 3, v - w * dl / 3); k.handle_right = (f + dr / 3, v + w * dr / 3); continue
            k.handle_left_type = k.handle_right_type = 'FREE'
            L, Rr = {"hold": ((.42, 0), (.42, 0)), "load": ((.40, 0), (.62, .04)), "hit": ((.30, .52), (.30, .62)), "go": ((.33, .36), (.33, .36))}[h]
            if h == "load" and hn == "drive": Rr = (.36, 0)
            k.handle_left = (f - L[0] * dl, v - L[1] * vl); k.handle_right = (f + Rr[0] * dr, v + Rr[1] * vr)
            if h == "hit" and hp == "drive": k.handle_left = (f - dl / 3, v - (2 * vl / dl - drive(j - 1)) * dl / 3)          # keeps accelerating up to the contact
        c.update(); return c
    def track(self, ctrl, path, keys, lead=(0, 0, 0), conv=None):
        """keys = [(frame, (x, y, z)[, how])]; lead = how many frames each axis runs early (-) or late (+) between first and last key"""
        for i in range(3):
            L = []
            for q in keys:
                f, v = q[0], (conv(q[1]) if conv else q[1]); f2 = f if f in (0, self.end) else min(self.end - 1, max(1, f + lead[i])); L.append((f2, v[i], q[2] if len(q) > 2 else "auto"))
            self.put(ctrl, path, i, L)
    # ---- body: author in this order, later parts look at the earlier ones
    def foot(self, S, keys):
        """(frame, (right, forward, lift, yaw)[, how]) or, for a leg in the air, (frame, ("dir", forward, right, up, length, yaw)[, how]) seen from
           the hip (length 2 = straight leg). Call it before chest / hips; if there are "dir" keys call it once more after them."""
        out = []; self.air[S] = {k[0] for k in keys if k[1][0] == "dir"}
        for k in keys:
            if k[1][0] == "dir":
                if not self.fc("hips", "location", 2).keyframe_points: continue
                v = k[1]; h = self.Pos(k[0]) + self.Rot(k[0]) @ Vector((.5 if S == "R" else -.5, 0, -1)) + Vector((v[2], v[1], v[3])).normalized() * v[4]; k = (k[0], (*h, v[5]), *k[2:])
            out.append(k)
        keys = out
        self.track("foot" + S, "location", [(k[0], k[1][:3], *k[2:]) for k in keys]); self.put("foot" + S, "rotation_euler", 2, [(k[0], rad(k[1][3]), k[2] if len(k) > 2 else "auto") for k in keys])
    def chest(self, keys, lead=(0, 0, 0)):
        """(frame, (lean towards the enemy, turn left, tilt right)[, how]) degrees; lead per axis"""
        self.track("hips", "rotation_euler", keys, (lead[0], lead[2], lead[1]), lambda v: (rad(-v[0]), rad(v[2]), rad(v[1])))
    def head(self, keys): self.track("head", "rotation_euler", keys, conv=lambda v: (rad(-v[0]), rad(v[2]), rad(v[1])))
    def ev(self, ctrl, path, f): return [c.evaluate(f) if c else 0 for c in (self.fc(ctrl, path, i) for i in range(3))]
    def Rot(self, f): e = self.ev("hips", "rotation_euler", f); return Euler(e, 'YZX').to_matrix()
    def Pos(self, f): return Vector(self.ev("hips", "location", f))
    def hips(self, keys, lead=(0, 0, 0)):
        """(frame, (right, forward, crouch)[, how]): the height comes from the planted legs minus the crouch. ("abs", z) as crouch = height given"""
        out = []
        for k in keys:
            f, (x, y, c) = k[0], k[1]; R = self.Rot(f); z = 9
            if isinstance(c, tuple): z = c[1]
            else:
                for s, S in ((1, "R"), (-1, "L")):
                    ft = self.ev("foot" + S, "location", f)
                    if ft[2] > .3 or f in self.air.get(S, ()): continue
                    h = R @ Vector((.5 * s, 0, -1)); d2 = (h.x + x - ft[0]) ** 2 + (h.y + y - ft[1]) ** 2; z = min(z, ft[2] + math.sqrt(max(.5, (SOLE + .03) ** 2 - d2)) - h.z)
                z -= c
            out.append((f, (x, y, z), *k[2:]))
        self.track("hips", "location", out, lead)
    def shoulder(self, S, f): return self.Pos(f) + self.Rot(f) @ Vector((1.5 if S == "R" else -1.5, 0, .5))
    def hand(self, S, keys):
        """(frame, (forward, right, up, slide)[, how[, "body"]]): direction of the arm seen from the shoulder, in the room or carried by the chest,
           or (frame, ("at", right, forward, up)[, how]): the fist on a point
           or (frame, ("line", part)[, how]): on the straight line between the keys before and after it. THAT IS A PUNCH: cocked back with the arm
           already pointing at the target, "line" .3 with "drive", contact. An arm that turns round to the front is a slap (user, 2026-12-22)"""
        out = []
        for k in keys:
            f, v = k[0], k[1]; how = k[2] if len(k) > 2 else "auto"
            if v[0] == "line": out.append((f, v[1], how)); continue
            if v[0] == "at": P = Vector(v[1:])
            else:
                d = Vector((v[1], v[0], v[2])).normalized()
                if len(k) > 3: d = self.Rot(f) @ d
                P = self.shoulder(S, f) + d * (FIST + v[3])
            out.append((f, P, how))
        for i, (f, P, how) in enumerate(out):
            if isinstance(P, float): out[i] = (f, out[i-1][1].lerp(out[i+1][1], P), how)
        self.track("hand" + S, "location", out)
    def rolls(self, S, f0=0, f1=None):
        """degrees per frame the arm spins round its own length (the block turns although the hand does not go anywhere)"""
        sc = bpy.context.scene; o = bpy.data.objects["J_%sarm" % S.lower()]; out = []; p = None
        for f in range(f0, (self.end if f1 is None else f1) + 1):
            sc.frame_set(f); q = o.matrix_world.to_3x3().normalized()
            if p is not None:
                a, b = p @ Vector((0, 0, 1)), q @ Vector((0, 0, 1)); m = a.rotation_difference(b).to_matrix() @ p; x, y = m @ Vector((1, 0, 0)), q @ Vector((1, 0, 0)); out.append(deg(math.atan2(b.dot(x.cross(y)), x.dot(y))))
            p = q
        return out
    def twist(self, S, keys):
        """[(frame, degrees[, how])]: turn of the arm round its own length"""
        self.put("hand" + S, "rotation_euler", 2, [(k[0], rad(k[1]), k[2] if len(k) > 2 else "auto") for k in keys])
    def untwist(self, S, f0, f1, back):
        """cancels the spin between f0 and f1 and lets it out slowly until `back`"""
        r = self.rolls(S, f0, f1); acc, K = 0, [(f0, 0)]
        for i, x in enumerate(r):
            acc -= x
            if (i + 1) % 2 == 0 or i == len(r) - 1: K.append((f0 + i + 1, acc))
        self.twist(S, K + [(back, 0)]); return K
    def mark(self, **kw):
        for n, f in kw.items(): self.marks[n] = f; bpy.context.scene.timeline_markers.new(n, frame=f)
def save(path, take, cuts, hits, exits, limbs):
    """the .blend is the original from now on: the clip's hit frames travel with it as scene properties"""
    import os; sc = bpy.context.scene; sc["clip"], sc["cuts"], sc["hits"], sc["exits"], sc["limbs"] = take.name, list(cuts), list(hits), list(exits), ",".join(limbs)
    t = bpy.data.texts.get("READ ME") or bpy.data.texts.new("READ ME"); t.clear(); t.write("""R6 clip, 60 fps. Move the CONTROLS, not the body:
  C_hips    place, lean, turn and tilt of the body
  C_handR / C_handL   where the fist is (the arm aims at it and slides in the shoulder), Z rotation = twist of the arm
  C_footR / C_footL   where the foot stands, Z rotation = where it points
  C_head    where he looks
Skin: Shading tab, material R6_skin, image "R6_default" (plain) or "R6_letters" (FRONT / R / L on the sides).
Every control has its own keys: select one, open the Graph Editor, change the curve. Hits are marked on the timeline.
Keep hit frames where the markers are (damage lands there). Save, then run export7.py: it reads this file.
""")
    bpy.context.scene.frame_set(0); bpy.context.preferences.filepaths.save_version = 0; os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(path), compress=True)
def load(path):
    """-> name, rows, info of a saved clip"""
    bpy.ops.wm.open_mainfile(filepath=path); sc = bpy.context.scene
    return sc["clip"], rows(), dict(cuts=list(sc["cuts"]), hits=list(sc["hits"]), exits=list(sc["exits"]), limbs=sc["limbs"].split(","))
# ------------------------------------------------------------------ read the rig back (this is what the game gets)
G = Matrix(((1, 0, 0), (0, 0, 1), (0, -1, 0)))         # blender vector -> roblox vector (x, z, -y)
def _eul(M): e = M.to_euler('ZYX'); return [deg(e.x), deg(e.y), deg(e.z)]
def rows(end=None, start=0):
    """one row per frame, the format of CombatClips / fight_core.parts()"""
    sc = bpy.context.scene; end = sc.frame_end if end is None else end; out = []
    ob = {k: bpy.data.objects["J_" + k] for k in ("root", "neck", "rarm", "larm", "rleg", "lleg")}
    for f in range(start, end + 1):
        sc.frame_set(f); W = {k: o.matrix_world.copy() for k, o in ob.items()}; M = {k: G @ w.to_3x3().normalized() @ G.transposed() for k, w in W.items()}; Rr = M["root"]; RT = Rr.transposed()
        P = G @ W["root"].translation - Vector((0, 3, 0)); row = _eul(Rr) + list(P) + _eul(RT @ M["neck"]); ps = []
        for k, s in (("rarm", 1), ("larm", -1)):
            row += _eul(RT @ M[k]); ctr = G @ (W[k] @ Vector((0, 0, .92))) - Vector((0, 3, 0)); ps += list(RT @ (ctr - P - M[k] @ Vector((.5 * s, -.5, 0))) - Vector((s, .5, 0)))
        for k, s in (("rleg", 1), ("lleg", -1)):
            row += _eul(M[k]); ctr = G @ (W[k] @ Vector((0, 0, 1))) - Vector((0, 3, 0)); ps += list(RT @ (ctr - P - M[k] @ Vector((-.5 * s, -1, 0))) - Vector((s, -1, 0)))
        out.append(row + ps)
    return out
def stats(act):
    n = 0; lin = 0; fr = {}
    for cb, fc in curves(act):
        for k in fc.keyframe_points: n += 1; lin += k.interpolation != 'BEZIER'; fr.setdefault(cb.slot.name_display if cb.slot else "?", set()).add(round(k.co[0]))
    return dict(keys=n, not_bezier=lin, frames={k: sorted(v) for k, v in fr.items()})
