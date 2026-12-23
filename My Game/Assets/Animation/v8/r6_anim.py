
# r6_anim.py -- R6 animation rig + authoring + bake helpers (Blender). Rule 14: always animate with Blender.
# Roblox space (x right, y up, z back) is mapped into Blender with B(x,y,z) = (x, -z, y).
# Joint pivots match Roblox R6 Motor6Ds exactly, rotations are in PARENT space (same convention as RigAnimator):
#   X+ = limb forward / torso tips back, Y+ = turn left, Z+ = right arm out (left arm out is negative).
#   Legs are authored relative to the UPRIGHT body (like RigAnimator); converted to torso-local on the rig.
import bpy, math, os
from mathutils import Matrix, Vector, Quaternion, Euler
P = Matrix(((1,0,0),(0,0,-1),(0,1,0)))      # roblox vector -> blender vector
PI = P.transposed()
def B(x,y,z): return Vector((x,-z,y))
def R(xd,yd,zd):  # roblox CFrame.Angles(x,y,z) = Rx*Ry*Rz  (degrees)
    return Matrix.Rotation(math.radians(xd),3,'X') @ Matrix.Rotation(math.radians(yd),3,'Y') @ Matrix.Rotation(math.radians(zd),3,'Z')
def toB(Mr): return P @ Mr @ PI
def toR(Mb): return PI @ Mb @ P
JOINTS = {  # name: (parent, pivot pos in parent (roblox), part offset from pivot (roblox), part size (roblox), color)
 "root": ("HRP", (0,0,0), (0,0,0), (2,2,1), (0.15,0.35,0.85)),
 "neck": ("root", (0,1,0), (0,0.5,0), (1.25,1.2,1.2), (1.0,0.85,0.7)),
 "rarm": ("root", (1,0.5,0), (0.5,-0.5,0), (1,2,1), (0.9,0.25,0.25)),
 "larm": ("root", (-1,0.5,0), (-0.5,-0.5,0), (1,2,1), (0.25,0.8,0.35)),
 "rleg": ("root", (1,-1,0), (-0.5,-1,0), (1,2,1), (0.95,0.8,0.2)),
 "lleg": ("root", (-1,-1,0), (0.5,-1,0), (1,2,1), (0.6,0.35,0.9)),
}
ORDER = ["root","neck","rarm","larm","rleg","lleg"]
def mat(name,col):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes=True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(*col,1); return m
def build(scene_name="R6Anim"):
    sc=bpy.data.scenes.get(scene_name) or bpy.data.scenes.new(scene_name)
    bpy.context.window.scene=sc
    for o in list(sc.collection.all_objects): bpy.data.objects.remove(o)
    sc.render.fps=30
    hrp=bpy.data.objects.new("HRP",None); sc.collection.objects.link(hrp); hrp.location=B(0,3,0)
    objs={"HRP":hrp}
    for n in ORDER:
        par,piv,off,size,col=JOINTS[n]
        e=bpy.data.objects.new("J_"+n,None); sc.collection.objects.link(e)
        e.parent=objs[par]; e.location=B(*piv); e.rotation_mode='QUATERNION'; e.empty_display_size=0.3
        objs[n]=e
        bpy.ops.mesh.primitive_cube_add(size=1)
        c=bpy.context.active_object; c.name="M_"+n
        if c.name not in sc.collection.objects: 
            for col_ in c.users_collection: col_.objects.unlink(c)
            sc.collection.objects.link(c)
        c.scale=(size[0],size[2],size[1]); c.parent=e; c.location=B(*off)
        c.data.materials.clear(); c.data.materials.append(mat("R6_"+n,col))
    # floor + light + camera
    bpy.ops.mesh.primitive_plane_add(size=40); fl=bpy.context.active_object; fl.name="Floor"
    fl.data.materials.clear(); fl.data.materials.append(mat("R6_floor",(0.45,0.47,0.52)))
    sun=bpy.data.lights.new("Sun","SUN"); sun.energy=3; so=bpy.data.objects.new("Sun",sun); sc.collection.objects.link(so); so.rotation_euler=(math.radians(50),0,math.radians(30))
    cd=bpy.data.cameras.new("Cam"); co=bpy.data.objects.new("Cam",cd); sc.collection.objects.link(co); sc.camera=co; cd.lens=40
    w=bpy.data.worlds.get("R6World") or bpy.data.worlds.new("R6World"); w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(0.55,0.7,0.95,1); sc.world=w
    sc.render.engine='BLENDER_EEVEE' if 'BLENDER_EEVEE' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE_NEXT'
    sc.render.resolution_x=480; sc.render.resolution_y=400
    return objs
def J(n): return bpy.data.objects["J_"+n]
LASTQ={}
def clear_anim():
    LASTQ.clear()
    for n in ORDER:
        o=J(n); o.animation_data_clear()
EASE={"snap":('EXPO','EASE_OUT'),"drift":('SINE','EASE_OUT'),"bounce":('BACK','EASE_OUT'),"smooth":('SINE','EASE_IN_OUT'),"in":('QUAD','EASE_IN'),"out":('QUAD','EASE_OUT'),"lin":('LINEAR','AUTO')}
def key(frame, pose, ease="smooth"):
    """pose: {joint: (x,y,z) or (x,y,z,(px,py,pz))} in roblox parent-space degrees; legs upright-relative."""
    rr=pose.get("root",(0,0,0)); Rroot=R(*rr[:3])
    for n in ORDER:
        v=pose.get(n,(0,0,0))
        M=R(*v[:3])
        if n in ("rleg","lleg"): M=Rroot.transposed() @ M
        q=toB(M).to_quaternion()
        if n in LASTQ and LASTQ[n].dot(q)<0: q.negate()   # stay in the same hemisphere -> shortest path (no flips)
        LASTQ[n]=q.copy()
        o=J(n); o.rotation_quaternion=q
        o.keyframe_insert("rotation_quaternion",frame=frame)
        if n=="root":
            p=v[3] if len(v)>3 else (0,0,0)
            o.location=B(*p); o.keyframe_insert("location",frame=frame)
    # set easing for the segment AFTER this key
    for n in ORDER:
        ad=J(n).animation_data
        if not ad or not ad.action: continue
        for fc in iter_fcurves(ad.action):
            for kp in fc.keyframe_points:
                if abs(kp.co[0]-frame)<0.01:
                    kp.interpolation, mode = EASE[ease][0], EASE[ease][1]
                    if mode!='AUTO': kp.easing=mode
def iter_fcurves(action):
    if hasattr(action,"fcurves") and len(getattr(action,"fcurves",[]))>0:
        for fc in action.fcurves: yield fc
        return
    # Blender 5 layered actions
    for layer in getattr(action,"layers",[]):
        for strip in layer.strips:
            for cb in strip.channelbags:
                for fc in cb.fcurves: yield fc
def sample(frame):
    bpy.context.scene.frame_set(frame)
    out={}
    Rroot=toR(J("root").matrix_basis.to_3x3())
    for n in ORDER:
        Mr=toR(J(n).matrix_basis.to_3x3())
        if n in ("rleg","lleg"): Mr=Rroot @ Mr          # back to upright-relative
        e=Mr.to_euler('ZYX')                          # Rx*Ry*Rz  == roblox CFrame.Angles order
        vals=[math.degrees(e.x),math.degrees(e.y),math.degrees(e.z)]
        if n=="root":
            l=J(n).matrix_basis.to_translation(); pr=PI@l
            vals+= [pr.x,pr.y,pr.z]
        out[n]=vals
    return out
def render_strip(frames, out_dir, name, cam_pos, look=(0,2.2,0), lens=40):
    sc=bpy.context.scene; co=sc.camera
    co.location=B(*cam_pos); d=B(*look)-co.location; co.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); co.data.lens=lens
    paths=[]
    for f in frames:
        sc.frame_set(f); p=os.path.join(out_dir,f"{name}_{f:03d}.png"); sc.render.filepath=p
        bpy.ops.render.render(write_still=True,scene=sc.name); paths.append(p)
    return paths
