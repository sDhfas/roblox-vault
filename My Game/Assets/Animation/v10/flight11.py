# THE WAY IN, second version (2026-12-25, user: "i dont like the weird flip or the sueprhero land"): no flip, no fist on the water.
# A hand comes out of the black pool, he shoots out after it, straight as an arrow and turning round himself once, opens up, hangs in the air on his back with his arms
# wide open. Then his legs sink under him, he floats down upright with his arms out, one knee a little up, touches the water with one foot, steps forward onto it, the
# other foot comes next to it, his arms sink. He just stands there.
# Floor (0) = the water he lands on, the pool: middle 5.35 behind that spot, radius 4.05 (6.6 while he flies). 60 fps. Same tools as emerge10.py (the climb).
import math, bpy, air8 as B, r6lib as A, emerge10 as E
from mathutils import Vector, Matrix
STAND = E.STAND
END, OUT, OPEN, TOP, TOUCH, FOOT2 = 296, 18, 96, 148, 246, 268
HIGH, Y0, Y1 = 13.85, -5.35, -.52
def com(f):
    """his centre of mass: shot out fast, slower and slower to the top, then he floats down, slowest where he meets the water"""
    if f <= OUT: z = -3.95 + .6 * B.sm(f / OUT)
    elif f <= TOP: u = (f - OUT) / (TOP - OUT); z = -3.35 + 17.2 * (1 - (1 - u) ** 2.7)
    else: u = (f - TOP) / (TOUCH - TOP); z = HIGH - (HIGH - 2.37) * (2.72 * u * u - 1.72 * u ** 3)
    v = max(0, min(1, (f - 92) / (TOUCH - 92))); y = Y0 + (Y1 - Y0) * (2.45 * v * v - 1.45 * v ** 3)
    return Vector((.16 * math.sin(math.pi * B.sm((f - 40) / (TOUCH - 40))), y, z))
def flight():
    t = E.take("SpinFlight", END); t.HIPS = False; S = STAND; z = lambda v: ("abs", v)
    # ---- the body. lean: - = back, turn: round his own length
    t.chest([(0, (5, -400, 0)), (14, (5, -396, 0)), (24, (4, -354, 1)), (40, (1, -250, 2)), (56, (-5, -146, 2)), (72, (-17, -66, 1)), (86, (-33, -22, 0)), (OPEN + 6, (-47, 2, -3)), (124, (-57, 7, -5)), (TOP - 2, (-59, 4, -1)), (164, (-52, -7, 3)),
             (184, (-34, -19, 5)), (204, (-17, -23, 4)), (224, (-8, -16, 2)), (TOUCH, (-4, -7, 0)), (TOUCH + 9, (4, -3, -1)), (FOOT2 + 2, (3, 0, 0)), (END - 8, (0, 0, 0)), (END, S["chest"])])
    K = []
    for f in range(0, TOUCH + 1, 2): p = com(f) + t.Rot(f) @ Vector((0, 0, .55)); K.append((f, (p.x, p.y, z(p.z)), "auto"))
    # ---- legs: together and straight behind him, one knee ahead when he opens; the left knee stays a little up while he floats, the right foot reaches for the water
    down = {"R": (.50, 0, 0, 0), "L": (-.52, -.86, .20, 0)}
    body = {"R": [(0, (.02, .02, -1, 2.0)), (40, (-.05, .01, -1, 2.0)), (66, (-.18, .02, -1, 2.0)), (84, (.10, .06, -1, 2.0)), (104, (.62, .14, -.78, 1.97)), (128, (.46, .18, -.88, 1.98)), (152, (.14, .16, -.98, 2.0)), (176, (-.10, .11, -.99, 2.0)), (204, (-.12, .07, -.99, 2.0)), (228, (.06, .04, -1, 2.0))],
            "L": [(0, (-.03, -.02, -1, 2.0)), (40, (-.10, -.01, -1, 2.0)), (66, (-.28, -.02, -.96, 2.0)), (84, (-.40, -.05, -.92, 2.0)), (104, (-.48, -.10, -.87, 2.0)), (128, (-.26, -.15, -.95, 2.0)), (152, (.10, -.16, -.98, 2.0)), (176, (.40, -.14, -.91, 1.98)), (204, (.44, -.11, -.89, 1.98)), (228, (.18, -.08, -.98, 2.0))]}
    ground = {"R": [(TOUCH, down["R"], "hold"), (END, S["fR"])], "L": [(TOUCH, down["L"]), (TOUCH + 11, (-.52, -.44, .19, 0)), (FOOT2, S["fL"], "hold"), (END, S["fL"])]}
    # after the touch one leg carries him, he goes over it, then both
    t.hips(K[:-1] + [(TOUCH, (com(TOUCH).x, K[-1][1][1], z(2.90)), "auto"), (END, (0, 0, z(3.0)))])
    t.track("footR", "location", [(TOUCH, down["R"][:3], "hold"), (END, S["fR"][:3])]); t.put("footR", "rotation_euler", 2, [(TOUCH, 0, "auto"), (END, 0, "auto")])
    P = [(TOUCH, com(TOUCH).x, K[-1][1][1], .05), (TOUCH + 6, .05, -.31, .13), (TOUCH + 13, .07, -.12, .10), (FOOT2, .04, -.01, .04), (FOOT2 + 10, .01, .02, .03), (END, 0, 0, .02)]
    t.hips(K[:-1] + [(f, (x, y, z(E.tall(t, "R", f, x, y) - c)), "auto") for f, x, y, c in P])
    for Sd in "RL":
        s = .5 if Sd == "R" else -.5; hip = lambda f: t.Pos(f) + t.Rot(f) @ Vector((s, 0, -1)); Q = Vector(down[Sd][:3]); v = t.Rot(TOUCH).transposed() @ (Q - hip(TOUCH)); n = v.length
        fn = B.curve(body[Sd] + [(TOUCH, (v.y / n, v.x / n, v.z / n, n))]); L, X, Y, Z = [], [], [], []
        for f in range(0, TOUCH, 2):
            q = fn(f); d = t.Rot(f) @ Vector((q[1], q[0], q[2])).normalized(); p = hip(f) + d * q[3]; L.append((f, (p.x, p.y, p.z), "auto")); e = t.eul_at(f); w = B.sm((TOUCH - f) / 14)
            X.append((f, e[0] * w, "auto")); Y.append((f, e[1] * w, "auto")); Z.append((f, e[2] * w, "auto"))
        g = ground[Sd]; t.track("foot" + Sd, "location", L + [(k[0], k[1][:3], *k[2:]) for k in g]); G = [(k[0], k[2] if len(k) > 2 else "auto") for k in g]
        t.put("foot" + Sd, "rotation_euler", 0, X + [(f, 0, h) for f, h in G]); t.put("foot" + Sd, "rotation_euler", 1, Y + [(f, 0, h) for f, h in G]); t.put("foot" + Sd, "rotation_euler", 2, Z + [(f, 0, h) for f, h in G])
        t.air[Sd] = set(range(0, TOUCH))
    E.fit(t, FOOT2, 10, sink=.05)
    # ---- arms. The right one is out of the water before the rest of him (its shoulder is let go under the surface, nobody sees that)
    t.elbow("R", [(0, (.62, -5.30, -2.30)), (8, (.62, -5.30, -.66)), (OUT, (.62, -5.30, -.50)), (27, None), (END, None)])
    R = [(24, (.04, .06, 1, .10)), (44, (.03, .08, 1, .08)), (62, (.06, .12, 1, .05)), (78, (.18, .52, .84, .02)), (92, (.02, .90, .44, .0)), (108, (-.26, .97, -.02, .0)), (130, (-.34, .93, .10, .0)), (152, (-.24, .92, .30, .0)), (174, (.06, .89, .46, .0)), (194, (.24, .88, .40, .0)), (213, (.32, .93, .10, .0)), (232, (.26, .86, -.44, .0))]
    Lk = [(0, (.05, -.06, -1, 0)), (30, (-.10, -.06, -1, 0)), (56, (-.14, -.12, -.97, .0)), (76, (-.10, -.66, -.74, .0)), (92, (-.06, -.98, -.10, .0)), (108, (-.26, -.96, -.08, .0)), (132, (-.36, -.93, .06, .0)), (155, (-.32, -.94, .12, .0)), (178, (-.22, -.95, .22, .0)), (199, (-.12, -.98, .08, .0)), (218, (-.02, -.95, -.30, .0)), (235, (.06, -.80, -.60, .0))]
    at = lambda S_, f, room: (lambda d: (f, ("at", *(t.shoulder(S_, f) + d * (A.FIST + room[3])))))(Vector((room[1], room[0], room[2])).normalized())
    def end(S_, f, room): v = t.Rot(f).transposed() @ Vector((room[1], room[0], room[2])).normalized(); return (f, (v.y, v.x, v.z, room[3]))
    TR, TL = (.10, .62, -.78, .0), (.10, -.60, -.80, .0)
    r = t.carried("R", 24, TOUCH, R + [end("R", TOUCH, TR)]); l = t.carried("L", 0, TOUCH, Lk + [end("L", TOUCH, TL)])
    room = lambda S_, k: [at(S_, f, v) for f, v in k]
    t.hand("R", [(0, ("at", .62, -5.30, -.55)), (8, ("at", .62, -5.26, 1.26)), (OUT, ("at", .62, -5.24, 1.42), "load")] + r + room("R", [(TOUCH + 9, (.10, .42, -.90, .0)), (TOUCH + 19, (.10, .22, -.97, .0)), (TOUCH + 31, (.03, .10, -1, .0)), (TOUCH + 42, (.01, .13, -1, .0))]) + [(END, S["R"])])
    t.hand("L", l + room("L", [(TOUCH + 10, (.02, -.42, -.90, .0)), (TOUCH + 21, (-.06, -.22, -.97, .0)), (TOUCH + 33, (.02, -.10, -1, .0)), (TOUCH + 43, (.04, -.13, -1, .0))]) + [(END, S["L"])])
    # ---- head: along the arm on the way up, at the camera above him while he hangs there, down at the water he is going to stand on, then at us
    t.head([(TOUCH, (11, -3, 0)), (TOUCH + 12, (9, -1, 0)), (FOOT2 + 4, (-2, 0, 0)), (END - 8, (0, 0, 0)), (END, S["head"])],
           air=[(-3, TOUCH, [(0, (-14, 0, 0)), (30, (-20, 4, 0)), (60, (-10, 8, 0)), (84, (-20, 4, 0)), (108, (-30, 0, 2)), (136, (-30, -3, -1)), (156, (-22, -2, 0)), (178, (0, -4, 0)), (200, (15, -6, 2)), (224, (18, -2, 1)), (TOUCH, (15, 2, 0))])])
    t.mark(out=OUT, open=OPEN, top=TOP, touch=TOUCH, foot2=FOOT2)
    return t, [0, END], [OUT, OPEN, TOP, TOUCH, FOOT2], (END,), ["out", "open", "top", "touch", "foot2"], [("hand", 10), ("OUT", 20), ("turns", 34), ("turns", 50), ("opens", 78), ("OPEN", 96), ("hangs", 124), ("TOP", 148), ("sinks", 170), ("floats", 190), ("floats", 210), ("reaches", 230), ("TOUCH", 246), ("over", 256), ("FOOT2", 268), ("STAND", 290)]
CLIPS = [flight]; OPT = {"SpinFlight": "free = true, lockLegs = true, fadeIn = 0.001, fadeOut = 0.4"}
def post(name, rows):
    import calm; w = calm.split(rows); return calm.join(calm.soften(w, 2.2, stand=dict(rleg=((TOUCH, END),), lleg=((FOOT2, END),))))
