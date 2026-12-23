# FLAME ARROW v10 (2026-12-23, user: "he still looks very stiff in that animation", "drawing out that animation", "i like how the forming looks").
# v9 (fuga8.py) kept his chest upright like a post and let only the arms work. Now every part of the ritual has a line of action, and it runs through the whole
# body: he bows over the first flame, arches back under the raised arm, folds over the ember, is pushed open by the ball as it grows, puts all of his weight on
# it, stretches the rope from foot to fist, lifts it over his head and draws it down into the shot (the way of the Japanese archer: raise, draw, hold, open).
# Still Rule 21: one step, no bobbing, no rocking to and fro: each bend happens once, slowly, and has a reason. The fire is the same, only later (WARP).
#   0.0 bows over the fist  0.4 it burns, ribbon  1.0 arm up, arched, one step in  1.73 the palm comes down  1.7-4.0 the ball opens him up  4.2-4.7 crushed
#   5.1 rope  5.8 over his head  6.3 the arrow is there  6.3-7.2 he draws  7.2 lets go
import air8 as B, r6lib as A, math
S = dict(chest=(-1, -12, -3), hips=(.05, -.02, .13), R=(.02, .19, -1, -.02), L=(.15, -.15, -1, -.02), fR=(.56, -.22, 0, -20), fL=(-.52, .20, 0, 4), head=(-3, 0, 3))
IGNITE, CLAP, FULL, CRUSH, SNAP, ROPE, HOLD, RAISE, NOCK, REL = 22, 104, 240, 252, 282, 306, 322, 350, 378, 432
END = REL + 84; CUTS = [0, END]; HITS = [CLAP, REL]; LIMBS = ("rarm", "rarm"); EXITS = (REL + 62,)
WARP = [(0, 0), (66, 66), (84, 91), (89, 97), (96, CLAP), (216, FULL), (226, CRUSH), (252, SNAP), (272, ROPE), (284, HOLD), (322, NOCK), (366, REL), (436, END)]          # frame of v9 -> frame of v10, for everything the fire is keyed on
def warp(f):
    for (a, x), (b, y) in zip(WARP, WARP[1:]):
        if f <= b: return x + (f - a) / (b - a) * (y - x)
    return END + f - 436
RAD = [(CLAP, .16), (warp(106), .26), (warp(150), .80), (warp(190), 1.52), (FULL, 1.94), (CRUSH, 2.00), (warp(238), 1.64), (SNAP, .28)]          # the ball: radius in studs (FugaForge draws the same numbers)
rad = B.curve(RAD)
def ball(f): return .78 + rad(f), -.12 + .26 * B.sm((f - warp(110)) / (FULL - warp(110))) - .14 * B.sm((f - CRUSH) / 27.7)          # its middle, seen from his chest: studs in front, studs up
def make(name="Flame"):
    A.build(name); t = B.Take(name, END); t.TURN = 8
    t.chest([(0, S["chest"]), (10, (5, -20, 1)), (21, (9, -31, 3), "hold"), (38, (1, -8, -4)), (56, (-6, 11, -8)), (78, (-11, 16, -9)), (97, (-14, 17, -7), "load"), (CLAP, (18, -12, 4), "hit"), (122, (18, -16, 4), "hold"),
             (170, (8, -23, 1)), (208, (-3, -31, -3)), (FULL, (-10, -37, -6)), (CRUSH, (-12, -39, -7), "load"), (SNAP, (20, -30, 3), "hit"), (292, (20, -30, 3), "hold"),
             (ROPE, (3, -45, -7)), (HOLD, (-5, -52, -10), "hold"), (RAISE, (-11, -70, -6)), (NOCK, (-3, -84, 0)), (404, (-6, -87, 1)), (REL, (-10, -90, 2), "load"),
             (REL + 5, (9, -95, -2), "hit"), (REL + 22, (8, -93, -2), "hold"), (REL + 46, (2, -74, -3)), (REL + 62, (-1, -32, -3)), (END, S["chest"])], lead=(0, -2, 2))
    IN = (-.56, 2.02, 0, -34); BK = (.62, -.62, 0, -26)          # the one step: the left foot, towards the enemy. The crush pushes the back foot out a little: he braces
    gR = [(0, S["fR"], "hold"), (SNAP - 3, S["fR"], "load"), (SNAP + 9, BK, "hold"), (REL, BK, "load"), (REL + 12, S["fR"], "hold"), (END, S["fR"])]
    gL = [(0, S["fL"], "hold"), (62, S["fL"], "load"), (76, (-.56, 1.10, .06, -14)), (90, IN, "hold"), (REL + 40, IN, "load"), (REL + 51, (-.56, 1.12, .06, -14)), (REL + 62, S["fL"], "hold"), (END, S["fL"])]
    t.feet("R", gR); t.feet("L", gL)
    t.hips([(0, S["hips"]), (21, (.05, -.04, .14)), (62, (.05, .02, .05), "load"), (76, (.05, .44, .05)), (92, (.04, .86, .02), "hold"), (CLAP, (.04, 1.00, .30), "hit"), (122, (.04, 1.00, .34), "hold"), (FULL, (.04, .84, .02)), (CRUSH, (.04, .82, .02), "load"),
            (SNAP, (.04, .92, .34), "hit"), (292, (.04, .90, .34), "hold"), (HOLD, (.04, .74, .20)), (RAISE, (.04, .74, .04)), (NOCK, (.04, .70, .22)), (REL, (.04, .62, .26), "load"), (REL + 6, (.04, .86, .20)), (REL + 22, (.04, .88, .20), "hold"),
            (REL + 40, (.04, .80, .12), "load"), (REL + 62, (.05, .02, .12), "hold"), (END, S["hips"])], ends=(6, 8))
    def body(f, x, y, z): p = t.Pos(f) + t.Rot(f) @ A.Vector((x, y, z)); return ("at", p.x, p.y, p.z)          # a point that goes with the chest
    def near(f, x, y, z): p = t.Pos(f); return ("at", p.x + x, p.y + y, z)          # a point that goes with him, but does not turn with the chest
    side = B.curve([(CLAP, 4), (warp(130), 14), (warp(180), 40), (FULL, 62), (CRUSH, 74), (warp(238), 90), (SNAP, 90)])          # where the hands lie: 0 = right on top, left underneath; 90 = right and left of it
    def palms(f):          # small: the fire is between the palms. Big: it floats before him and they lie on his side of it. They only ever move apart
        r = rad(f) + .10; y, z = ball(f); big = B.sm((rad(f) - .3) / 1.2); back = r * (.10 + .64 * big); w = math.sqrt(max(.01, r * r - back * back)); a = math.radians(side(f)); x, h = w * math.sin(a) + .10 * math.cos(a), w * math.cos(a)
        return body(f, x, y - back, z + h), body(f, -x, y - back - .10 * big, z - h * (1 - .18 * big))
    F = [CLAP, 110, 122, 136, 152, 168, 184, 200, 216, 228, FULL]; G = [CRUSH, 262, 272, SNAP]; how = {CLAP: "hit", CRUSH: "load", SNAP: "hit"}
    KR = [(f, palms(f)[0], how.get(f, "auto")) for f in F + G]; KL = [(f, palms(f)[1], how.get(f, "auto")) for f in F + G]
    # the left fist keeps the path of the first version in frames 20-66: the ribbon of fire (MoveFX.Fire.Whip) is drawn for it
    t.hand("L", [(0, S["L"]), (8, ("at", -.70, 1.20, 2.50)), (15, ("at", .10, 1.44, 3.02)), (20, ("at", .50, 1.38, 3.36), "hold"), (24.6, ("at", .42, 1.46, 3.20)), (29, ("at", -.05, 1.62, 2.55), "drive"), (34, ("at", -1.42, 1.32, 2.32), "drive"), (38, ("at", -2.15, .66, 2.46)), (45, ("at", -2.58, .16, 2.66)), (55, ("at", -2.56, -.02, 2.60)),
                 (67, ("at", -2.40, .16, 2.30)), (80, near(80, -1.86, .96, 2.02)), (95, body(95, -.24, 1.14, -.46), "hold")] + KL +
           [(290, body(290, -.42, 1.06, -.16), "load"), (297, body(297, -1.04, 1.08, -.54), "drive"), (ROPE - 1, body(ROPE - 1, -1.68, .92, -.86)), (HOLD - 4, body(HOLD - 4, -1.80, .80, -.94), "hold"),
            (336, near(336, -.80, 1.86, 3.84)), (RAISE + 2, near(RAISE + 2, -.22, 2.02, 4.94)), (366, near(366, .16, 2.78, 4.36)), (NOCK, near(NOCK, .28, 3.06, 3.58)), (404, near(404, .30, 3.14, 3.64)), (REL, near(REL, .32, 3.20, 3.70), "load"),
            (REL + 4, near(REL + 4, .24, 2.98, 4.10), "hit"), (REL + 20, near(REL + 20, .20, 3.02, 3.86), "hold"), (REL + 42, near(REL + 42, .06, 2.78, 3.40)), (REL + 56, near(REL + 56, -.62, 1.88, 2.70)), (REL + 70, near(REL + 70, -1.26, .80, 2.12)), (END, S["L"])])
    t.hand("R", [(0, S["R"]), (13, ("at", 1.72, -.46, 2.12)), (26, ("at", 1.62, -.72, 2.12), "hold"), (47, near(47, 2.18, -.56, 2.10)), (60, near(60, 2.80, -.24, 2.70)), (71, near(71, 2.90, -.16, 3.92)), (82, near(82, 2.46, -.42, 4.86)), (92, near(92, 2.06, -.72, 5.12)), (97, near(97, 2.00, -.80, 5.14), "load"), (101, near(101, 1.62, .90, 4.64), "drive")] + KR +
           [(290, body(290, .42, 1.08, .16), "load"), (298, body(298, .86, 1.12, .92), "drive"), (ROPE + 2, body(ROPE + 2, 1.42, .94, 1.76)), (HOLD, body(HOLD, 1.58, .82, 1.90), "hold"),
            (338, near(338, 1.24, .30, 4.72)), (RAISE + 5, near(RAISE + 5, .96, -.42, 4.84)), (368, near(368, 1.06, .10, 4.14)), (NOCK + 4, near(NOCK + 4, 1.06, .34, 3.70)), (408, near(408, 1.02, -.04, 3.70)), (REL, near(REL, .98, -.40, 3.76), "load"),
            (REL + 2, near(REL + 2, 1.76, -1.30, 3.62), "drive"), (REL + 6, near(REL + 6, 1.10, -2.74, 3.30), "hit"), (REL + 26, near(REL + 26, 1.10, -2.66, 2.72), "hold"), (REL + 46, near(REL + 46, 1.22, -2.24, 2.16)), (REL + 64, near(REL + 64, 1.58, -.86, 1.96)), (END, S["R"])])
    t.calm("R", [(72, 108, 200)], step=1, short=True)
    # the head: his eyes go first, the chest follows
    t.head([(0, S["head"]), (16, (11, -12, 1), "hold"), (36, (3, 5, -1)), (58, (-4, 3, 0)), (92, (-7, 1, 1), "hold"), (CLAP + 3, (15, -5, 1)), (126, (17, -6, 1), "hold"), (200, (4, -5, 0)), (FULL - 6, (-5, -4, -1)), (CRUSH, (-6, -4, -1), "hold"), (SNAP + 2, (15, -5, 1)), (292, (14, -6, 1), "hold"),
            (HOLD - 6, (-2, -7, -1)), (RAISE - 4, (-9, -5, 0)), (NOCK - 6, (0, -5, 4)), (REL, (1, -6, 6), "load"), (REL + 7, (-3, -3, 3)), (REL + 24, (-4, -2, 4), "hold"), (REL + 50, (-4, 0, 4)), (END, S["head"])])
    t.mark(ignite=IGNITE, clap=CLAP, full=FULL, crush=CRUSH, snap=SNAP, rope=ROPE, nock=NOCK, release=REL); return t
POSES = [("start", 0), ("bow", 14), ("ignite", 22), ("sweep", 36), ("open", 50), ("swing", 62), ("step", 76), ("arch", 95), ("fall", 101), ("CLAP", 104), ("ember", 118), ("grow", 150), ("grow", 180), ("grow", 210), ("GIANT", 240), ("back", 252), ("press", 268), ("SNAP", 282), ("pull", 298), ("ROPE", 312), ("lift", 336), ("RAISE", 352), ("draw", 366), ("NOCK", 380), ("aim", 408), ("full", 431), ("RELEASE", 435), ("open", 442), ("rest", 458), ("step", 482), ("home", 494), ("end", 516)]
