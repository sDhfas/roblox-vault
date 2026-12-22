# reggie_anims.py -- Reggie Star clips (2026-12-21) on the Blender R6 rig (Rule 14), same pose language + flow bake as yuki_moves.py.
#   ReggieM1        one continuous 4-throw combo, cut at CUTS so each throw starts where the last one ended (Rule 13)
#                   1 right overhand | 2 left sidearm | 3 right backhand flick | 4 step-in heavy overhand (finisher)
#   ReggieRental    pulls a receipt out of the coat, holds it up while it burns, sweeps the arm forward ("go" 0.75)
#   ReggieAimHold   one hand up with the receipts, the other pointing at the circle (loops while aiming, up to 4.5 s)
#   ReggieCollateral  snaps the arm down: everything falls ("drop" 0.22)
#   ReggieInvoice   deals receipts out of both hands, gathers, pulls the house out of the sky ("drop" 0.90)
#   ReggieBat       toss the receipt, batting stance, full swing ("toss" 0.22, "hit" 1.35)
import json, math
import r6_ik as K, r6_anim as A
from combos4 import W, NEUTRAL
from yuki_moves import Clip
CUTS = [0, .46, .92, 1.40, 2.20]
HITS = [.20, .66, 1.13, 1.76]
F = {"ra": (30, .55), "la": (30, .55), "head": (18, .7)}

def m1():
    c = Clip("ReggieM1", flow={"ra": (38, .62), "la": (38, .62), "head": (18, .7)})
    # 1: right overhand. weight on the back foot, off hand points at the target
    c.k(.11, root=(9, -34, 6), p=(.06, -.12, .22), ra=W(-.62, .30, .72), la=W(.95, -.15, .12), rf=(.6, 0, .35), lf=(-.5, 0, -.35), head=(2, 0), hip=(.8,))
    c.k(.16, root=(-2, -8, 2), p=(.02, -.16, -.12), ra=W(.15, .22, .97), la=W(.4, -.5, -.3))
    c.k(.20, ev="hit1", root=(-15, 24, -5), p=(0, -.22, -.42), ra=W(.94, .02, .34), la=W(-.35, -.55, -.45), lf=(-.5, 0, -.75), head=(-3, 0))
    c.k(.27, root=(-20, 36, -8), p=(-.02, -.26, -.5), ra=W(.55, -.55, -.55), la=W(-.6, -.6, -.1), rf=(.55, .05, .4))
    # 2: left sidearm. the right follow-through winds the left hand up
    c.k(.46, root=(-6, 40, -7), p=(-.08, -.26, -.2), ra=W(.55, -.35, -.55), la=W(-.72, -.62, .12), rf=(.52, 0, .1), lf=(-.6, 0, -.45), head=(0, 0))
    c.k(.56, root=(-4, 36, -9), p=(-.1, -.3, -.12), ra=W(.75, .1, -.4), la=W(-.80, -.58, .05))
    c.k(.61, root=(-8, 4, -3), p=(0, -.3, -.3), ra=W(.1, .5, -.6), la=W(.15, -.98, .10))
    c.k(.66, ev="hit2", root=(-10, -24, 5), p=(.05, -.3, -.5), ra=W(-.45, .6, -.35), la=W(.97, -.12, .12), rf=(.5, 0, -.55), lf=(-.6, 0, .05), head=(-3, 0))
    c.k(.73, root=(-11, -38, 8), p=(.08, -.3, -.55), ra=W(-.6, .6, -.1), la=W(.55, .78, .0), lf=(-.6, .05, .15))
    # 3: right backhand flick from the far hip, low to high
    c.k(.92, root=(-9, 28, -8), p=(-.05, -.42, -.25), ra=W(.35, -.85, -.25), la=W(.3, -.5, -.7), rf=(.6, 0, .25), lf=(-.55, 0, -.4))
    c.k(1.03, root=(-11, 38, -11), p=(-.1, -.5, -.18), ra=W(.05, -.95, -.32), la=W(-.1, -.7, -.6), head=(-2, 2))
    c.k(1.08, root=(-4, 14, -3), p=(-.02, -.32, -.32), ra=W(.72, -.6, .1), la=W(-.3, -.75, -.3))
    c.k(1.13, ev="hit3", root=(3, -14, 5), p=(.04, -.14, -.42), ra=W(.93, .28, .26), la=W(-.45, -.75, -.2), lf=(-.55, 0, -.7), head=(-2, 0))
    c.k(1.20, root=(6, -30, 9), p=(.08, -.1, -.42), ra=W(.25, .88, .5), la=W(-.35, -.8, -.3), rf=(.6, .06, .3))
    # 4: finisher. plants back, coils, steps through and empties his whole body into it
    c.k(1.40, root=(12, -40, 9), p=(.14, -.30, .25), ra=W(-.55, .55, .5), la=W(.7, -.3, -.1), rf=(.65, 0, .55), lf=(-.5, .15, -.3), head=(3, 0))
    c.k(1.60, root=(20, -54, 12), p=(.18, -.34, .46), ra=W(-.80, .30, .60), la=W(.96, -.12, .25), rf=(.66, 0, .62), lf=(-.45, .42, -.65), head=(5, 3))
    c.k(1.69, root=(2, -16, 3), p=(.05, -.22, -.15), ra=W(-.05, .22, 1.0), la=W(.35, -.6, .0), lf=(-.5, .1, -1.25), head=(0, 0))
    c.k(1.76, ev="hit4", root=(-27, 30, -10), p=(0, -.55, -.85), ra=W(.93, -.02, .22), la=W(-.55, -.6, -.25), lf=(-.5, 0, -1.35), rf=(.6, .06, .6), head=(-8, 0))
    c.k(1.84, root=(-38, 46, -15), p=(-.04, -.72, -1.0), ra=W(.35, -.62, -.70), la=W(-.75, -.5, .1), rf=(.55, .32, .8), head=(-12, -2))
    c.k(1.98, root=(-26, 34, -9), p=(-.02, -.55, -.85), ra=W(.25, -.5, -.82), la=W(-.4, -.5, -.6), rf=(.52, .2, .2))
    c.k(2.20, "stop", **NEUTRAL)
    return c

def rental():
    c = Clip("ReggieRental", flow=F)
    c.k(.16, root=(-8, 20, -4), p=(0, -.14, -.02), ra=W(.45, -.75, .05), la=W(.1, -.4, -.8), head=(-14, 6), hip=(.6,))
    c.k(.34, root=(5, -16, 4), p=(.05, -.06, .12), ra=W(.72, .22, .62), la=W(-.15, -.45, -.8), rf=(.6, 0, .3), lf=(-.5, 0, -.35), head=(6, 6))
    c.k(.56, root=(8, -24, 6), p=(.08, -.12, .22), ra=W(.55, .32, .76), la=W(.45, -.4, -.5), rf=(.62, 0, .42), head=(5, 4))
    c.k(.66, root=(10, -34, 8), p=(.1, -.2, .3), ra=W(-.45, .55, .68), la=W(.85, -.2, .0), lf=(-.5, .15, -.55))
    c.k(.75, ev="go", root=(-20, 26, -8), p=(0, -.45, -.65), ra=W(.97, -.05, .1), la=W(-.55, -.6, -.2), lf=(-.5, 0, -1.15), rf=(.6, .05, .5), head=(-4, 0))
    c.k(.84, root=(-27, 36, -11), p=(0, -.55, -.78), ra=W(.88, -.38, -.15), la=W(-.7, -.5, 0), head=(-6, 0))
    c.k(1.00, root=(-20, 28, -8), p=(0, -.45, -.66), ra=W(.8, -.42, -.3), la=W(-.4, -.55, -.5))
    c.k(1.32, "stop", **NEUTRAL)
    return c

def aimhold():
    c = Clip("ReggieAimHold", flow={"ra": (16, .7), "la": (18, .7), "head": (14, .8)})
    c.k(.14, root=(2, -14, 3), p=(0, -.1, .05), ra=W(.35, .35, .5), la=W(.6, -.3, -.4), rf=(.62, 0, .3), lf=(-.55, 0, -.4), head=(2, 4), hip=(.7,))
    t = .30; s = 1
    while t < 4.8:   # breathing sway, never frozen
        c.k(t, root=(3 + s, -20 - 1.5 * s, 4 + .6 * s), p=(.05, -.14 - .035 * s, .1), ra=W(.10, .28 + .03 * s, 1.0), la=W(.93, -.12, -.12 - .05 * s), rf=(.65, 0, .4), lf=(-.55, 0, -.5), head=(1 + s, 6))
        t += .5; s = -s
    return c

def collateral():
    c = Clip("ReggieCollateral", flow=F)
    c.k(.10, root=(12, -30, 7), p=(.06, .05, .2), ra=W(-.35, .35, .92), la=W(.8, -.3, .2), rf=(.65, 0, .45), lf=(-.5, .15, -.5), head=(8, 4), hip=(.8,))
    c.k(.22, ev="drop", root=(-24, 22, -8), p=(0, -.62, -.5), ra=W(.62, -.1, -.72), la=W(-.45, -.65, -.3), lf=(-.55, 0, -1.0), rf=(.62, .04, .45), head=(-6, 0))
    c.k(.30, root=(-31, 30, -10), p=(0, -.78, -.6), ra=W(.35, -.25, -.9), la=W(-.7, -.55, 0), head=(-9, 0))
    c.k(.52, root=(-25, 25, -8), p=(0, -.66, -.52), ra=W(.35, -.2, -.9), la=W(-.45, -.55, -.5), head=(2, 0))
    c.k(.95, "stop", **NEUTRAL)
    return c

def invoice():
    c = Clip("ReggieInvoice", flow=F)
    c.k(.12, root=(-6, 16, -4), p=(0, -.2, 0), ra=W(.5, -.5, -.1), la=W(.5, .5, -.2), rf=(.7, 0, .15), lf=(-.7, 0, -.15), head=(-8, 0), hip=(.5,))
    c.k(.28, root=(4, -20, 4), p=(.04, -.12, .05), ra=W(.35, .85, .4), la=W(.55, -.1, .2), head=(4, 2))         # deal right
    c.k(.44, root=(3, 20, -4), p=(-.04, -.16, .05), ra=W(.55, .1, .15), la=W(.35, -.85, .4), head=(4, -2))       # deal left
    c.k(.62, root=(10, -4, 1), p=(0, .02, .1), ra=W(.05, .5, .88), la=W(.05, -.5, .88), rf=(.75, 0, .2), lf=(-.75, 0, -.2), head=(16, 0))
    c.k(.79, root=(17, 0, 0), p=(0, .10, .18), ra=W(-.2, .28, 1.0), la=W(-.2, -.28, 1.0), head=(26, 0))          # hauls on it
    c.k(.90, ev="drop", root=(-30, 0, 0), p=(0, -.95, -.35), ra=W(.55, .3, -.7), la=W(.55, -.3, -.7), rf=(.85, 0, .3), lf=(-.85, 0, -.35), head=(-8, 0))
    c.k(.99, root=(-37, 0, 0), p=(0, -1.12, -.4), ra=W(.2, .4, -.9), la=W(.2, -.4, -.9), head=(4, 0))
    c.k(1.30, root=(-28, 3, 0), p=(0, -.9, -.35), ra=W(.15, .4, -.9), la=W(.15, -.4, -.9), head=(14, 0))
    c.k(1.75, "stop", **NEUTRAL)
    return c

def bat():
    c = Clip("ReggieBat", flow={"ra": (34, .75), "la": (34, .75), "head": (18, .8)})
    c.k(.13, root=(-8, -18, 3), p=(0, -.3, 0), la=W(.6, -.15, -.65), ra=W(.05, .3, -.9), rf=(.35, 0, .55), lf=(-.35, 0, -.55), head=(-6, 0), hip=(.9,))
    c.k(.22, ev="toss", root=(4, -30, 4), p=(.05, -.05, .05), la=W(.45, .05, .9), ra=W(.15, .7, -.5), rf=(.15, 0, .85), lf=(-.15, 0, -.7), head=(18, 0))
    c.k(.42, root=(-6, -64, 5), p=(.1, -.32, .22), la=W(-.35, .85, .15), ra=W(.55, .75, .1), rf=(0, 0, 1.0), lf=(0, 0, -.8), head=(14, 0))
    c.k(.64, root=(-9, -82, 6), p=(.12, -.42, .32), la=W(-.70, .70, .22), ra=W(.62, .72, .28), rf=(0, 0, 1.1), lf=(0, 0, -.85), head=(8, 0))
    c.k(.86, root=(-10, -86, 7), p=(.12, -.46, .36), la=W(-.74, .66, .26), ra=W(.58, .74, .32), head=(5, 0))
    c.k(1.10, root=(-9, -92, 8), p=(.12, -.44, .46), la=W(-.80, .58, .30), ra=W(.50, .78, .36), lf=(0, .28, -.7), head=(2, 0))      # leg lift, coil
    c.k(1.21, root=(-8, -86, 7), p=(.08, -.5, .22), la=W(-.72, .68, .25), ra=W(.55, .78, .25), lf=(0, 0, -1.35), head=(0, 0))        # front foot plants first
    c.k(1.28, root=(-7, -38, 3), p=(.04, -.52, -.05), la=W(.0, .98, .05), ra=W(.35, .92, .08))
    c.k(1.35, ev="hit", root=(-4, 14, -3), p=(0, -.46, -.32), la=W(.72, .66, -.05), ra=W(.86, .40, -.05), rf=(.25, .1, .95), head=(-2, 0))
    c.k(1.43, root=(2, 58, -8), p=(-.05, -.36, -.42), la=W(.55, -.8, .25), ra=W(.75, -.62, .22), rf=(.35, .28, .75), head=(0, 0))
    c.k(1.55, root=(8, 80, -11), p=(-.08, -.28, -.4), la=W(-.35, -.85, .45), ra=W(.25, -.85, .55), rf=(.4, .2, .55))
    c.k(1.78, root=(6, 72, -9), p=(-.06, -.26, -.36), la=W(-.35, -.82, .3), ra=W(.25, -.85, .4), rf=(.45, .06, .4))
    c.k(2.20, "stop", **NEUTRAL)
    return c

CLIPS = [m1, rental, aimhold, collateral, invoice, bat]
def reduce(rows):   # drop frames linear interpolation rebuilds within 0.7 deg / 0.012 studs
    keep = [0]; i = 0; n = len(rows)
    while i < n - 1:
        j = i + 1
        while j + 1 < n and j + 1 - i <= 14:
            ok = True
            for k in range(i + 1, j + 1):
                u = (k - i) / (j + 1 - i)
                for ch in range(21):
                    if abs(rows[i][ch] + (rows[j + 1][ch] - rows[i][ch]) * u - rows[k][ch]) > (.012 if ch in (3, 4, 5) else .7): ok = False; break
                if not ok: break
            if not ok: break
            j += 1
        keep.append(j); i = j
    return keep
def lua():
    out = ["-- BlenderReggie (GENERATED from Blender: Assets/Animation/reggie_anims.py on the R6 rig, Rule 14). Do not hand-edit.",
           "-- row = frame (60 fps), root x,y,z,px,py,pz | neck | rarm | larm | rleg | lleg. ReggieM1 is cut into 4 throws below.", "local RAW = {"]
    rep = {}
    for fn in CLIPS:
        c = fn(); b = c.bake(); rows = b["frames"]
        for a in range(1, len(rows)):   # unwrap: of the two Euler triples for the same rotation keep the one nearest the last frame
            for g in (0, 6, 9, 12, 15, 18):
                x, y, z = rows[a][g:g + 3]; best = None
                for tri in ((x, y, z), (x + 180, 180 - y, z + 180)):
                    near = [rows[a - 1][g + i] + (tri[i] - rows[a - 1][g + i] + 180) % 360 - 180 for i in range(3)]
                    cost = sum(abs(near[i] - rows[a - 1][g + i]) for i in range(3))
                    if best is None or cost < best[0]: best = (cost, near)
                rows[a][g:g + 3] = [round(v, 1) for v in best[1]]
        keep = reduce(rows)
        if c.name == "ReggieM1": keep = sorted(set(keep) | {int(round(x * 60)) for x in CUTS})
        f = lambda v: ("%g" % v).replace("0.", ".", 1) if abs(v) < 1 and v != 0 else "%g" % v
        out.append("\t%s = { events = { %s }, frames = {" % (c.name, ", ".join('{ t = %g, name = "%s" }' % (t, n) for t, n in b["events"])))
        out.append("\t\t" + ",".join("{%d,%s}" % (k, ",".join(f(round(v, 1) if i not in (3, 4, 5) else round(v, 2)) for i, v in enumerate(rows[k]))) for k in keep) + ",")
        out.append("\t} },"); rep[c.name] = (b["length"], len(rows), len(keep), max(abs(rows[a][ch] - rows[a - 1][ch]) for a in range(1, len(rows)) for ch in range(21) if ch not in (3, 4, 5)))
    out.append("}"); return "\n".join(out), rep
def strip(fn, times, out_dir, cam=(-7, 4, -7)):
    import bpy
    c = fn(); c.bake(key_rig=True); bpy.context.scene.render.fps = 60
    return A.render_strip([int(round(t * 60)) for t in times], out_dir, c.name, cam, (0, 2.4, 0))

def montage(jobs, path, cols=9, w=300, h=300):
    """jobs = [(clip fn, [times], cam)] -> one jpg"""
    import bpy, numpy as np, os, tempfile
    sc = bpy.context.scene; sc.render.resolution_x = w; sc.render.resolution_y = h; sc.render.image_settings.file_format = 'PNG'
    tiles = []; d = tempfile.mkdtemp()
    for fn, times, cam in jobs:
        for p in strip(fn, times, d, cam):
            im = bpy.data.images.load(p); px = np.array(im.pixels[:], np.float32).reshape(h, w, 4); bpy.data.images.remove(im); tiles.append(px)
    while len(tiles) % cols: tiles.append(np.zeros((h, w, 4), np.float32))
    rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)][::-1]; big = np.vstack(rows)
    im = bpy.data.images.new("mont", big.shape[1], big.shape[0]); im.pixels = big.ravel(); im.file_format = 'JPEG'; im.filepath_raw = path; im.save(); bpy.data.images.remove(im)
