# render7.py -- real Blender render of chosen frames (Cycles, works without a graphics card): python render7.py sukuna7 out.jpg 0,14,44
import sys, importlib, bpy, r6lib as A, numpy as np, cv2
from mathutils import Vector
CAMS = {"side": (-10.5, 1.6, 3.6), "3/4": (6.4, 7.6, 4.6), "front": (.8, 10.8, 4.0), "player": (3.0, -9.5, 7.2)}
def foe(on):
    for o in bpy.data.objects:
        if o.name.startswith("D_"): o.hide_render = not on
def shot(sc, f, cam, path, size=300, samples=16, look=(0, .9, 2.75), lens=46):
    co = sc.camera; co.location = CAMS[cam] if isinstance(cam, str) else cam; co.rotation_euler = (Vector(look) - co.location).to_track_quat('-Z', 'Y').to_euler(); co.data.lens = lens
    sc.render.engine = "CYCLES"; sc.cycles.samples = samples; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 2; sc.render.resolution_x = sc.render.resolution_y = size; sc.render.image_settings.file_format = 'JPEG'
    sc.frame_set(f); sc.render.filepath = path; bpy.ops.render.render(write_still=True); return cv2.imread(path)
def strip(sc, poses, cams, out, size=300, cols=8, **kw):
    R = []
    for i in range(0, len(poses), cols):
        for cm in cams:
            L = []
            for n, f in poses[i:i+cols]: foe(cm == "side"); im = shot(sc, f, cm, "/tmp/w/_c.jpg", size, **kw); cv2.putText(im, "%s %d" % (n, f), (8, 20), 0, .55, (20, 20, 20), 1, cv2.LINE_AA); L.append(im)
            L += [np.full((size, size, 3), 255, np.uint8)] * (min(cols, len(poses)) - len(L)); R.append(np.hstack(L))
    cv2.imwrite(out, np.vstack(R), [cv2.IMWRITE_JPEG_QUALITY, 88])
if __name__ == "__main__":
    m = importlib.import_module(sys.argv[1]); m.make(); sc = bpy.context.scene; P = m.POSES
    if len(sys.argv) > 3: w = [int(x) for x in sys.argv[3].split(",")]; P = [p for p in P if p[1] in w]
    strip(sc, P, sys.argv[4].split(",") if len(sys.argv) > 4 else ["3/4", "side"], sys.argv[2])
