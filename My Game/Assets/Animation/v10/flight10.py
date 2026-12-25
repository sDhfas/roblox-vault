# THE WAY IN (2026-12-25, user: "when they enter the area they should like emerge like flying in the air ... then they fall back into the pool when they roll"):
# a hand comes out of the black pool, he shoots out after it, straight as an arrow and turning round himself, opens up, hangs in the air on his back with his arms
# wide open, curls up, goes over backwards on the way down and lands low in front of the pool: one foot ahead, one fist on the water. He looks up and stands up.
# Floor (0) = the water he lands on, the pool: middle 5.35 behind that spot, radius 4.05 (6.6 while he flies). 60 fps. Same tools as emerge10.py (the climb).
import math, bpy, air8 as B, r6lib as A, emerge10 as E
from mathutils import Vector, Matrix
STAND = E.STAND
END, OUT, OPEN, TOP, CURL, LAND, LOOK, UP = 300, 18, 96, 148, 160, 216, 246, 284
def com(f):
    """his centre of mass: shot out fast, slower and slower to the top, then he simply falls"""
    if f <= OUT: z = [-3.95, -3.35][0] + .6 * B.sm(f / OUT)
    elif f <= TOP: u = (f - OUT) / (TOP - OUT); z = -3.35 + 17.2 * (1 - (1 - u) ** 2.7)
    else: g = 2 * (13.85 - 1.49) / ((LAND - TOP) / 60) ** 2; z = 13.85 - .5 * g * ((f - TOP) / 60) ** 2
    return Vector((.10 * math.sin(math.pi * B.sm((f - 40) / 170)) * 2, -5.35 + 5.62 * B.sm((f - 44) / (LAND - 44)), z))
def flight():
    t = E.take("SpinFlight", END); t.HIPS = False; S = STAND; z = lambda v: ("abs", v)
    # ---- the body. lean: - = back (one time round = -360), turn: round his own length
    t.chest([(0, (5, -500, 0)), (14, (5, -494, 0)), (24, (4, -440, 1)), (40, (1, -306, 2)), (56, (-5, -176, 2)), (72, (-17, -78, 1)), (86, (-34, -24, 0)), (OPEN + 6, (-48, 6, -3)), (124, (-58, 5, -6)), (TOP - 2, (-60, -5, 4)), (CURL, (-64, -4, 3)),
             (171, (-104, -3, 1)), (182, (-176, -5, 1)), (194, (-250, -4, 1)), (205, (-297, -2, 1)), (LAND, (-318, 4, 2)), (LAND + 6, (-306, 9, 4)), (LAND + 18, (-309, 9, 4)), (LOOK, (-314, 7, 3)), (262, (-334, 2, 1)), (276, (-355, 0, 0)), (UP + 4, (-363, 0, 0)), (END, (-359, 0, 0))])
    K = []
    for f in range(0, LAND + 1, 2): p = com(f) + t.Rot(f) @ Vector((0, 0, .55)); K.append((f, (p.x, p.y, z(p.z)), "auto"))
    t.hips(K[:-1] + [(LAND, (.02, .64, z(1.90)), "hit"), (LAND + 5, (.02, .70, z(1.66))), (LAND + 16, (.02, .68, z(1.76))), (LOOK, (.02, .64, z(1.82))), (260, (.03, .42, z(2.30))), (274, (.02, .12, z(2.86))), (UP + 4, (0, 0, z(3.0))), (END, (0, 0, z(3.0)))])
    # ---- legs: together and straight behind him, one knee ahead when he opens, pulled in for the turn, reaching for the water
    down = {"R": (1.12, -1.40, 0, -14), "L": (-1.16, 1.22, 0, 12)}
    body = {"R": [(0, (.02, .02, -1, 2.0)), (40, (-.05, .01, -1, 2.0)), (66, (-.18, .02, -1, 2.0)), (84, (.10, .06, -1, 2.0)), (104, (.66, .14, -.77, 1.96)), (128, (.42, .20, -.90, 1.98)), (TOP + 4, (-.02, .20, -.98, 2.0)), (166, (.44, .14, -.88, 1.96)), (178, (.93, .10, -.36, 1.88)), (190, (.80, .12, -.58, 1.9)), (202, (.18, .22, -.96, 2.0))],
            "L": [(0, (-.03, -.02, -1, 2.0)), (40, (-.10, -.01, -1, 2.0)), (66, (-.28, -.02, -.96, 2.0)), (84, (-.40, -.05, -.92, 2.0)), (104, (-.50, -.10, -.86, 2.0)), (128, (-.24, -.16, -.95, 2.0)), (TOP + 4, (.16, -.18, -.97, 2.0)), (168, (.52, -.12, -.84, 1.95)), (180, (.90, -.10, -.42, 1.88)), (192, (.93, -.14, -.34, 1.9)), (204, (.86, -.24, -.46, 1.97))]}
    ground = {"R": [(LAND, down["R"]), (252, down["R"], "load"), (262, (.80, -.66, .20, -6)), (272, S["fR"], "hold"), (END, S["fR"])], "L": [(LAND, down["L"]), (266, down["L"], "load"), (274, (-.78, .50, .13, 4)), (UP, S["fL"], "hold"), (END, S["fL"])]}
    for Sd in "RL":
        s = .5 if Sd == "R" else -.5; hip = lambda f: t.Pos(f) + t.Rot(f) @ Vector((s, 0, -1)); P = Vector(down[Sd][:3]); v = t.Rot(LAND).transposed() @ (P - hip(LAND)); n = v.length
        fn = B.curve(body[Sd] + [(LAND, (v.y / n, v.x / n, v.z / n, n))]); L, X, Y, Z = [], [], [], []
        for f in range(0, LAND, 2):
            q = fn(f); d = t.Rot(f) @ Vector((q[1], q[0], q[2])).normalized(); p = hip(f) + d * q[3]; L.append((f, (p.x, p.y, p.z), "auto")); e = t.eul_at(f); w = B.sm((LAND - f) / 10)
            X.append((f, 2 * math.pi + (e[0] - 2 * math.pi) * w if f > TOP else e[0], "auto")); Y.append((f, e[1] * w, "auto")); Z.append((f, math.radians(down[Sd][3]) * (1 - w) + e[2] * w, "auto"))
        g = ground[Sd]; t.track("foot" + Sd, "location", L + [(k[0], k[1][:3], *k[2:]) for k in g]); G = [(k[0], k[2] if len(k) > 2 else "auto") for k in g]
        t.put("foot" + Sd, "rotation_euler", 0, X + [(f, 2 * math.pi, h) for f, h in G]); t.put("foot" + Sd, "rotation_euler", 1, Y + [(f, 0, h) for f, h in G]); t.put("foot" + Sd, "rotation_euler", 2, Z + [(k[0], math.radians(k[1][3]), h) for k, (_, h) in zip(g, G)])
        t.air[Sd] = set(range(0, LAND))
    E.fit(t, LAND, 5, sink=.06)
    # ---- arms. The right one is out of the water before the rest of him (its shoulder is let go under the surface, nobody sees that)
    t.elbow("R", [(0, (.62, -5.30, -2.30)), (8, (.62, -5.30, -.66)), (OUT, (.62, -5.30, -.50)), (27, None), (END, None)])
    R = [(24, (.04, .06, 1, .10)), (44, (.03, .08, 1, .08)), (62, (.06, .12, 1, .05)), (78, (.18, .52, .84, .02)), (92, (.02, .90, .44, .0)), (108, (-.26, .97, -.02, .0)), (130, (-.30, .93, .20, .0)), (TOP, (-.16, .84, .52, .0)), (157, (.10, .66, .74, .0)), (166, (.62, .52, .56, .0)), (176, (.90, .34, -.22, .0)), (189, (.90, .30, -.32, .0)), (202, (.70, .46, -.55, .02))]
    Lk = [(0, (.05, -.06, -1, 0)), (30, (-.10, -.06, -1, 0)), (56, (-.14, -.12, -.97, .0)), (76, (-.10, -.66, -.74, .0)), (92, (-.06, -.98, -.10, .0)), (108, (-.26, -.96, -.08, .0)), (132, (-.32, -.93, .16, .0)), (TOP + 1, (-.18, -.86, .48, .0)), (158, (.08, -.68, .72, .0)), (167, (.60, -.54, .56, .0)), (177, (.88, -.38, -.24, .0)), (190, (.80, -.52, -.24, .0)), (203, (.20, -.92, .28, .02))]
    fist = Vector((1.30, 1.38, .02)); at = lambda S_, f, room: (lambda d: (f, ("at", *(t.shoulder(S_, f) + d * (A.FIST + room[3])))))(Vector((room[1], room[0], room[2])).normalized())
    def end(S_, f, P): v = t.Rot(f).transposed() @ (P - t.shoulder(S_, f)); n = v.length; return (f, (v.y / n, v.x / n, v.z / n, n - A.FIST))
    r = t.carried("R", 24, LAND, R + [end("R", LAND, fist)]); l0 = t.shoulder("L", LAND) + Vector((-.66, -.52, .56)).normalized() * (A.FIST + .06); l = t.carried("L", 0, LAND, Lk + [end("L", LAND, l0)])
    t.hand("R", [(0, ("at", .62, -5.30, -.55)), (8, ("at", .62, -5.26, 1.26)), (OUT, ("at", .62, -5.24, 1.42), "load")] + r[:-1] + [(LAND, ("at", *fist), "hit"), (LAND + 6, ("at", *fist)), (250, ("at", *fist), "load"), at("R", 262, (.42, .30, -.86, .08)), at("R", 276, (-.05, .16, -1, .0)), (END, S["R"])])
    t.hand("L", l[:-1] + [(LAND, ("at", *l0), "go"), at("L", LAND + 8, (-.80, -.62, .28, .08)), at("L", 236, (-.70, -.74, .02, .05)), at("L", 254, (-.42, -.62, -.66, .02)), at("L", 270, (.10, -.24, -.97, .0)), (END, S["L"])])
    # ---- head: along the arm on the way up, at the camera above him while he hangs there, chin in for the turn, down with the blow, then up at us
    t.head([(LAND, (-300, 6, 2)), (LAND + 7, (-280, 8, 3)), (232, (-296, 6, 2)), (LOOK, (-350, -26, 0), "auto"), (264, (-356, -14, 0)), (UP, (-361, 0, 0)), (END, (-360, 0, 0))],
           air=[(-3, LAND, [(0, (-14, 0, 0)), (30, (-20, 4, 0)), (60, (-10, 8, 0)), (84, (-20, 4, 0)), (108, (-30, 0, 2)), (136, (-30, -4, -2)), (TOP, (-24, 0, 0)), (166, (14, 0, 0)), (180, (30, 0, 0)), (196, (14, 0, 0)), (LAND, (18, 2, 0))])])
    t.mark(out=OUT, open=OPEN, top=TOP, curl=CURL, land=LAND, look=LOOK, up=UP)
    return t, [0, END], [OUT, OPEN, TOP, CURL, LAND, LOOK, UP], (END,), ["out", "open", "top", "curl", "land", "look", "up"], [("hand", 10), ("OUT", 20), ("drill", 34), ("drill", 50), ("opens", 78), ("OPEN", 96), ("hangs", 124), ("TOP", 148), ("curls", 168), ("over", 182), ("over", 194), ("reaches", 206), ("LAND", 216), ("low", 224), ("LOOK", 246), ("up", 262), ("STAND", 284)]
CLIPS = [flight]; OPT = {"SpinFlight": "free = true, lockLegs = true, fadeIn = 0.001, fadeOut = 0.4"}
def post(name, rows):
    import calm; w = calm.split(rows); return calm.join(calm.soften(w, 1.6, stand=dict(rarm=((LAND, 250),), rleg=((LAND, 252), (272, END)), lleg=((LAND, 266), (UP, END)))))
