# FLAME ARROW v9 (2026-12-22, user: "slow and mythical, like he is forming a giant ball of death aimed at his greatest enemy", "make sure he is balanced",
# "a weird little leprechaun dance whenever he forms stuff": Rule 21). The hands still come from the three clips, but it is a ritual now, not a combo:
#   0.0 the fist comes up   0.4 it burns, he draws the ribbon of fire round himself, the other arm goes up, he steps in   1.6 that palm comes down on it
#   1.6 - 3.6 palm over palm, the fire grows into a giant ball and pushes his hands apart   3.8 - 4.2 he crushes it down to a point
#   4.5 pulled out into a rope   5.4 the rope is an arrow   6.1 he lets go
# ONE step, then both feet stay where they are until after the shot. The body goes down twice (slam, crush) and otherwise only rises, slowly.
# balance8.py, dance8.py and legs8.py measure it. 60 fps. The left hand keeps the path of the first version in frames 20-66: the ribbon of fire
# (MoveFX.Fire.Whip) is drawn for it.
import air8 as B, r6lib as A, math
S = dict(chest=(-1, -12, -3), hips=(.05, -.02, .13), R=(.02, .19, -1, -.02), L=(.15, -.15, -1, -.02), fR=(.56, -.22, 0, -20), fL=(-.52, .20, 0, 4), head=(-3, 0, 3))
IGNITE, CLAP, FULL, CRUSH, SNAP, ROPE, HOLD, NOCK, REL = 22, 96, 216, 226, 252, 272, 284, 322, 366
END = REL + 70; CUTS = [0, END]; HITS = [CLAP, REL]; LIMBS = ("rarm", "rarm"); EXITS = (REL + 52,)
RAD = [(CLAP, .16), (106, .26), (150, .80), (190, 1.52), (FULL, 1.94), (CRUSH, 2.00), (238, 1.64), (SNAP, .28)]          # the ball: radius in studs (FugaForge draws the same numbers)
rad = B.curve(RAD)
def ball(f): return .78 + rad(f), -.12 + .26 * B.sm((f - 110) / 106) - .14 * B.sm((f - CRUSH) / 24)          # its middle, seen from his chest: studs in front, studs up
def make():
    A.build("Flame"); t = B.Take("Flame", END); t.TURN = 8
    # one slow turn away from the enemy, never back until he shoots. He does not tilt, and when he leans it is over his own feet
    t.chest([(0, S["chest"]), (10, (0, -20, -2)), (21, (2, -30, -2), "hold"), (38, (0, -8, -1)), (54, (-2, 11, 0)), (74, (-3, 13, 0)), (89, (-5, 11, 0), "load"), (CLAP, (7, -12, 0), "hit"), (110, (8, -16, 0), "hold"), (FULL, (0, -30, 0)), (CRUSH, (0, -31, 0), "load"),
             (SNAP, (8, -34, 0), "hit"), (260, (8, -34, 0), "hold"), (ROPE, (3, -35, -1)), (HOLD, (2, -36, -1), "hold"), (NOCK, (2, -78, 0), "hold"), (REL - 2, (0, -83, 0)), (REL, (0, -83, 0), "load"), (REL + 5, (-6, -90, 0), "hit"), (REL + 18, (-5, -88, 0), "hold"), (REL + 34, (-4, -80, 0)), (REL + 52, (-2, -30, -2)), (END, S["chest"])], lead=(0, -1, 0))
    IN = (-.52, 1.94, 0, -34)          # the one step: the left foot, towards the enemy
    gR = [(0, S["fR"], "hold"), (END, S["fR"])]
    gL = [(0, S["fL"], "hold"), (60, S["fL"], "load"), (72, (-.54, 1.02, .10, -14)), (84, IN, "hold"), (REL + 34, IN, "load"), (REL + 43, (-.54, 1.06, .10, -14)), (REL + 52, S["fL"], "hold"), (END, S["fL"])]
    t.feet("R", gR); t.feet("L", gL)
    t.hips([(0, S["hips"]), (21, (.05, -.04, .10)), (60, (.05, .02, .05), "load"), (72, (.05, .42, .05)), (87, (.04, .86, .02), "hold"), (CLAP, (.04, .88, .28), "hit"), (110, (.04, .88, .30), "hold"), (FULL, (.04, .84, .04)), (CRUSH, (.04, .84, .04), "load"), (SNAP, (.04, .90, .28), "hit"), (262, (.04, .90, .28), "hold"),
            (NOCK, (.04, .86, .24)), (REL, (.04, .84, .24), "load"), (REL + 6, (.04, .80, .20)), (REL + 18, (.04, .80, .20), "hold"), (REL + 34, (.04, .76, .14), "load"), (REL + 52, (.05, .02, .12), "hold"), (END, S["hips"])], ends=(6, 8))
    def body(f, x, y, z): p = t.Pos(f) + t.Rot(f) @ A.Vector((x, y, z)); return ("at", p.x, p.y, p.z)          # a point that goes with the chest
    def near(f, x, y, z): p = t.Pos(f); return ("at", p.x + x, p.y + y, z)          # a point that goes with him, but does not turn with the chest
    side = B.curve([(CLAP, 4), (130, 14), (180, 40), (FULL, 62), (CRUSH, 74), (238, 90), (SNAP, 90)])          # where the hands lie: 0 = right on top, left underneath; 90 = right and left of it
    def palms(f):          # small: the fire is between the palms. Big: it floats before him and they lie on his side of it. They only ever move apart
        r = rad(f) + .10; y, z = ball(f); big = B.sm((rad(f) - .3) / 1.2); back = r * (.10 + .64 * big); w = math.sqrt(max(.01, r * r - back * back)); a = math.radians(side(f)); x, h = w * math.sin(a) + .10 * math.cos(a), w * math.cos(a)
        return body(f, x, y - back, z + h), body(f, -x, y - back - .10 * big, z - h * (1 - .18 * big))
    F = [CLAP, 104, 116, 130, 145, 160, 175, 190, 204, FULL]; R, L = zip(*(palms(f) for f in F)); g = [(f, *palms(f)) for f in (CRUSH, 234, 243, SNAP)]
    how = {CLAP: "hit", CRUSH: "load", SNAP: "hit"}
    KR = [(f, p, how.get(f, "auto")) for f, p in zip(F, R)] + [(f, p, how.get(f, "auto")) for f, p, _ in g]; KL = [(f, p, how.get(f, "auto")) for f, p in zip(F, L)] + [(f, p, how.get(f, "auto")) for f, _, p in g]
    t.hand("L", [(0, S["L"]), (8, ("at", -.70, 1.20, 2.50)), (15, ("at", .10, 1.44, 3.02)), (20, ("at", .50, 1.38, 3.36), "hold"), (24.6, ("at", .42, 1.46, 3.20)), (29, ("at", -.05, 1.62, 2.55), "drive"), (34, ("at", -1.42, 1.32, 2.32), "drive"), (38, ("at", -2.15, .66, 2.46)), (45, ("at", -2.58, .16, 2.66)), (55, ("at", -2.56, -.02, 2.60)),
                 (66, ("at", -2.34, .10, 2.34)), (76, near(76, -1.70, .92, 2.14)), (87, body(87, -.20, 1.12, -.46), "hold")] + KL +
           [(260, body(260, -.42, 1.06, -.16), "load"), (266, body(266, -1.02, 1.08, -.52), "drive"), (ROPE, body(ROPE, -1.64, .94, -.82)), (HOLD, body(HOLD, -1.74, .86, -.88), "hold"),
            (300, near(300, -.36, 2.34, 2.92)), (312, near(312, .12, 2.90, 3.40)), (NOCK, near(NOCK, .28, 3.10, 3.60), "hold"), (REL - 2, near(REL - 2, .32, 3.17, 3.64)), (REL, near(REL, .32, 3.17, 3.64), "load"), (REL + 3, near(REL + 3, .26, 3.03, 3.94), "hit"), (REL + 16, near(REL + 16, .22, 3.05, 3.84), "hold"), (REL + 34, near(REL + 34, .12, 2.90, 3.64)), (REL + 46, near(REL + 46, -.56, 2.00, 2.84)), (REL + 58, near(REL + 58, -1.24, .84, 2.12)), (END, S["L"])])
    t.hand("R", [(0, S["R"]), (12, ("at", 1.72, -.46, 2.12)), (24, ("at", 1.62, -.72, 2.12), "hold"), (46, near(46, 2.16, -.52, 2.10)), (58, near(58, 2.78, -.10, 2.80)), (67, near(67, 2.86, .10, 4.02)), (76, near(76, 2.44, -.16, 4.98)), (84, near(84, 2.08, -.46, 5.30)), (89, near(89, 2.02, -.54, 5.32), "load"), (93, near(93, 1.62, .96, 4.72), "drive")] + KR +
           [(260, body(260, .42, 1.08, .16), "load"), (266, body(266, .84, 1.12, .92), "drive"), (ROPE, body(ROPE, 1.40, .96, 1.74)), (HOLD, body(HOLD, 1.50, .90, 1.84), "hold"),
            (300, near(300, 1.12, 1.34, 3.98)), (312, near(312, 1.12, .70, 3.70)), (NOCK, near(NOCK, 1.02, .14, 3.62), "hold"), (REL - 2, near(REL - 2, .98, -.28, 3.70)), (REL, near(REL, .98, -.28, 3.70), "load"), (REL + 2, near(REL + 2, 1.76, -1.24, 3.40), "drive"), (REL + 5, near(REL + 5, 1.24, -2.70, 2.66), "hit"), (REL + 18, near(REL + 18, 1.16, -2.58, 2.24), "hold"), (REL + 34, near(REL + 34, 1.22, -2.26, 2.06)), (REL + 52, near(REL + 52, 1.58, -.90, 1.96)), (END, S["R"])])
    t.calm("R", [(66, 100, 190)], step=1, short=True)
    # the head: level, his eyes never leave them
    t.head([(0, S["head"]), (20, (1, -4, 1), "hold"), (54, (-2, 2, 1)), (89, (-3, 2, 1), "hold"), (CLAP + 3, (2, -3, 0)), (112, (3, -4, 0), "hold"), (FULL, (-2, -4, 1)), (CRUSH, (-2, -4, 1), "hold"), (SNAP + 2, (2, -5, 1)), (HOLD, (1, -4, 2)), (NOCK, (0, -5, 4), "hold"), (REL - 2, (0, -6, 6)), (REL, (0, -6, 6), "load"), (REL + 6, (-4, -2, 4)), (REL + 18, (-4, -1, 4), "hold"), (REL + 40, (-4, 0, 4)), (END, S["head"])])
    t.mark(ignite=IGNITE, clap=CLAP, full=FULL, crush=CRUSH, snap=SNAP, rope=ROPE, nock=NOCK, release=REL); return t
POSES = [("start", 0), ("gather", 12), ("ignite", 22), ("sweep", 34), ("hip", 46), ("swing", 58), ("step", 70), ("top", 86), ("fall", 92), ("CLAP", 96), ("ember", 110), ("grow", 135), ("grow", 160), ("grow", 188), ("GIANT", 216), ("grip", 228), ("press", 240), ("SNAP", 252), ("pull", 265), ("ROPE", 278), ("turn", 298), ("draw", 310), ("NOCK", 322), ("aim", 350), ("RELEASE", 369), ("line", 380), ("rest", 398), ("step", 410), ("back", 420), ("end", 436)]
