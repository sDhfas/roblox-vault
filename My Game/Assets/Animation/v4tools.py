# v4tools.py -- render helpers for the v4 M1 pass: readable colours + one PNG contact sheet per pass
# (rows = camera views, columns = frames), built inside Blender with numpy so only one file leaves the machine.
import os, bpy, numpy as np
import r6_anim as A

COLS = {"torso": (0.55, 0.55, 0.6), "head": (0.9, 0.9, 0.85), "rarm": (0.85, 0.15, 0.12), "larm": (0.15, 0.35, 0.9),
        "rleg": (0.95, 0.55, 0.1), "lleg": (0.1, 0.7, 0.65)}
VIEWS = {  # roblox coords; the rig faces -Z, the dummy stands at z = -4.2
    "side":  ((12, 4.0, -1.5), (0, 2.4, -1.5)),   # from his right
    "front": ((-9, 5.0, -7), (0, 2.4, -1.0)),    # from the target's side, front-left
    "top":   ((0.01, 17, -1.0), (0, 2.0, -1.0)),
    "back":  ((-5, 6.0, 7), (0, 2.4, -1.5)),
}

def recolor(objs):
    for n, c in COLS.items():
        m = bpy.data.objects.get("M_" + n)
        if m:
            m.data.materials.clear(); m.data.materials.append(A.mat("v4_" + n, c))

def _load(path):
    im = bpy.data.images.load(path, check_existing=False)
    w, h = im.size
    px = np.empty(w * h * 4, dtype=np.float32); im.pixels.foreach_get(px)
    bpy.data.images.remove(im)
    return px.reshape(h, w, 4)

def sheet(frames, views, out_path, tmp_dir, res=(300, 270), lens=32):
    sc = bpy.context.scene; co = sc.camera
    sc.render.resolution_x, sc.render.resolution_y = res; sc.render.resolution_percentage = 100
    w, h = res
    big = np.zeros((h * len(views), w * len(frames), 4), dtype=np.float32)
    os.makedirs(tmp_dir, exist_ok=True)
    for vi, v in enumerate(views):
        pos, look = VIEWS[v]
        co.location = A.B(*pos); d = A.B(*look) - co.location
        co.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); co.data.lens = lens
        for fi, f in enumerate(frames):
            sc.frame_set(f); p = os.path.join(tmp_dir, "_tmp.png"); sc.render.filepath = p
            bpy.ops.render.render(write_still=True, scene=sc.name)
            img = _load(p)
            # image rows are bottom-up; place view 0 at the top of the sheet
            r0 = (len(views) - 1 - vi) * h
            big[r0:r0 + h, fi * w:fi * w + w] = img
            # frame tick: a small bar whose length encodes the frame index (readable without fonts)
            big[r0 + h - 6:r0 + h - 2, fi * w + 4:fi * w + 4 + 2 * (f % 100)] = (1, 1, 0, 1)
    out = bpy.data.images.new("v4sheet", width=big.shape[1], height=big.shape[0], alpha=True)
    out.pixels.foreach_set(big.ravel()); out.filepath_raw = out_path; out.file_format = 'PNG'; out.save()
    bpy.data.images.remove(out)
    return out_path
