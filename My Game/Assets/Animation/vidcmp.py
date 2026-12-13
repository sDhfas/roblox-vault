# vidcmp.py -- render the R6 rig from the reference videos' camera (high front, ~50 deg down) at given video times
import os, math, bpy
import r6_anim as A
D = os.path.dirname(os.path.abspath(__file__))
def render_times(times, t0, folder, prefix, el=30, dist=8, lens=45, look=(0, 2.5, 0)):
    # camera matched to the user's clips at idle (session 32): ~30 deg up, close, in front
    sc = bpy.context.scene
    out = os.path.join(D, "renders", folder); os.makedirs(out, exist_ok=True)
    for f in os.listdir(out): os.remove(os.path.join(out, f))
    cam = (0, 3.0 + dist * math.sin(math.radians(el)), -dist * math.cos(math.radians(el)))
    co = sc.camera; co.location = A.B(*cam); dv = A.B(*look) - co.location
    co.rotation_euler = dv.to_track_quat('-Z', 'Y').to_euler(); co.data.lens = lens
    names = []
    for t in times:
        fr = round((t - t0) * 30)            # whole frames only: stills ignore sub-frames
        sc.frame_set(fr)
        n = f"{prefix}_{int(round(t * 1000)):04d}.png"
        sc.render.filepath = os.path.join(out, n)
        bpy.ops.render.render(write_still=True, scene=sc.name); names.append(n)
    return out, names

def arm_lines(times, t0, res=350):
    """screen-space shoulder->hand for both arms (and hip->foot) at each time, for overlay on the renders"""
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene; cam = sc.camera; out = {}
    for t in times:
        sc.frame_set(round((t - t0) * 30)); bpy.context.view_layer.update()
        row = {}
        for n in ("rarm", "larm", "rleg", "lleg"):
            a = world_to_camera_view(sc, cam, bpy.data.objects["J_" + n].matrix_world.translation)
            b = world_to_camera_view(sc, cam, bpy.data.objects["Cap_" + n].matrix_world.translation)
            row[n] = [round(a.x * res), round((1 - a.y) * res), round(b.x * res), round((1 - b.y) * res)]
        out[f"{int(round(t * 1000)):04d}"] = row
    return out
