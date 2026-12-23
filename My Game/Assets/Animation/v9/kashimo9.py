# HAJIME KASHIMO (2026-12-23): hybrid fighter, lightning and a staff. Quick and wiry: short wind-ups, long lines from the back foot to the hand, hands that
# whip instead of push. He enjoys it: nothing is guarded, the free arm always flies.
import air8 as B, r6lib as A, math
from ryu9 import N, take, shiver, mix
def bolt():
    """1: one arm shoots up, the whole right side with it, and comes down like a whip. Fires at frame 18"""
    E = 58; F = 18; t = take("KashimoBolt", E)
    t.chest([(0, N["chest"]), (10, (-13, -22, -9), "load"), (F, (22, 24, 7), "hit"), (F + 7, (24, 30, 6), "hold"), (F + 18, (12, 14, 2)), (F + 30, (3, 2, 0)), (E, N["chest"])], lead=(0, -2, 1))
    t.feet("L", [(0, N["fL"], "hold"), (8, N["fL"], "load"), (13, (-.52, .62, .10, 6)), (17, (-.52, 1.02, 0, 8), "hold"), (F + 20, (-.52, 1.02, 0, 8), "load"), (F + 27, (-.52, .48, .07, 6)), (F + 33, N["fL"], "hold"), (E, N["fL"])])
    t.feet("R", [(0, N["fR"], "hold"), (2, N["fR"], "load"), (8, (.60, -.52, 0, -34), "hold"), (13, (.60, -.52, 0, -34), "load"), (F + 3, (.60, -.46, 0, -14), "hold"), (F + 24, (.60, -.46, 0, -14), "load"), (F + 31, N["fR"], "hold"), (E, N["fR"])])
    t.hips([(0, N["hips"]), (9, (.14, -.30, .10), "load"), (F, (-.02, .48, .14), "hit"), (F + 8, (-.02, .52, .18), "hold"), (F + 26, (.0, .14, .08)), (E, N["hips"])])
    t.hand("R", [(0, N["R"]), (5, (.52, .56, .10, .02)), (11, (-.06, .30, .95, .16), "load"), (15, (.62, .16, .77, .16), "drive"), (F, (1, .02, .02, .34), "hit"), (F + 8, (.92, -.06, -.36, .22)), (F + 19, (.50, .06, -.86, .04)), (F + 30, (.12, .14, -.98, 0)), (E, N["R"])])
    t.hand("L", [(0, N["L"]), (10, (.60, -.42, -.58, .0), "load"), (F + 2, (-.66, -.60, -.36, .06), "hit"), (F + 10, (-.56, -.66, -.46, .03)), (F + 23, (.02, -.36, -.93, 0)), (E, N["L"])])
    t.head([(0, N["head"]), (9, (-10, -6, -4), "load"), (F, (8, 3, 2), "hit"), (F + 9, (6, 4, 2)), (F + 28, (0, 1, 1)), (E, N["head"])])
    t.calm("R", [(6, F + 1, F + 26)], step=1, short=True)
    t.mark(fire=F); return t, [0, E], [F], (E,), ["fire"], [("start", 0), ("up", 6), ("REACH", 11), ("whip", 15), ("FIRE", 18), ("line", 24), ("back", 36), ("end", 58)]
def wave():
    """2: pulls it out of the ground with both arms, one knee comes up, the stamp sends it off. Fires at frame 31"""
    E = 84; F = 31; t = take("KashimoWave", E); t.TURN = 30
    t.chest([(0, N["chest"]), (12, (34, -6, 2), "hold"), (17, (35, -7, 2), "load"), (26, (-14, -10, -3), "load"), (F, (31, 4, 2), "hit"), (F + 6, (36, 6, 2), "hold"), (F + 22, (22, 3, 1)), (F + 38, (4, 0, 0)), (E, N["chest"])], lead=(0, -1, 1))
    gL = [(0, N["fL"], "hold"), (4, N["fL"], "load"), (9, (-.78, .08, 0, 12), "hold"), (F + 24, (-.78, .08, 0, 12), "load"), (F + 33, N["fL"], "hold"), (E, N["fL"])]
    gR = [(0, N["fR"], "hold"), (17, N["fR"], "load"), (F, (.66, 1.12, 0, -6), "hit"), (F + 26, (.66, 1.12, 0, -6), "load"), (F + 34, (.60, .46, .08, -6)), (F + 41, N["fR"], "hold"), (E, N["fR"])]
    knee = [(17, F, [(22, (.42, .08, -.90, 1.95)), (27, (.90, .10, -.34, 2.02))])]          # R6 has no knee: the whole leg swings up in front of him
    t.feet("L", gL); t.feet("R", gR, knee)
    t.hips([(0, N["hips"]), (12, (-.04, -.10, .22), "hold"), (18, (-.06, -.10, .24), "load"), (26, (-.34, .06, .02), "load"), (F, (.02, .62, .20), "hit"), (F + 7, (.02, .66, .28), "hold"), (F + 24, (.02, .50, .18)), (F + 42, (.0, .04, .05)), (E, N["hips"])]); t.feet("R", gR, knee)
    # hands: down to the floor crossed, up over the shoulders, then flung down and wide
    t.hand("R", [(0, N["R"]), (13, (.66, -.30, -.70, .20), "hold"), (18, (.64, -.26, -.72, .20), "load"), (26, (.30, .52, .80, .04), "load"), (29, (.70, .60, .10, .10), "drive"), (F + 1, (.62, .62, -.48, .26), "hit"), (F + 8, (.40, .74, -.54, .20)), (F + 23, (.24, .52, -.82, .04)), (F + 40, (.08, .18, -.98, 0)), (E, N["R"])])
    t.hand("L", [(0, N["L"]), (14, (.62, .32, -.72, .20), "hold"), (19, (.60, .28, -.74, .20), "load"), (27, (.26, -.56, .78, .04), "load"), (30, (.68, -.62, .10, .10), "drive"), (F + 2, (.60, -.64, -.48, .26), "hit"), (F + 10, (.36, -.76, -.54, .20)), (F + 26, (.22, -.52, -.82, .04)), (F + 43, (.08, -.18, -.98, 0)), (E, N["L"])])
    t.head([(0, N["head"]), (12, (22, -2, 1), "hold"), (26, (-8, -3, -1), "load"), (F, (12, 1, 1), "hit"), (F + 7, (10, 1, 1)), (F + 26, (4, 1, 0)), (E, N["head"])])
    t.calm("R", [(18, F + 2, F + 34)], step=1, short=True); t.calm("L", [(19, F + 3, F + 36)], step=1, short=True)
    t.mark(fire=F); return t, [0, E], [F], (E,), ["fire"], [("start", 0), ("DOWN", 14), ("pull", 21), ("KNEE", 26), ("stamp", 29), ("FIRE", 31), ("deep", 38), ("hold", 48), ("up", 62), ("end", 84)]
def throw():
    """3: a javelin throw. The staff goes far back, the front foot reaches, hip, chest, arm, one after the other. Leaves his hand at frame 27"""
    E = 72; F = 27; t = take("KashimoThrow", E); t.TURN = 36
    t.chest([(0, N["chest"]), (9, (-4, -38, -6)), (18, (-17, -66, -12), "load"), (F - 4, (2, -14, -3), "drive"), (F, (24, 26, 8), "hit"), (F + 7, (38, 52, 10), "hold"), (F + 20, (22, 30, 4)), (F + 34, (4, 4, 0)), (E, N["chest"])], lead=(1, -2, 1))
    t.feet("L", [(0, N["fL"], "hold"), (10, N["fL"], "load"), (16, (-.58, .80, .20, 4)), (22, (-.62, 1.42, 0, 8), "hold"), (F + 28, (-.62, 1.42, 0, 8), "load"), (F + 36, (-.56, .62, .09, 6)), (F + 43, N["fL"], "hold"), (E, N["fL"])])
    t.feet("R", [(0, N["fR"], "hold"), (3, N["fR"], "load"), (7, (.56, -.44, .08, -26)), (12, (.58, -.86, 0, -48), "hold"), (F - 5, (.58, -.86, 0, -48), "load"), (F + 1, (.60, -.70, .06, -20)), (F + 9, (.62, .08, .10, -6)), (F + 15, (.62, .42, 0, -2), "hold"), (F + 29, (.62, .42, 0, -2), "load"), (F + 38, N["fR"], "hold"), (E, N["fR"])])
    t.hips([(0, N["hips"]), (10, (.08, -.22, .10)), (18, (.10, -.36, .14), "load"), (F, (.0, .82, .16), "hit"), (F + 9, (-.02, 1.08, .24), "hold"), (F + 24, (.0, .70, .16)), (F + 40, (.0, .06, .05)), (E, N["hips"])])
    t.hand("R", [(0, N["R"]), (8, (-.20, .66, .10, .0)), (18, (-.86, .34, .40, .18), "load"), (F - 4, (-.30, .30, .90, .16), "drive"), (F, (.80, .10, .58, .34), "hit"), (F + 5, (.72, -.30, -.40, .14)), (F + 12, (.34, -.52, -.76, .06), "hold"), (F + 27, (.20, .02, -.97, 0)), (E, N["R"])])
    t.hand("L", [(0, N["L"]), (9, (.66, -.20, -.10, .06)), (18, (.98, .02, .20, .24), "load"), (F - 3, (.70, -.52, -.10, .10)), (F + 3, (-.46, -.74, -.46, .02), "hit"), (F + 13, (-.52, -.66, -.54, .02), "hold"), (F + 29, (.04, -.30, -.95, 0)), (E, N["L"])])
    t.head([(0, N["head"]), (9, (-2, -4, 0)), (18, (-6, -5, -4), "load"), (F, (8, 4, 4), "hit"), (F + 8, (10, 6, 3)), (F + 30, (1, 1, 1)), (E, N["head"])])
    t.calm("R", [(12, F + 4, F + 30)], step=1, short=True)
    t.mark(fire=F); return t, [0, E], [F], (E,), ["fire"], [("start", 0), ("turn", 8), ("COCK", 18), ("step", 22), ("whip", 24), ("THROW", 27), ("through", 34), ("step", 41), ("back", 54), ("end", 72)]
def catch():
    """the staff comes back: he looks up for it, takes it out of the air behind his head and lets it roll over his shoulder. In his hand at frame 9"""
    E = 40; F = 9; t = take("KashimoCatch", E)
    t.chest([(0, N["chest"]), (F, (-8, -14, -7), "hit"), (F + 7, (4, -30, -4)), (F + 17, (7, -14, 0)), (E, N["chest"])], lead=(0, -1, 0))
    t.feet("R", [(0, N["fR"], "hold"), (3, N["fR"], "load"), (F, (.60, -.42, 0, -26), "hold"), (F + 18, (.60, -.42, 0, -26), "load"), (F + 25, N["fR"], "hold"), (E, N["fR"])]); t.feet("L", [(0, N["fL"], "hold"), (E, N["fL"])])
    t.hips([(0, N["hips"]), (F, (.06, -.04, .04), "hit"), (F + 8, (.08, -.22, .12)), (F + 20, (.04, -.10, .07)), (E, N["hips"])])
    t.hand("R", [(0, N["R"]), (4, (.70, .36, .40, .04)), (F, (.56, .34, .80, .20), "hit"), (F + 7, (-.44, .52, .72, .10)), (F + 15, (-.50, .30, .30, -.20)), (F + 23, (-.12, .42, -.90, .0)), (E, N["R"])])
    t.hand("L", [(0, N["L"]), (F, (.24, -.36, -.90, 0)), (F + 9, (.40, -.40, -.82, 0)), (E, N["L"])])
    t.head([(0, N["head"]), (F - 2, (-22, -8, 0), "hit"), (F + 9, (2, 4, 0)), (E, N["head"])])
    t.calm("R", [(2, F + 16, F + 28)], step=1, short=True)
    t.mark(catch=F); return t, [0, E], [F], (E,), ["catch"], [("start", 0), ("CATCH", 9), ("over", 16), ("back", 24), ("end", 40)]
def storm():
    """4: 1.1 s of holding it in, curled up and shaking harder and harder; then he tears himself open and calls down five strikes, an arm for each"""
    E = 166; F = 66; G = [F + round(i * .17 * 60) for i in range(5)]; t = take("KashimoStorm", E); t.TURN = 34
    low = mix((24, -8, 2), (40, 6, -2), 14, 52)
    C = [(0, N["chest"]), (8, (-8, 6, 0), "load")] + shiver(16, 52, 4, low, (2.2, 1.6, 1.8)) + [(57, (43, 6, 0), "load"), (F, (-24, 0, 0), "hit")]
    H = [(0, N["head"]), (9, (-10, 2, 0), "load")] + shiver(17, 53, 4, mix((26, 0, 0), (36, 0, 0), 14, 52), (2.6, 2.2, 2.4)) + [(58, (34, 0, 0), "load"), (F, (-34, 0, 0), "hit")]
    jolt = [None, (12, -20, 6), (12, 20, -6), (14, -22, 6), (34, 2, 0)]
    for i in range(1, 5):
        C += [(G[i] - 4, (-10 if i < 4 else -20, -jolt[i][1] * .4, -jolt[i][2] * .4), "load"), (G[i], jolt[i], "hit")]; H += [(G[i] - 4, (-14, jolt[i][1] * .1, 0), "load"), (G[i], (4 if i < 4 else 16, jolt[i][1] * .1, 0), "hit")]
    C += [(G[4] + 7, (38, 3, 0), "hold"), (G[4] + 24, (28, 2, 1)), (G[4] + 42, (6, 1, 0)), (E, N["chest"])]; H += [(G[4] + 8, (14, 0, 0), "hold"), (G[4] + 26, (20, 2, 1)), (G[4] + 40, (0, 3, 1)), (E, N["head"])]
    t.chest(C, lead=(0, -1, 1))
    WR, WL = (.94, -.34, 0, -26), (-.94, .28, 0, 24)
    t.feet("R", [(0, N["fR"], "hold"), (3, N["fR"], "load"), (8, (.72, -.18, .10, -16)), (13, WR, "hold"), (G[4] + 26, WR, "load"), (G[4] + 34, (.70, -.16, .08, -14)), (G[4] + 41, N["fR"], "hold"), (E, N["fR"])])
    t.feet("L", [(0, N["fL"], "hold"), (9, N["fL"], "load"), (14, (-.72, .18, .10, 14)), (19, WL, "hold"), (G[4] + 32, WL, "load"), (G[4] + 40, (-.70, .16, .08, 12)), (G[4] + 47, N["fL"], "hold"), (E, N["fL"])])
    P = [(0, N["hips"]), (8, (.0, -.06, .06), "load"), (20, (.0, .0, .26)), (40, (.02, .02, .34)), (57, (.0, .04, .40), "load"), (F, (.0, .02, -.02), "hit")]
    for i in range(1, 5): P += [(G[i] - 4, (.0, -.04, .02), "load"), (G[i], ((-.10, .10, -.10, 0)[i - 1], .20 if i < 4 else .34, .18 if i < 4 else .30), "hit")]
    P += [(G[4] + 8, (.0, .38, .34), "hold"), (G[4] + 28, (.0, .22, .22)), (G[4] + 44, (.0, .02, .05)), (E, N["hips"])]; t.hips(P)
    up_r, up_l, dn_r, dn_l = (.10, .56, .84, .10), (.10, -.56, .84, .10), (.86, .20, -.44, .24), (.86, -.20, -.44, .24)
    t.hand("R", [(0, N["R"]), (9, (.30, .78, -.42, .0), "load"), (20, (.56, .10, -.82, -.14)), (36, (.60, -.04, -.80, -.20)), (57, (.62, -.16, -.76, -.24), "load"), (F, (-.06, .70, .72, .16), "hit"), (G[1] - 4, up_r, "load"), (G[1], dn_r, "hit"), (G[2] - 1, (.30, .62, .10, .02)), (G[3] - 4, up_r, "load"), (G[3], dn_r, "hit"), (G[4] - 4, (.06, .40, .92, .12), "load"), (G[4], (.84, .30, -.46, .26), "hit"), (G[4] + 8, (.66, .42, -.62, .16), "hold"), (G[4] + 27, (.30, .32, -.90, .04)), (G[4] + 45, (.08, .16, -.98, 0)), (E, N["R"])])
    t.hand("L", [(0, N["L"]), (11, (.30, -.78, -.42, .0), "load"), (22, (.56, -.10, -.82, -.14)), (38, (.60, .04, -.80, -.20)), (57, (.62, .16, -.76, -.24), "load"), (F + 1, (-.06, -.70, .72, .16), "hit"), (G[1] + 1, (.20, -.66, .40, .04)), (G[2] - 4, up_l, "load"), (G[2], dn_l, "hit"), (G[3], (.30, -.62, .10, .02)), (G[4] - 4, (.06, -.40, .92, .12), "load"), (G[4] + 1, (.84, -.30, -.46, .26), "hit"), (G[4] + 9, (.66, -.42, -.62, .16), "hold"), (G[4] + 30, (.30, -.32, -.90, .04)), (G[4] + 48, (.08, -.16, -.98, 0)), (E, N["L"])])
    t.head(H); t.calm("R", [(57, G[4] + 1, G[4] + 40)], step=1, short=True); t.calm("L", [(57, G[4] + 2, G[4] + 42)], step=1, short=True)
    t.mark(fire=F); return t, [0, E], G, (E,), ["fire", "call2", "call3", "call4", "call5"], [("start", 0), ("open", 9), ("CURL", 22), ("shake", 40), ("TIGHT", 57), ("BURST", 66), ("lift", G[1] - 4), ("CALL 2", G[1]), ("CALL 3", G[2]), ("CALL 4", G[3]), ("lift", G[4] - 4), ("CALL 5", G[4]), ("deep", G[4] + 8), ("up", G[4] + 34), ("end", E)]
# ---- M1 (2026-12-23, 06:45): a kick boxer. A straight right with a long step, a hook with the other hand while the back foot closes up, then the left foot
# straight into the stomach, and it lands exactly where the last kick needs it. Side on, fast in and out, the staff never leaves his back
SL, SR, SR2 = (-.50, 1.00, 0, 6), (.54, -.44, 0, -24), (.54, -.10, 0, -22)
def m1():
    """R, thrown like a spear: his whole side goes with it"""
    E = 52; F = 12; t = take("KashimoM1", E); t.KEEP = .15
    t.chest([(0, (5, -12, -2)), (6, (4, -37, -5), "load"), (F, (17, 47, 5), "hit"), (F + 4, (19, 54, 5), "hold"), (27, (10, 32, 2)), (E, N["chest"])], lead=(0, -1, 1))
    t.feet("L", [(0, N["fL"], "hold"), (1, N["fL"], "load"), (6, (-.50, .52, .08, 5)), (F - 1, SL, "hold"), (F + 20, SL, "load"), (F + 27, (-.51, .50, .07, 5)), (F + 34, N["fL"], "hold"), (E, N["fL"])])
    t.feet("R", [(0, N["fR"], "hold"), (1, N["fR"], "load"), (4, (.54, -.28, .04, -16)), (7, SR, "hold"), (E - 16, SR, "load"), (E - 9, N["fR"], "hold"), (E, N["fR"])])
    t.hips([(0, (.0, .02, .08)), (6, (.05, -.10, .16), "load"), (F, (-.03, .46, .16), "hit"), (F + 4, (-.04, .52, .18), "hold"), (27, (-.02, .34, .14)), (E, N["hips"])], ends=(0, 8))
    t.hand("R", [(0, (.16, .28, -.94, -.02)), (6, (.95, .22, .0, -.66), "load"), (9, ("line", .30), "drive"), (F, (1, .0, .06, .42), "hit"), (F + 4, (1, -.05, .04, .46), "hold"), (27, (.62, .06, -.76, .0)), (E, N["R"])])
    t.hand("L", [(0, (.34, -.26, -.90, -.02)), (6, (.80, -.12, -.50, .10), "load"), (F + 1, (.84, -.18, -.46, -.36)), (F + 7, (.94, -.20, -.02, -.54), "hold"), (27, (.94, -.20, .02, -.58)), (E, N["L"])])
    t.head([(0, N["head"]), (6, (1, -4, 0), "load"), (F, (2, 5, 1), "hit"), (27, (2, 3, 1)), (E, N["head"])])
    t.mark(hit=F); return t, [0, E], [F], (E,), ["hit"], [("start", 0), ("COCK", 6), ("HIT", 12), ("hold", 16), ("next", 27), ("end", 50)]
def m2():
    """L, low and straight into the ribs from where hit 1 has cocked it; the back foot closes up behind it"""
    E = 50; F = 11; t = take("KashimoM2", E); t.KEEP = .15
    t.chest([(0, (10, 32, 2)), (4, (11, 42, 4), "load"), (F, (22, -31, -4), "hit"), (F + 4, (24, -39, -4), "hold"), (26, (12, -31, -3)), (E, N["chest"])], lead=(0, -1, 1))
    t.feet("L", [(0, SL, "hold"), (F + 22, SL, "load"), (F + 29, (-.51, .50, .07, 5)), (F + 35, N["fL"], "hold"), (E, N["fL"])])
    t.feet("R", [(0, SR, "hold"), (F + 2, SR, "load"), (F + 7, (.54, -.22, .05, -23)), (F + 12, SR2, "hold"), (F + 28, SR2, "load"), (F + 35, N["fR"], "hold"), (E, N["fR"])])
    t.hips([(0, (-.02, .34, .14)), (4, (-.06, .28, .22), "load"), (F, (.05, .54, .20), "hit"), (F + 4, (.06, .58, .22), "hold"), (26, (.05, .42, .10)), (E, N["hips"])], ends=(0, 8))
    t.hand("L", [(0, (.94, -.20, .02, -.58)), (4, (.94, -.16, -.12, -.72), "load"), (7, ("line", .32), "drive"), (F, (.96, .06, -.26, .42), "hit"), (F + 4, (.96, .10, -.26, .46), "hold"), (26, (.46, .04, -.88, .0)), (E, N["L"])])
    t.hand("R", [(0, (.62, .06, -.76, .0)), (4, (.80, .10, -.56, .06), "load"), (F, (.10, .52, -.84, -.06), "hit"), (F + 6, (-.10, .56, -.82, -.04)), (26, (-.16, .54, -.82, .0)), (E, N["R"])])
    t.head([(0, (2, 3, 1)), (4, (4, 4, 0), "load"), (F, (-3, -4, -2), "hit"), (26, (1, -3, -1)), (E, N["head"])])
    t.mark(hit=F); return t, [0, E], [F], (E,), ["hit"], [("start", 0), ("load", 4), ("HIT", 11), ("hold", 15), ("next", 26), ("end", 50)]
def m3():
    """the left foot straight into the stomach: knee up, hip behind it, and down in front of him"""
    E = 58; F = 13; t = take("KashimoM3", E); t.TURN = 60; LAND = (-.50, .92, 0, 6)
    fL = [(0, SL, "hold"), (2, SL, "load"), (8, ("dir", .80, -.10, -.42, 1.80, 2)), (F, ("dir", .98, -.04, .05, 2.10, 4), "hit"), (F + 4, ("dir", .98, -.04, .08, 2.10, 4), "hold"), (F + 10, ("dir", .72, -.08, -.66, 1.96, 4)), (F + 15, LAND, "hold"), (F + 27, LAND, "load"), (F + 34, (-.51, .46, .07, 5)), (F + 40, N["fL"], "hold"), (E, N["fL"])]
    fR = [(0, SR2, "hold"), (3, SR2, "load"), (9, (.48, .02, 0, -44), "hold"), (F + 7, (.48, .02, 0, -44), "load"), (F + 15, (.54, .0, 0, -26), "hold"), (F + 34, (.54, .0, 0, -26), "load"), (F + 42, N["fR"], "hold"), (E, N["fR"])]
    t.foot("L", fL); t.foot("R", fR)
    t.chest([(0, (12, -31, -3)), (6, (8, -36, -3), "load"), (F, (-21, -27, -4), "hit"), (F + 4, (-24, -28, -4), "hold"), (F + 12, (3, -22, -2)), (29, (9, -19, -2)), (E, N["chest"])], lead=(0, -1, 1))
    t.HIPS = False; t.hips([(0, (-.02, .57, -.02)), (7, (.17, .36, .03), "load"), (F, (.20, .46, .01), "hit"), (F + 4, (.20, .48, .01), "hold"), (F + 13, (.06, .56, .08)), (29, (.0, .46, .09)), (F + 34, (.0, .24, .08)), (E, N["hips"])])
    t.foot("L", fL); t.foot("R", fR)
    t.hand("R", [(0, (-.16, .54, -.82, .0)), (6, (.24, .48, -.84, .0), "load"), (F, (.52, .74, -.42, .05), "hit"), (F + 7, (.46, .78, -.42, .03)), (29, (.24, .36, -.90, -.02)), (E, N["R"])])
    t.hand("L", [(0, (.46, .04, -.88, .0)), (6, (.42, -.52, -.74, .0), "load"), (F, (-.62, -.62, -.48, .05), "hit"), (F + 8, (-.50, -.70, -.50, .03)), (29, (.32, -.40, -.86, -.02)), (E, N["L"])])
    t.head([(0, (1, -3, -1)), (6, (4, -4, 0), "load"), (F, (-5, -3, -1), "hit"), (F + 6, (-4, -3, -1)), (29, (3, -3, 0)), (E, N["head"])])
    t.mark(hit=F); return t, [0, E], [F], (E,), ["hit"], [("start", 0), ("KNEE", 7), ("HIT", 13), ("hold", 17), ("down", 23), ("next", 29), ("end", 58)]
def kick():
    """4th M1: the standing leg turns, the other one goes straight up through him: a snap kick with the whole hip behind it"""
    E = 58; F = 16; t = take("KashimoKick", E); t.TURN = 60
    fR = [(0, (.54, .0, 0, -26), "hold"), (4, (.54, .0, 0, -26), "load"), (9, ("dir", .52, .10, -.66, 1.74, -10)), (F, ("dir", .98, .06, .30, 2.10, 6), "hit"), (F + 4, ("dir", .97, .06, .38, 2.10, 8), "hold"), (F + 11, ("dir", .62, .08, -.74, 1.98, 2)), (F + 18, (.56, 1.06, 0, -4), "hold"), (F + 28, (.56, 1.06, 0, -4), "load"), (F + 36, N["fR"], "hold"), (E, N["fR"])]
    fL = [(0, (-.50, .92, 0, 6), "hold"), (4, (-.50, .92, 0, 6), "load"), (12, (-.44, .96, 0, 44), "hold"), (F + 20, (-.44, .96, 0, 40), "load"), (F + 32, N["fL"], "hold"), (E, N["fL"])]
    t.foot("L", fL); t.foot("R", fR)
    t.chest([(0, (9, -19, -2)), (8, (4, -30, -4), "load"), (F, (-32, 22, 6), "hit"), (F + 5, (-34, 26, 6), "hold"), (F + 15, (6, 10, 1)), (F + 26, (12, 2, 0)), (E, N["chest"])], lead=(0, -1, 1))
    t.HIPS = False; t.hips([(0, (.0, .46, .09)), (8, (-.24, .62, .05), "load"), (F, (-.26, .86, .0), "hit"), (F + 5, (-.26, .88, .0), "hold"), (F + 16, (.0, 1.00, .07)), (F + 30, (.0, .42, .05)), (E, N["hips"])])
    t.foot("L", fL); t.foot("R", fR)
    t.hand("R", [(0, (.24, .36, -.90, -.02)), (8, (.56, .30, -.74, -.04), "load"), (F, (-.70, .62, -.34, .06), "hit"), (F + 7, (-.62, .70, -.30, .04)), (F + 19, (.22, .46, -.86, 0)), (E, N["R"])])
    t.hand("L", [(0, (.32, -.40, -.86, -.02)), (8, (-.30, -.66, -.66, .0), "load"), (F, (.44, -.86, -.10, .06), "hit"), (F + 8, (.30, -.90, -.24, .04)), (F + 21, (.24, -.42, -.88, 0)), (E, N["L"])])
    t.head([(0, (3, -3, 0)), (8, (6, -6, 0), "load"), (F, (-8, 4, 2), "hit"), (F + 6, (-6, 4, 2)), (F + 20, (4, 2, 0)), (E, N["head"])])
    t.mark(hit=F); return t, [0, E], [F], (E,), ["hit"], [("start", 0), ("knee", 9), ("snap", 13), ("HIT", 16), ("hold", 21), ("down", 28), ("land", 35), ("end", 58)]
OPT = {"KashimoKick": "lockLegs = true", "KashimoM3": "lockLegs = true"}
CLIPS = [bolt, wave, throw, catch, storm, m1, m2, m3, kick]
