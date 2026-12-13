# Assets/Placeholders/placeholder_creatures.py
# STATIC placeholder creatures (no rig, no animation; user 2026-12-13), original blocky low-poly designs in the
# game's R6 style, until real models exist. Generic animals only: Stag (support), Ox (charger), Owl-beast (flyer),
# Wolf (hunter). Units = studs, Blender Z up, each creature faces Blender +Y (= Roblox -Z / forward),
# origin at the feet centre. One object per creature (joined), solid colour materials.
# Run: exec(open(r"<vault>/Assets/Placeholders/placeholder_creatures.py").read())

import bpy, math, os

OUT = r"C:\Users\doosm\Downloads\obsidian claude\roblox\My Game\Assets\Placeholders"
os.makedirs(OUT, exist_ok=True)

# fresh scene in this file (read_homefile would drop the UI context the ops below need)
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
for me in list(bpy.data.meshes):
    bpy.data.meshes.remove(me)

def mat(name, rgb):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.diffuse_color = (*rgb, 1)
    if m.node_tree:
        b = m.node_tree.nodes.get("Principled BSDF")
        if b:
            b.inputs["Base Color"].default_value = (*rgb, 1)
            b.inputs["Roughness"].default_value = .8
    return m

def add(kind, loc, scale, rot=(0, 0, 0), m=None, **kw):
    if kind == "box":
        bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=[math.radians(r) for r in rot])
    elif kind == "cyl":
        bpy.ops.mesh.primitive_cylinder_add(vertices=kw.get("v", 8), radius=.5, depth=1, location=loc, rotation=[math.radians(r) for r in rot])
    elif kind == "cone":
        bpy.ops.mesh.primitive_cone_add(vertices=kw.get("v", 6), radius1=.5, radius2=kw.get("r2", 0), depth=1, location=loc, rotation=[math.radians(r) for r in rot])
    elif kind == "ball":
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=.5, location=loc, rotation=[math.radians(r) for r in rot])
    o = bpy.context.active_object
    o.scale = scale
    if m:
        o.data.materials.append(m)
    return o

def creature(name, parts, offset_x):
    bpy.ops.object.select_all(action="DESELECT")
    for p in parts:
        p.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    bpy.ops.object.join()
    ob = bpy.context.active_object
    ob.name = name
    bpy.context.scene.cursor.location = (0, 0, 0)
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
    ob.location.x = offset_x
    return ob

def mirror(fn):
    out = []
    for s in (1, -1):
        out += fn(s)
    return out

# ---------------------------------------------------------------- Stag (support), ~11 studs tall to antler tips
cream, tan, horn, dark = mat("Stag_Cream", (.86, .8, .68)), mat("Stag_Tan", (.55, .4, .27)), mat("Antler", (.93, .9, .82)), mat("Eye_Dark", (.05, .05, .06))
P = []
P.append(add("box", (0, 0, 4.2), (2.2, 4.6, 2.2), m=cream))                 # body
P.append(add("box", (0, 2.2, 5.9), (1.3, 1.3, 2.4), (-28, 0, 0), m=cream))  # neck
P.append(add("box", (0, 2.9, 7.3), (1.2, 1.9, 1.1), m=cream))               # head
P.append(add("box", (0, 3.9, 7.1), (.8, .6, .7), m=tan))                    # muzzle
P += mirror(lambda s: [add("box", (s * .62, 3.35, 7.6), (.12, .2, .22), m=dark)])  # eyes
P += mirror(lambda s: [add("cone", (s * .7, 2.4, 8.1), (.5, .35, .7), (0, s * 60, 0), m=tan)])  # ears
def antler(s):
    a = [add("cyl", (s * .45, 2.6, 8.6), (.18, .18, 1.6), (0, s * 18, 0), m=horn),
         add("cyl", (s * .95, 2.6, 9.6), (.15, .15, 1.6), (0, s * 48, 0), m=horn),
         add("cyl", (s * .7, 2.9, 9.8), (.13, .13, 1.0), (-25, s * 8, 0), m=horn),
         add("cyl", (s * 1.6, 2.6, 10.3), (.12, .12, 1.0), (0, s * 20, 0), m=horn)]
    return a
P += mirror(antler)
for (x, y) in ((.7, 1.6), (-.7, 1.6), (.7, -1.6), (-.7, -1.6)):           # legs + hooves
    P.append(add("box", (x, y, 1.6), (.55, .55, 3.2), m=cream))
    P.append(add("box", (x, y + .05, .15), (.62, .7, .3), m=tan))
P.append(add("cone", (0, -2.45, 5.0), (.6, .5, .8), (-110, 0, 0), m=cream))  # tail
stag = creature("Placeholder_Stag", P, -16)

# ---------------------------------------------------------------- Ox (charger), heavy and low, ~7 tall
hide, belly, ivory = mat("Ox_Hide", (.18, .12, .1)), mat("Ox_Belly", (.32, .23, .18)), mat("Horn_Ivory", (.9, .86, .74))
P = []
P.append(add("box", (0, 0, 3.6), (3.6, 5.6, 3.2), m=hide))                  # body
P.append(add("box", (0, 1.6, 4.4), (3.9, 2.4, 3.2), m=hide))                # shoulder hump
P.append(add("box", (0, -.2, 2.2), (3.0, 4.4, .6), m=belly))
P.append(add("box", (0, 3.6, 3.6), (2.2, 1.8, 2.0), (12, 0, 0), m=hide))    # head (low, charging)
P.append(add("box", (0, 4.6, 3.1), (1.6, .8, 1.2), m=belly))                # snout
P += mirror(lambda s: [add("box", (s * .8, 4.2, 4.0), (.14, .2, .2), m=dark)])
P += mirror(lambda s: [add("cone", (s * 1.6, 3.9, 4.5), (.45, .45, 1.6), (0, s * -80, 0), m=ivory),
                        add("cone", (s * 2.35, 4.3, 5.0), (.3, .3, 1.0), (-35, s * -20, 0), m=ivory)])
for (x, y) in ((1.1, 1.9), (-1.1, 1.9), (1.1, -1.9), (-1.1, -1.9)):
    P.append(add("box", (x, y, 1.0), (.95, .95, 2.0), m=hide))
    P.append(add("box", (x, y + .05, .12), (1.05, 1.1, .25), m=dark))
P.append(add("cyl", (0, -3.0, 3.8), (.2, .2, 1.8), (-150, 0, 0), m=hide))  # tail
ox = creature("Placeholder_Ox", P, -5)

# ---------------------------------------------------------------- Owl-beast (flyer), perched, wings spread ~13
feath, wingc, beak, talon = mat("Owl_Feather", (.55, .42, .3)), mat("Owl_Wing", (.36, .27, .2)), mat("Owl_Beak", (.85, .72, .35)), mat("Owl_Talon", (.12, .1, .09))
P = []
P.append(add("ball", (0, 0, 3.6), (3.0, 2.6, 4.0), m=feath))                # body
P.append(add("ball", (0, .3, 6.3), (2.6, 2.3, 2.2), m=feath))               # head
P += mirror(lambda s: [add("ball", (s * .62, 1.35, 6.5), (.75, .3, .75), m=beak),
                        add("ball", (s * .62, 1.48, 6.5), (.32, .2, .32), m=dark),
                        add("cone", (s * .9, .1, 7.5), (.45, .4, .8), (0, s * 25, 0), m=wingc)])  # eyes + ear tufts
P.append(add("cone", (0, 1.5, 6.0), (.4, .4, .6), (90, 0, 0), m=beak))      # beak
def wing(s):
    w = []
    for i in range(4):
        w.append(add("box", (s * (2.2 + i * 1.35), -.2, 4.8 + i * .45 - (i * i) * .12), (1.5, .3, 2.6 - i * .35), (0, s * (-12 - i * 9), 0), m=wingc))
    return w
P += mirror(wing)
P.append(add("box", (0, -1.5, 1.8), (1.4, .3, 2.2), (25, 0, 0), m=wingc))   # tail fan
P += mirror(lambda s: [add("cyl", (s * .7, .2, .9), (.3, .3, 1.4), m=talon),
                        add("box", (s * .7, .55, .12), (.7, 1.0, .22), m=talon)])
owl = creature("Placeholder_Owl", P, 6)

# ---------------------------------------------------------------- Wolf (hunter), big, ~6.5 tall at the shoulder
fur, ruff, white = mat("Wolf_Fur", (.17, .18, .21)), mat("Wolf_Ruff", (.26, .27, .31)), mat("Wolf_White", (.85, .86, .88))
P = []
P.append(add("box", (0, 0, 4.0), (2.6, 6.0, 2.6), m=fur))                   # body
P.append(add("box", (0, 2.2, 4.8), (3.2, 2.4, 3.2), m=ruff))                # chest ruff
P.append(add("box", (0, 3.8, 5.4), (2.0, 2.0, 1.9), m=fur))                 # head
P.append(add("box", (0, 5.1, 5.0), (1.1, 1.6, .9), m=white))                # muzzle
P.append(add("box", (0, 5.85, 5.2), (.45, .3, .35), m=dark))                # nose
P += mirror(lambda s: [add("box", (s * .6, 4.75, 5.8), (.25, .15, .2), m=mat("Wolf_Eye", (.85, .7, .25))),
                        add("cone", (s * .65, 3.5, 6.75), (.6, .45, 1.0), m=fur)])
for (x, y, z) in ((.85, 2.2, 1.6), (-.85, 2.2, 1.6), (.85, -2.3, 1.6), (-.85, -2.3, 1.6)):
    P.append(add("box", (x, y, z), (.75, .75, 3.2), m=fur))
    P.append(add("box", (x, y + .15, .15), (.85, 1.0, .3), m=white))
P.append(add("box", (0, -3.9, 4.3), (.8, 2.8, .8), (-25, 0, 0), m=fur))     # tail
P.append(add("box", (0, -5.1, 3.7), (.6, .9, .6), (-25, 0, 0), m=white))
wolf = creature("Placeholder_Wolf", P, 16)

# ---------------------------------------------------------------- export + report
tris = {}
for ob in (stag, ox, owl, wolf):
    tris[ob.name] = sum(len(p.vertices) - 2 for p in ob.data.polygons)
    bpy.ops.object.select_all(action="DESELECT")
    ob.select_set(True)
    loc = ob.location.copy()
    ob.location = (0, 0, 0)
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, ob.name + ".fbx"), use_selection=True, object_types={"MESH"},
                             apply_unit_scale=True, mesh_smooth_type="FACE", add_leaf_bones=False, bake_anim=False)
    ob.location = loc
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "Placeholders.blend"))
print(tris)
