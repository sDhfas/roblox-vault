import sys; from combat_clips import *
def arrow(c, t):
    r = c._rows[min(len(c._rows)-1, int(round(t*FPS)))]; pt = parts(r); f = {}
    for k, s in (("rarm", 1), ("larm", -1)): M, o = pt[k]; f[k] = o + M @ Vector((s*.5, -FIST, 0))
    a, b = f["rarm"], f["larm"]; d = (b - a).normalized(); up = Vector((0, 1, 0)); e = a + d * 2.75; w = up * .05; g = b
    q = [([a - w, e - w, e + w, a + w], (20, 20, 200), None)]
    for y0, y1, z0, z1 in ((-2.1, -1.1, -.5, 0), (-1.1, 1.1, 0, 0), (1.1, 2.1, 0, -.5)): p0 = g + up * y0 + d * z0; p1 = g + up * y1 + d * z1; s = d * .12; q.append(([p0 - s, p0 + s, p1 + s, p1 - s], (30, 30, 60), None))
    return q
def show(jobs, path, size=190, cols=10):
    out = []
    for fn, ts, cams, bw in jobs:
        c = fn(); c._rows = c.bake(); L = len(c._rows)
        for cm in cams:
            for i in range(0, len(ts), cols):
                line = [tile(c._rows[min(L-1, int(round(t*FPS)))], CAM[cm], size, label="%s %.2f" % (cm, t), extra=arrow(c, t) if bw else None) for t in ts[i:i+cols]]; line += [np.full((size, size, 3), 255, np.uint8)] * (cols - len(line)); out.append(np.hstack(line))
    cv2.imwrite(path, np.vstack(out), [cv2.IMWRITE_JPEG_QUALITY, 85])
if __name__ == "__main__":
    show([(kamo_m1, [0,.07,.18,.25,.33,.42,.49,.60,.67,.75, .84,.90,1.02,1.10,1.19,1.30,1.42,1.72,1.80,2.08], "qs", True), (kamo_pierce, [0,.14,.24,.34,.42,.50,.68,.85,.89,1.24], "qs", False), (kamo_blades, [0,.13,.24,.34,.44,.47,.50,.54,.70,.90], "qs", False)], "/tmp/kamo.jpg")
    show([(kamo_snare, [.12,.27,.35,.42,.48,.84,1.06], "qs", False), (kamo_scale, [.14,.36,.45,.52,.82,1.0], "qs", False), (suk_m1, [0,.10,.17,.24,.28,.38,.50,.60,.67,.73, .77,.87,.97,1.09,1.17,1.24,1.28,1.38,1.50,1.57, 1.64,1.79,1.85,1.90,1.94,2.06,2.21,2.34,2.53], "qs", False)], "/tmp/suk1.jpg")
    show([(suk_dismantle, [0,.16,.36,.52,.57,.60,.64,.685,.735,.79], "qs", False), (suk_lunge, [.07,.13,.17,.27,.42], "qs", False), (suk_cleave, [0,.10,.34,.56,.63,.68,.73,.785,.84,.89, .94,.995,1.05,1.1,1.49,1.52,1.555,1.60,1.76,2.0], "qs", False), (stance_yuki, [0], "qsfrb", False), (stance_reggie, [0], "qsfrb", False)], "/tmp/suk2.jpg")
