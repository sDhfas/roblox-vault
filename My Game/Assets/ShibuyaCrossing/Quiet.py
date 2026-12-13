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
            2.4 * c * ramp,                       # lean onto the stance side
            (0.10 * c * ramp, (-0.10 * contact + 0.04) * ramp, 0))
    neck = (4 - 2 * contact * ramp, 5 * s * ramp, 6 - 2 * c * ramp)   # chin up, head stays on target, cocky tilt
    arm_sw = 14 * ramp; swing = math.sin(ph-.32)
    rarm = (-6 - arm_sw * swing, 0, 8 + 2 * contact)  # loose, a little out, swinging opposite the right leg
    larm = (-6 + arm_sw * swing, 0, -8 - 2 * contact)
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
A.key(132, dict(root=(5, 6, -3, (-0.15, -0.04, 0)), neck=(-6, -10, -16), rarm=(-3, 0, 13), larm=(-2, 0, -9), rleg=(4, 0, 6), lleg=(-2, 0, -1)), "in")
A.key(135, dict(root=(4, 3, 2, (-0.13, -0.03, 0)), neck=(-2, 6, 15), rarm=(-3, 0, 9), larm=(-2, 0, -14), rleg=(4, 0, 6), lleg=(-2, 0, -1)), "snap")
A.key(141, dict(root=(5, 3, 1, (-0.13, -0.04, 0)), neck=(2, 4, 10), rarm=(-3, 0, 9), larm=(-2, 0, -12), rleg=(4, 0, 6), lleg=(-2, 0, -1)), "drift")


# Quiet challenge: transfer weight, lead with the eyes, opposite shoulder hangs back.
for f,r,n,a,b in [
 (148,(3,8,-2,(-.14,-.06,0)),(-3,10,6),(2,-2,8),(-7,0,-11)),
 (159,(3,15,-4,(-.17,-.05,0)),(-6,-7,3),(6,-5,10),(-10,3,-9)),
 (169,(4,17,-3,(-.18,-.035,0)),(-9,-18,1),(3,-6,8),(-8,3,-8)),
 (181,(4,15,-3,(-.17,-.04,0)),(-7,-16,3),(1,-5,7),(-6,2,-9)),
 (190,(4,14,-3,(-.16,-.045,0)),(-7,-15,3),(2,-5,7),(-6,2,-9))]:
 A.key(f,dict(root=r,neck=n,rarm=a,larm=b,rleg=(4,0,6),lleg=(-2,0,-1)),"smooth")
sc = bpy.context.scene
sc.frame_start, sc.frame_end = 0, LEN
for name, f in (("walk_end", WALK_END), ("crack", 135), ("glance", 158), ("settle", 183)):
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
           "events": {"crack": 135, "glance": 158}}, open(Path("work/quiet.json"), "w"))
out_dir = BASE / "renders" / "walkout"
out_dir.mkdir(parents=True, exist_ok=True)
walk_info = {"frames": len(rows), "out": str(out_dir), "distance": round(dist_at(WALK_END), 2)}
print(walk_info)
