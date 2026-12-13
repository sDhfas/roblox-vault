# sukuna_walkout.py -- Sukuna phase 1 arrival: walks out through the veil, cocky and uncaring, then shows off.
# R6, 30 fps, RigAnimator convention (see r6_anim.py): parent-space degrees, legs upright-relative,
# root = (pitch, yaw, roll, (px, py, pz)). X+ = limb forward / torso tips back, Y+ = turn left, Z+ = right arm out.
# The server moves the character forward along the path (WALK_SPEED studs/s); this clip is the body on top of it.
# Run in Blender:  exec(open(<this file>).read())   -> builds the "Sukuna Walkout" scene, renders a strip,
# writes sukuna_walkout.json (one row per frame) next to this file.
import bpy, sys, math, json, importlib
from pathlib import Path
BASE = Path(r"C:\Users\doosm\Downloads\obsidian claude\roblox\My Game\Assets\Animation")
sys.path.insert(0, str(BASE))
import r6_anim as A
importlib.reload(A)

FPS = 30
STEP = 18                 # frames per step (0.6 s): a slow, unbothered stride
STEPS = 6                 # steps before the stop
WALK_END = STEP * STEPS   # 108
LEN = 190                 # 6.33 s
WALK_SPEED = 2.75         # studs per second the server moves him (matches the stride, no foot slide)

A.build("Sukuna Walkout")
A.clear_anim()

def lerp(a, b, t): return a + (b - a) * t
def smooth(t): return t * t * (3 - 2 * t)

def walk_pose(f):
    """the swagger cycle at frame f (0..WALK_END). Ramps in over the first step, out over the last."""
    ph = (f / STEP) * math.pi                    # one step = half a sine period
    ramp = min(1.0, f / STEP) * min(1.0, (WALK_END - f) / (STEP * .8) + .15)
    ramp = max(0.0, min(1.0, ramp))
    s = math.sin(ph)                              # + : right leg forward
    c = math.cos(ph)
    bob = -abs(math.sin(ph))                      # lowest at mid-swing... invert: dip on contact
    contact = abs(c)                              # 1 at contact (legs apart), 0 when passing
    leg = 24 * s * ramp
    # chest out + lean back, shoulders roll against the hips, a lazy sway onto the stance leg
    root = (5 + 2 * contact * ramp,              # chest out, a touch more on each heavy contact
            -7 * s * ramp,                        # shoulders turn with the opposite arm
            3.5 * c * ramp,                       # lean onto the stance side
            (0.10 * c * ramp, (-0.10 * contact + 0.04) * ramp, 0))
    neck = (8 - 2 * contact * ramp, 5 * s * ramp, 6 - 2 * c * ramp)   # chin up, head stays on target, cocky tilt
    arm_sw = 11 * ramp
    rarm = (-6 - arm_sw * s, 0, 8 + 2 * contact)  # loose, a little out, swinging opposite the right leg
    larm = (-6 + arm_sw * s, 0, -8 - 2 * contact)
    rleg = (leg, 0, 2)
    lleg = (-leg, 0, -2)
    return dict(root=root, neck=neck, rarm=rarm, larm=larm, rleg=rleg, lleg=lleg)

# --- the walk: keyed every 3 frames from the cycle (smooth curves in between)
for f in range(0, WALK_END + 1, 3):
    A.key(f, walk_pose(f), "smooth")

# --- the stop: weight drops onto the left leg, hip pops out, chest still high
STOP = dict(root=(6, 4, -4, (-0.16, -0.06, 0)), neck=(6, -4, 8), rarm=(-4, 0, 10), larm=(-2, 0, -12), rleg=(4, 0, 6), lleg=(-2, 0, -1))
A.key(116, STOP, "out")
A.key(122, dict(root=(5, 5, -4, (-0.15, -0.04, 0)), neck=(5, -5, 9), rarm=(-3, 0, 9), larm=(-2, 0, -11), rleg=(4, 0, 6), lleg=(-2, 0, -1)), "smooth")

# --- neck crack: slow roll to the right ... then a sharp snap to the left, the shoulders hitch with it
A.key(132, dict(root=(5, 6, -3, (-0.15, -0.04, 0)), neck=(-6, -10, -24), rarm=(-3, 0, 13), larm=(-2, 0, -9), rleg=(4, 0, 6), lleg=(-2, 0, -1)), "in")
A.key(135, dict(root=(4, 3, 2, (-0.13, -0.03, 0)), neck=(-2, 6, 24), rarm=(-3, 0, 9), larm=(-2, 0, -14), rleg=(4, 0, 6), lleg=(-2, 0, -1)), "snap")
A.key(141, dict(root=(5, 3, 1, (-0.13, -0.04, 0)), neck=(2, 4, 16), rarm=(-3, 0, 9), larm=(-2, 0, -12), rleg=(4, 0, 6), lleg=(-2, 0, -1)), "drift")

# --- showing off: a small dip (anticipation), then the chest rises and both arms open wide, head tips back
A.key(147, dict(root=(1, 0, 0, (-0.08, -0.14, 0)), neck=(-6, 0, 8), rarm=(4, 0, 18), larm=(4, 0, -18), rleg=(6, 0, 7), lleg=(6, 0, -7)), "smooth")
A.key(158, dict(root=(11, 0, 0, (0, 0.06, 0)), neck=(16, 0, 6), rarm=(14, -10, 74), larm=(14, 10, -74), rleg=(-2, 0, 9), lleg=(-2, 0, -9)), "out")
A.key(164, dict(root=(13, 0, 0, (0, 0.08, 0)), neck=(20, 0, 7), rarm=(16, -12, 80), larm=(16, 12, -80), rleg=(-2, 0, 9), lleg=(-2, 0, -9)), "drift")
A.key(174, dict(root=(12, 0, 0, (0, 0.06, 0)), neck=(18, 0, 8), rarm=(15, -12, 78), larm=(15, 12, -78), rleg=(-2, 0, 9), lleg=(-2, 0, -9)), "smooth")
# --- ...and drops it, uncaring: arms fall loose, weight back on one leg, head stays cocked
A.key(183, dict(root=(5, -4, 3, (0.12, -0.05, 0)), neck=(5, 6, 10), rarm=(-4, 0, 12), larm=(-4, 0, -9), rleg=(-2, 0, 2), lleg=(4, 0, -7)), "out")
A.key(LEN, dict(root=(5, -5, 3, (0.13, -0.05, 0)), neck=(4, 7, 10), rarm=(-4, 0, 11), larm=(-4, 0, -9), rleg=(-2, 0, 2), lleg=(4, 0, -7)), "smooth")

sc = bpy.context.scene
sc.frame_start, sc.frame_end = 0, LEN
for name, f in (("walk_end", WALK_END), ("crack", 135), ("show", 158), ("settle", 183)):
    sc.timeline_markers.new(name, frame=f)

# --- the body travels forward while it walks (so the preview shows real spacing): HRP moves -Z (forward)
hrp = bpy.data.objects["HRP"]
hrp.animation_data_clear()
def dist_at(f):
    # same ease the server uses: accelerate over the first step, decelerate over the last
    t = f / FPS; T = WALK_END / FPS; a = STEP / FPS
    v = WALK_SPEED
    if t <= 0: return 0
    if t < a: return v * t * t / (2 * a)
    if t < T - a: return v * (a / 2 + (t - a))
    if t < T: tt = T - t; return v * (T - a) - v * tt * tt / (2 * a)
    return v * (T - a)
for f in range(0, LEN + 1, 3):
    hrp.location = A.B(0, 3, -dist_at(f))
    hrp.keyframe_insert("location", frame=f)

# --- bake every frame (RigAnimator rows)
rows = []
for f in range(0, LEN + 1):
    p = A.sample(f)
    rows.append([round(x, 3) for x in p["root"]] + [round(x, 2) for k in ("neck", "rarm", "larm", "rleg", "lleg") for x in p[k]])
json.dump({"fps": FPS, "rows": rows, "walk_end": WALK_END, "walk_speed": WALK_SPEED, "step": STEP,
           "events": {"crack": 135, "show": 158}}, open(BASE / "sukuna_walkout.json", "w"))
out_dir = BASE / "renders" / "walkout"
out_dir.mkdir(parents=True, exist_ok=True)
walk_info = {"frames": len(rows), "out": str(out_dir), "distance": round(dist_at(WALK_END), 2)}
print(walk_info)
