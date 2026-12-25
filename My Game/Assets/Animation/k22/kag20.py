# KAGARI, fifth set (2026-12-24 evening, user: "sorcerer killer and kagari should share most animations like idle run and walk her arm is messed up ... also just polish up her animatons over all").
# She stands, walks and runs like the one without magic now (KuroIdle, KuroWalk, KuroRun), so everything she does starts and ends in HIS stance: N below = kuro10.N, the left hand hangs loose at her side
# (it used to hold a sheath at her hip that she no longer has). The strokes themselves: kag14 / kag15 / kag12, gone over one by one.
import math, sys; sys.path[:0] = ["/home/claude/anim10", "/home/claude/kuro"]
import sword10 as W
from mathutils import Vector
from kag10 import take, feet
N = dict(chest=(3, -9, 2.5), hips=(.05, 0, .04), fR=(.54, -.24, 0, -20), fL=(-.52, .30, 0, 10), head=(12, -4, -.5), R=(-.03, .14, -.98, .0), bl=((-.832, .402, -.383), (.424, .014, -.906)))          # = kuro10.N; the blade: Shared.KuroFX REST, edge down
PK = ("at", -1.14, .30, 2.10)          # the left hand, loose at her side
DN = (.0, .0, -1)          # edge down
def out(t, E, fR, fL, a):
    """both feet go home after the blow: a = when the first one leaves"""
    return [(a, fR, "load"), (a + 8, (.62, (fR[1] + N["fR"][1]) / 2 + .15, .05, -26)), (a + 14, N["fR"], "hold"), (E, N["fR"])], [(a + 5, fL, "load"), (a + 12, (-.55, (fL[1] + N["fL"][1]) / 2, .04, 8)), (a + 18, N["fL"], "hold"), (E, N["fL"])]
def go():
    """what one sees before the first step: she folds behind the blade. It lies level at her cheek, the point at you, the other hand reaches out along it. Two beats of stillness (8-12), and she is not there any more"""
    E = 34; G = 12; t = take("KagGo", E); b = N["bl"]
    t.chest([(0, N["chest"]), (4, (16, -62, -4)), (8, (26, -78, -7), "load"), (G, (28, -80, -7), "load"), (17, (58, -60, -4), "go"), (E, (54, -58, -4))], lead=(1, -2, 2))
    feet(t, [(0, N["fR"], "hold"), (1, N["fR"], "load"), (5, (.74, -.96, .07, -56)), (8, (.76, -1.14, 0, -64), "hold"), (G, (.76, -1.14, 0, -64), "load"), (18, (.60, -.70, .40, -20)), (E, (.60, -.70, .40, -20))], [(0, N["fL"], "hold"), (2, N["fL"], "load"), (6, (-.50, .98, .07, -4)), (9, (-.50, 1.12, 0, -8), "hold"), (E, (-.50, 1.12, 0, -8), "hold")])
    t.hips([(0, N["hips"]), (8, (.08, -.14, .46), "load"), (G, (.08, -.12, .50), "load"), (18, (.0, .40, .40), "go"), (E, (.0, .44, .40))], ends=(4, 4))
    t.hand("R", [(0, N["R"]), (4, (-.30, .84, -.34, -.10)), (8, (-.66, .70, .26, -.42), "load"), (G, (-.68, .68, .28, -.46), "load"), (18, (-.60, .72, .20, -.30)), (E, (-.60, .72, .20, -.30))])
    t.blade([(0, *b), (3, (.10, .92, -.34), (-.3, .1, -.95)), (6, (.92, .36, .06), (.0, .1, -1), "go"), (8, (.99, -.08, .06), DN, "load"), (G, (.995, -.08, .05), DN, "load"), (E, (.99, -.08, -.10), DN)])
    t.hand("L", [(0, PK), (4, (.50, -.62, -.40, .02)), (8, (.96, -.10, .16, .20), "load"), (G, (.97, -.08, .16, .22), "load"), (19, (-.30, -.76, -.50, .0)), (E, (-.30, -.76, -.50, .0))])
    t.head([(0, N["head"]), (8, (6, -6, -4), "load"), (G, (6, -6, -4), "load"), (E, (4, 0, 0))])
    return t, [0, E], [G], (E,), ["go"], [("start", 0), ("4", 4), ("AIM", 8), ("GO", 12), ("gone", 17)]
def stab_r():
    """there: a lunge on the right foot, straight from the shoulder. contact 5"""
    E = 42; H = 5; t = take("KagStabR", E); b = N["bl"]; fR, fL = (.52, 1.72, 0, -6), (-.62, -.42, 0, 32); oR, oL = out(t, E, fR, fL, 20)
    t.chest([(0, (6, -74, -6), "load"), (1, (7, -75, -6), "load"), (H, (23, 40, 6), "hit"), (12, (26, 48, 7), "hold"), (20, (22, 42, 6), "load"), (E, N["chest"])], lead=(1, -2, 1))
    feet(t, [(0, (.62, .10, .34, -30)), (H, fR, "hit")] + oR, [(0, fL, "hold")] + oL)
    t.hips([(0, (.05, -.06, .16), "load"), (H, (.0, .84, .26), "hit"), (12, (.0, .94, .28), "hold"), (20, (.0, .88, .22), "load"), (29, (.0, .42, -.02)), (E, N["hips"])], ends=(0, 10))
    t.hand("R", [(0, (-.72, .68, .06, -.52), "load"), (3, ("line", .32), "drive"), (H, (.99, -.04, .06, .44), "hit"), (12, (.99, -.06, .05, .40), "hold"), (20, (.96, .04, -.10, .20), "load"), (31, (.30, .52, -.80, .0)), (E, N["R"])])
    t.hand("L", [(0, (.90, -.34, .10, .10), "load"), (H + 1, (-.60, -.46, -.65, .04), "hit"), (20, (-.50, -.42, -.75, .0), "hold"), (E, PK)])
    t.head([(0, (0, -5, 0), "load"), (H, (5, 3, 1), "hit"), (20, (2, 1, 0)), (E, N["head"])])
    t.blade([(0, (.995, -.06, .06), DN, "load"), (H, (1., -.03, .0), DN, "hit"), (13, (1., -.03, .0), DN, "hold"), (20, (.98, .10, .06), (.0, .2, -1), "load"), (26, (.50, .85, -.10), (.0, .2, -1)), (33, (-.45, .84, -.28), (-.2, .1, -1)), (E, *b)])
    return t, [0, E], [H], (20,), ["hit"], [("THERE", 0), ("2", 2), ("HIT", 5), ("hold", 12), ("20", 20), ("28", 28), ("end", E)]
def stab_l():
    """from the other side: low, the grip at her left hip, the point comes up under the ribs. contact 5"""
    E = 42; H = 5; t = take("KagStabL", E); b = N["bl"]; fR, fL = (.62, -.52, 0, -36), (-.52, 1.62, 0, 6)
    t.chest([(0, (30, 62, 8), "load"), (1, (31, 63, 8), "load"), (H, (8, -36, -6), "hit"), (12, (4, -46, -8), "hold"), (20, (5, -42, -7), "load"), (E, N["chest"])], lead=(1, -2, 1))
    feet(t, [(0, fR, "hold"), (24, fR, "load"), (31, (.64, -.46, .06, -34)), (36, N["fR"], "hold"), (E, N["fR"])], [(0, (-.54, .20, .30, 10)), (H, fL, "hit"), (19, fL, "load"), (28, (-.52, .95, .05, 6)), (34, N["fL"], "hold"), (E, N["fL"])])
    t.hips([(0, (-.06, .0, .52), "load"), (H, (.0, .76, .14), "hit"), (12, (.0, .84, .10), "hold"), (20, (.0, .80, .10), "load"), (29, (.0, .36, -.02)), (E, N["hips"])], ends=(0, 10))
    t.hand("R", [(0, (.12, -.90, -.36, .06), "load"), (3, (.70, -.40, -.16, .26), "go"), (H, (.96, .06, .26, .42), "hit"), (12, (.95, .10, .30, .38), "hold"), (20, (.92, .20, .10, .18), "load"), (31, (.26, .56, -.80, .0)), (E, N["R"])])
    t.hand("L", [(0, (.30, -.74, -.56, .04), "load"), (H + 1, (-.36, -.56, -.74, .02), "hit"), (20, (-.32, -.48, -.82, .0), "hold"), (E, PK)])
    t.head([(0, (-4, 4, 0), "load"), (H, (0, -2, -1), "hit"), (20, (0, -1, 0)), (E, N["head"])])
    t.blade([(0, (.97, .16, -.10), (.0, .0, 1.), "load"), (H, (.96, .02, .28), (-.28, .0, .96), "hit"), (13, (.96, .02, .28), (-.28, .0, .96), "hold"), (20, (.90, .30, .30), (-.3, .2, .9), "load"), (26, (.30, .92, .16), (-.4, .0, -.6)), (33, (-.50, .82, -.24), (-.3, .1, -1)), (E, *b)])
    return t, [0, E], [H], (20,), ["hit"], [("THERE", 0), ("2", 2), ("HIT", 5), ("hold", 12), ("20", 20), ("28", 28), ("end", E)]
def stab_u():
    """out of the air: she is above you, the knees drawn up, the grip over her head and the point down at you, and comes down with it. contact 7"""
    E = 50; H = 7; t = take("KagStabU", E); b = N["bl"]; z = lambda v: ("abs", v); fR, fL = (.58, .30, 0, -18), (-.58, 1.30, 0, 4)
    t.chest([(0, (-6, -16, -3), "load"), (2, (-10, -18, -3), "load"), (H, (44, 8, 2), "hit"), (14, (52, 10, 2), "hold"), (24, (46, 9, 2), "load"), (E, N["chest"])], lead=(0, 0, 0))
    t.HIPS = False; t.hips([(0, (.0, -.30, z(4.9)), "load"), (3, (.0, .0, z(4.5)), "go"), (H, (.0, .62, z(2.62)), "hit"), (14, (.0, .68, z(2.46)), "hold"), (24, (.0, .64, z(2.52)), "load"), (38, (.0, .20, z(2.86))), (E, (N["hips"][0], N["hips"][1], z(2.96)))]); t.HIPS = True
    feet(t, [(0, (.56, -1.55, 2.35, -20)), (3, (.58, -1.10, 1.85, -20)), (H, fR, "hit"), (26, fR, "load"), (34, (.62, -.10, .04, -28)), (40, N["fR"], "hold"), (E, N["fR"])], [(0, (-.50, 1.10, 2.45, 6)), (3, (-.52, 1.30, 1.95, 6)), (H, fL, "hit"), (30, fL, "load"), (38, (-.54, .86, .04, 4)), (44, N["fL"], "hold"), (E, N["fL"])])
    t.hand("R", [(0, (.10, -.10, .98, .16), "load"), (2, (.02, -.12, .98, .16), "load"), (5, (.72, -.20, .56, .24), "go"), (H, (.84, -.28, -.42, .32), "hit"), (14, (.74, -.30, -.60, .26), "hold"), (24, (.74, -.30, -.58, .20), "load"), (36, (.34, .34, -.88, .0)), (E, N["R"])])
    t.blade([(0, (.62, .0, -.78), (-.78, .0, -.62), "load"), (2, (.60, .0, -.80), (-.80, .0, -.60), "load"), (H, (.80, .0, -.60), (-.60, .0, -.80), "hit"), (14, (.80, .0, -.60), (-.60, .0, -.80), "hold"), (24, (.82, .0, -.57), (-.57, .0, -.82), "load"), (31, (.86, .42, -.28), (.0, .2, -1)), (39, (.10, .95, -.28), (.0, .1, -1)), (E, *b)])
    t.hand("L", [(0, t.on_grip(0, .46))] + t.both(1, 25, .46, 2, (.0, -.20, .0)) + [(35, (.30, -.44, -.86, .0)), (E, PK)])
    t.head([(0, (16, 0, 0), "load"), (H, (8, 1, 0), "hit"), (24, (4, 0, 0)), (E, N["head"])])
    return t, [0, E], [H], (26,), ["hit"], [("THERE", 0), ("3", 3), ("5", 5), ("HIT", 7), ("hold", 14), ("24", 24), ("34", 34), ("end", E)]
def pierce():
    """the last one of a row: both hands, the longest step she has, all the way through. contact 6, and there she stays with the blade in it (6-30). Then it comes out sideways and the blade is shaken clean (37)"""
    E = 74; H = 6; F = 37; t = take("KagPierce", E); b = N["bl"]; fR, fL = (.54, 2.05, 0, -8), (-.70, -.62, 0, 36)
    t.chest([(0, (12, -80, -6), "load"), (1, (13, -81, -6), "load"), (H, (34, 30, 5), "hit"), (14, (40, 36, 6), "hold"), (30, (37, 34, 6), "load"), (F, (20, -30, -4), "hit"), (F + 8, (15, -44, -5), "hold"), (F + 16, (13, -40, -4), "load"), (E, N["chest"])], lead=(1, -2, 1))
    feet(t, [(0, (.64, .30, .40, -34)), (H, fR, "hit"), (46, fR, "load"), (56, (.62, .85, .05, -24)), (64, N["fR"], "hold"), (E, N["fR"])], [(0, fL, "hold"), (50, fL, "load"), (60, (-.58, .0, .04, 16)), (68, N["fL"], "hold"), (E, N["fL"])])
    t.hips([(0, (.06, -.08, .26), "load"), (H, (.0, 1.02, .46), "hit"), (14, (.0, 1.12, .50), "hold"), (30, (.0, 1.06, .46), "load"), (F, (.0, .92, .34)), (F + 16, (.0, .84, .22), "load"), (F + 24, (.0, .40, -.02)), (E, N["hips"])], ends=(0, 10))
    t.hand("R", [(0, (-.66, .70, -.26, -.42), "load"), (4, ("line", .32), "drive"), (H, (.97, -.18, .02, .46), "hit"), (14, (.97, -.20, .0, .44), "hold"), (30, (.96, -.18, .0, .30), "load"), (34, (.80, .50, -.06, .20), "go"), (F, (.10, .98, -.16, .16), "hit"), (F + 8, (-.16, .92, -.36, .08), "hold"), (F + 17, (-.14, .80, -.58, .04), "load"), (E, N["R"])])
    t.blade([(0, (.99, -.10, .02), DN, "load"), (H, (1., -.04, .0), DN, "hit"), (14, (1., -.04, .0), DN, "hold"), (30, (1., -.02, .0), (.0, .3, -1), "load"), (33, (.90, .44, .0), (-.44, .90, .0), "go"), (F, (.10, .97, -.22), (-.96, .06, -.2), "hit"), (F + 8, (-.34, .90, -.28), (-.80, -.30, -.40), "hold"), (F + 18, (-.40, .86, -.30), (-.5, -.1, -.9), "load"), (E, *b)])
    t.hand("L", [(0, t.on_grip(0, .46))] + t.both(1, 29, .46, 2, (.0, -.20, .0)) + [(F, (-.24, -.66, -.70, .04), "hit"), (F + 12, (-.10, -.50, -.86, .0)), (E, PK)])
    t.head([(0, (-2, -5, 0), "load"), (H, (-4, 3, 1), "hit"), (30, (-3, 2, 0), "load"), (F, (3, 5, 0), "hit"), (F + 14, (4, 2, 0)), (E, N["head"])])
    return t, [0, E], [H, F], (F + 14,), ["hit", "out"], [("THERE", 0), ("3", 3), ("HIT", 6), ("in", 14), ("30", 30), ("33", 33), ("OUT", 37), ("45", 45), ("56", 56), ("end", E)]
def plunge():
    """4: she is not in front of them any more, she is above them. Hangs there with the point straight down (0-16), draws the grip up once (16), and falls behind it. In the ground 25, on one knee beside it, and it takes a moment to get it out (62)"""
    E = 92; H = 25; t = take("KagPlunge", E); b = N["bl"]; z = lambda v: ("abs", v); t.deep = [(H - 1, 62, -1.5)]; fR, fL = (.74, .62, 0, -14), (-.72, -2.05, 0, 30)
    t.chest([(0, (18, -10, -2)), (9, (12, -6, -1)), (17, (-16, 0, 0), "load"), (H, (50, 0, 0), "hit"), (32, (58, 0, 0), "hold"), (54, (52, 0, 0), "load"), (62, (30, -6, 0), "hit"), (74, (12, -16, 0)), (E, N["chest"])], lead=(0, 0, 0))
    t.HIPS = False; t.hips([(0, (.0, .0, z(3.0))), (17, (.0, .0, z(3.2)), "load"), (H, (.0, .10, z(2.10)), "hit"), (32, (.0, .08, z(2.00)), "hold"), (54, (.0, .06, z(2.06)), "load"), (66, (.0, .10, z(2.66))), (E, (N["hips"][0], N["hips"][1], z(2.96)))]); t.HIPS = True
    feet(t, [(0, (.52, -1.45, .62, -14)), (17, (.52, -1.62, 1.06, -12), "load"), (H, fR, "hit"), (60, fR, "load"), (70, (.68, .20, .05, -28)), (78, N["fR"], "hold"), (E, N["fR"])], [(0, (-.50, .80, .17, 4)), (17, (-.50, 1.05, .52, 4), "load"), (H, fL, "hit"), (66, fL, "load"), (76, (-.58, -.60, .05, 14)), (84, N["fL"], "hold"), (E, N["fL"])])
    t.hand("R", [(0, (.74, -.28, .34, .06)), (9, (.70, -.28, .46, .08)), (17, (.30, -.24, .92, .18), "load"), (21, (.66, -.26, .64, .26), "go"), (H, (.62, -.32, -.72, .30), "hit"), (32, (.56, -.32, -.80, .26), "hold"), (54, (.58, -.32, -.76, .20), "load"), (60, (.76, -.28, -.10, .10), "go"), (66, (.70, .30, -.30, .04)), (76, (.30, .60, -.76, .0)), (E, N["R"])])
    t.blade([(0, (.10, .0, -.995), (.995, .0, .10)), (17, (.06, .0, -.998), (.998, .0, .06), "load"), (H, (.10, .0, -.995), (.995, .0, .10), "hit"), (54, (.10, .0, -.995), (.995, .0, .10), "load"), (60, (.14, .0, -.99), (.99, .0, .14)), (66, (.62, .56, -.56), (.4, .3, .7)), (74, (.20, .94, -.28), (.0, .1, -1)), (E, *b)])
    t.hand("L", [(0, t.on_grip(0, .46))] + t.both(2, 61, .46, 3, (.0, -.20, .0)) + [(72, (.40, -.50, -.76, .0)), (E, PK)])
    t.head([(0, (24, 4, 0)), (17, (30, 0, 0), "load"), (H, (16, 0, 0), "hit"), (54, (8, 0, 0), "load"), (E, N["head"])])
    return t, [0, E], [H, 62], (66,), ["hit", "out"], [("THERE", 0), ("9", 9), ("LOAD", 17), ("21", 21), ("IN", 25), ("32", 32), ("hold", 52), ("OUT", 62), ("74", 74), ("end", E)]
def n1():
    """out of the stance: elbow back, step, point. contact 8"""
    E = 36; H = 8; t = take("KagN1", E); b = N["bl"]; fR, fL = (.56, 1.36, 0, -8), (-.58, .24, 0, 24)
    t.chest([(0, N["chest"]), (4, (4, -66, -5), "load"), (H, (18, 32, 5), "hit"), (14, (21, 38, 6), "hold"), (20, (18, 34, 5), "load"), (E, N["chest"])], lead=(1, -2, 1))
    feet(t, [(0, N["fR"], "hold"), (1, N["fR"], "load"), (5, (.60, .50, .17, -20)), (H, fR, "hit"), (21, fR, "load"), (28, (.60, .44, .05, -24)), (34, N["fR"], "hold"), (E, N["fR"])], [(0, N["fL"], "hold"), (3, (-.52, .40, 0, 14)), (7, fL, "hold"), (24, fL, "load"), (31, (-.54, .36, .05, 12)), (35, N["fL"], "hold"), (E, N["fL"])])
    t.hips([(0, N["hips"]), (4, (.05, -.04, .16), "load"), (H, (.0, .72, .18), "hit"), (14, (.0, .80, .20), "hold"), (20, (.0, .74, .16), "load"), (E, N["hips"])], ends=(4, 8))
    t.hand("R", [(0, N["R"]), (4, (-.70, .70, .02, -.46), "load"), (6, ("line", .32), "drive"), (H, (.99, -.04, .08, .42), "hit"), (14, (.99, -.06, .06, .38), "hold"), (20, (.94, .06, -.10, .18), "load"), (28, (.30, .52, -.80, .0)), (E, N["R"])])
    t.hand("L", [(0, PK), (4, (.76, -.42, -.36, .06), "load"), (H + 1, (-.56, -.46, -.68, .02), "hit"), (15, (-.50, -.42, -.75, .0), "hold"), (22, (-.40, -.36, -.84, .0), "load"), (E, PK)])
    t.head([(0, N["head"]), (4, (0, -4, 0), "load"), (H, (4, 3, 1), "hit"), (20, (1, 1, 0)), (E, N["head"])])
    t.blade([(0, *b), (2, (.10, .95, -.20), (-.2, .1, -1), "go"), (4, (.99, .10, .04), DN, "load"), (H, (1., -.02, .02), DN, "hit"), (14, (1., -.02, .02), DN, "hold"), (20, (.98, .10, .06), (.0, .2, -1), "load"), (25, (.50, .85, -.10), (.0, .2, -1)), (31, (-.45, .84, -.28), (-.2, .1, -1)), (E, *b)])
    return t, [0, E], [H], (20,), ["hit"], [("start", 0), ("LOAD", 4), ("6", 6), ("POINT", 8), ("14", 14), ("20", 20), ("28", 28), ("end", E)]
S1 = dict(chest=(21, 38, 6), hips=(.0, .80, .20), fR=(.56, 1.36, 0, -8), fL=(-.58, .24, 0, 24), R=(.99, -.06, .06, .38), L=(-.50, -.42, -.75, .0), head=(3, 2, 1), bl=((1., -.02, .02), DN))
def n2():
    """the blade comes back to the other hip and goes out again before one has seen it, from below. contact 7"""
    E = 36; H = 7; t = take("KagN2", E); b = N["bl"]; S = S1; fL = (-.54, 2.10, 0, 4)
    t.chest([(0, S["chest"]), (3, (28, 58, 8), "load"), (H, (8, -32, -5), "hit"), (13, (4, -42, -7), "hold"), (20, (5, -38, -6), "load"), (E, N["chest"])], lead=(1, -2, 1))
    feet(t, [(0, S["fR"], "hold"), (23, S["fR"], "load"), (30, (.60, .40, .08, -26)), (35, N["fR"], "hold"), (E, N["fR"])], [(0, S["fL"], "hold"), (1, S["fL"], "load"), (4, (-.56, 1.20, .18, 12)), (H, fL, "hit"), (20, fL, "load"), (27, (-.52, 1.20, .05, 6)), (33, N["fL"], "hold"), (E, N["fL"])])
    t.hips([(0, S["hips"]), (3, (-.05, .86, .36), "load"), (H, (.0, 1.34, .14), "hit"), (13, (.0, 1.42, .10), "hold"), (20, (.0, 1.34, .10), "load"), (E, N["hips"])], ends=(0, 10))
    t.hand("R", [(0, S["R"]), (3, (.14, -.90, -.34, .04), "load"), (5, (.70, -.42, -.10, .24), "go"), (H, (.96, .04, .24, .42), "hit"), (13, (.95, .08, .28, .38), "hold"), (20, (.92, .20, .08, .18), "load"), (29, (.26, .56, -.80, .0)), (E, N["R"])])
    t.hand("L", [(0, S["L"]), (3, (.10, -.60, -.79, .04), "load"), (H + 1, (-.36, -.56, -.74, .02), "hit"), (20, (-.32, -.48, -.82, .0), "hold"), (E, PK)])
    t.head([(0, S["head"]), (3, (-3, 4, 0), "load"), (H, (0, -2, -1), "hit"), (20, (0, -1, 0)), (E, N["head"])])
    t.blade([(0, *S["bl"]), (3, (.96, .22, -.10), (.0, .3, 1.), "load"), (H, (.97, .02, .24), (-.24, .0, .97), "hit"), (13, (.97, .02, .24), (-.24, .0, .97), "hold"), (20, (.90, .32, .26), (-.3, .2, .9), "load"), (25, (.30, .92, .16), (-.4, .0, -.6)), (31, (-.50, .82, -.24), (-.3, .1, -1)), (E, *b)])
    return t, [0, E], [H], (20,), ["hit"], [("start", 0), ("LOAD", 3), ("5", 5), ("POINT", 7), ("13", 13), ("20", 20), ("28", 28), ("end", E)]
S2 = dict(chest=(4, -42, -7), hips=(.0, 1.42, .10), fR=(.56, 1.36, 0, -8), fL=(-.54, 2.10, 0, 4), R=(.95, .08, .28, .38), L=(-.34, -.52, -.78, .0), head=(0, -2, -1), bl=((.97, .02, .24), (-.24, .0, .97)))
def n3():
    """and once with the edge, flat across and through: the arm goes round with the whole back behind it. contact 9"""
    E = 40; H = 9; t = take("KagN3", E); b = N["bl"]; S = S2; fR = (.52, 2.62, 0, -2)
    t.chest([(0, S["chest"]), (4, (6, -66, -6), "load"), (H, (18, 18, 6), "hit"), (14, (20, 62, 8), "hold"), (23, (17, 54, 6), "load"), (E, N["chest"])], lead=(1, -2, 1))
    feet(t, [(0, S["fR"], "hold"), (2, S["fR"], "load"), (6, (.56, 1.90, .17, -16)), (H, fR, "hit"), (24, fR, "load"), (32, (.60, 1.00, .05, -20)), (38, N["fR"], "hold"), (E, N["fR"])], [(0, S["fL"], "hold"), (27, S["fL"], "load"), (34, (-.52, 1.20, .07, 4)), (39, N["fL"], "hold"), (E, N["fL"])])
    t.hips([(0, S["hips"]), (4, (.04, 1.40, .10), "load"), (H, (.0, 2.02, .16), "hit"), (14, (.0, 2.10, .16), "hold"), (23, (.0, 2.02, .12), "load"), (32, (.0, 1.0, -.02)), (E, N["hips"])], ends=(0, 10))
    t.hand("R", [(0, S["R"]), (4, (-.20, .96, .16, .0), "load"), (7, (.44, .86, .12, .16), "go"), (H, (.96, .10, .04, .34), "hit"), (11, (.44, -.86, -.02, .24), "go"), (15, (-.30, -.92, .06, .10), "hold"), (23, (-.26, -.90, -.06, .06), "load"), (32, (.40, .06, -.90, .0)), (E, N["R"])])
    t.hand("L", [(0, S["L"]), (5, (.56, -.52, -.64, .04), "load"), (H + 1, (-.50, -.50, -.70, .04), "hit"), (23, (-.46, -.42, -.78, .0), "hold"), (E, PK)])
    t.head([(0, S["head"]), (4, (0, -5, 0), "load"), (H, (4, 3, 1), "hit"), (23, (2, 5, 0)), (E, N["head"])])
    t.blade([(0, *S["bl"]), (4, (-.40, .90, .16), (.90, .42, .0), "load"), (7, (.40, .91, .06), (.91, -.40, .0), "go"), (H, (.97, .20, .02), (.20, -.97, .0), "hit"), (11, (.40, -.91, .0), (-.91, -.40, .0), "go"), (15, (-.78, -.60, .14), (-.60, .78, .0), "hold"), (23, (-.76, -.62, .10), (-.62, .76, .0), "load"), (28, (-.10, -.92, -.30), (-.5, .2, -.8)), (33, (.86, -.10, -.30), (.0, .1, -1)), (37, (.10, .94, -.30), (.0, .1, -1)), (E, *b)])
    return t, [0, E], [H], (23,), ["hit"], [("start", 0), ("LOAD", 4), ("7", 7), ("CUT", 9), ("11", 11), ("through", 15), ("23", 23), ("32", 32), ("end", E)]
S3 = dict(chest=(20, 62, 8), hips=(.0, 2.10, .16), fR=(.52, 2.62, 0, -2), fL=(-.54, 2.10, 0, 4), R=(-.30, -.92, .06, .10), L=(-.50, -.48, -.72, .02), head=(3, 4, 1), bl=((-.78, -.60, .14), (-.60, .78, .0)))
def n4():
    """the fourth: she drops, is not there (5-10), and comes down on them out of the air with the point first. contact 17"""
    E = 62; H = 17; t = take("KagN4", E); b = N["bl"]; S = S3; z = lambda v: ("abs", v); fR, fL = (.58, 1.70, 0, -18), (-.58, 2.70, 0, 4)
    t.chest([(0, S["chest"]), (5, (40, 20, 2), "load"), (10, (-6, -16, -3), "load"), (12, (-10, -18, -3), "load"), (H, (44, 8, 2), "hit"), (24, (52, 10, 2), "hold"), (36, (46, 9, 2), "load"), (E, N["chest"])], lead=(0, 0, 0))
    t.HIPS = False; t.hips([(0, (S["hips"][0], S["hips"][1], z(2.80))), (5, (.0, 2.02, z(2.40)), "load"), (10, (.0, 1.40, z(5.1))), (12, (.0, 1.55, z(4.9)), "load"), (H, (.0, 2.02, z(2.62)), "hit"), (24, (.0, 2.08, z(2.46)), "hold"), (36, (.0, 2.0, z(2.54)), "load"), (50, (.0, .80, z(2.88))), (E, (N["hips"][0], N["hips"][1], z(2.96)))]); t.HIPS = True
    feet(t, [(0, S["fR"], "hold"), (5, S["fR"], "load"), (10, (.56, .10, 2.55, -20)), (13, (.58, .55, 2.25, -20)), (H, fR, "hit"), (38, fR, "load"), (47, (.62, .60, .05, -28)), (55, N["fR"], "hold"), (E, N["fR"])], [(0, S["fL"], "hold"), (5, S["fL"], "load"), (10, (-.50, 2.70, 2.60, 6)), (13, (-.52, 2.90, 2.35, 6)), (H, fL, "hit"), (42, fL, "load"), (51, (-.54, 1.50, .05, 4)), (58, N["fL"], "hold"), (E, N["fL"])])
    t.hand("R", [(0, S["R"]), (5, (.10, -.96, -.26, .16), "load"), (8, (.64, -.50, .40, .16), "go"), (10, (.10, -.10, .98, .16), "load"), (12, (.02, -.12, .98, .16), "load"), (15, (.72, -.20, .56, .24), "go"), (H, (.84, -.28, -.42, .32), "hit"), (24, (.74, -.30, -.60, .26), "hold"), (36, (.74, -.30, -.58, .20), "load"), (48, (.34, .34, -.88, .0)), (E, N["R"])])
    t.blade([(0, *S["bl"]), (5, (-.60, -.80, .10), (-.70, .56, -.30), "load"), (8, (.44, -.60, .66), (.60, .76, .20), "go"), (10, (.62, .0, -.78), (-.78, .0, -.62), "load"), (12, (.60, .0, -.80), (-.80, .0, -.60), "load"), (H, (.80, .0, -.60), (-.60, .0, -.80), "hit"), (24, (.80, .0, -.60), (-.60, .0, -.80), "hold"), (36, (.82, .0, -.57), (-.57, .0, -.82), "load"), (43, (.86, .42, -.28), (.0, .2, -1)), (51, (.10, .95, -.28), (.0, .1, -1)), (E, *b)])
    t.hand("L", [(0, S["L"]), (6, (.40, -.40, .20, .0))] + t.both(10, 37, .46, 2, (.0, -.20, .0)) + [(47, (.30, -.44, -.86, .0)), (E, PK)])
    t.head([(0, S["head"]), (5, (-10, 0, 0), "load"), (10, (16, 0, 0), "load"), (H, (8, 1, 0), "hit"), (36, (4, 0, 0)), (E, N["head"])])
    return t, [0, E], [H], (38,), ["hit"], [("start", 0), ("DROP", 5), ("(gone)", 8), ("ABOVE", 11), ("15", 15), ("DOWN", 17), ("24", 24), ("36", 36), ("48", 48), ("end", E)]
BK = ((-.06, -.62, -.78), (-.99, .06, .03))          # the blade in the sheath on her back: grip over the right shoulder, tip at the left hip
def dash_f():
    """there, deep and long, the blade far behind her. she slides on both feet, comes up out of it into the stance"""
    E = 32; t = take("KagDashF", E); b = N["bl"]; fR, fL = (.70, -1.30, .0, -46), (-.48, 1.62, 0, 2)
    t.chest([(0, (46, -30, -7), "load"), (3, (48, -31, -7), "load"), (12, (36, -34, -5)), (20, (15, -30, -2)), (E, N["chest"])], lead=(1, -2, 1))
    feet(t, [(0, fR, "hold"), (10, fR, "load"), (17, (.66, -.80, .10, -40)), (23, N["fR"], "hold"), (E, N["fR"])], [(0, fL, "hold"), (16, fL, "load"), (23, (-.50, .92, .05, 4)), (28, N["fL"], "hold"), (E, N["fL"])])
    t.hips([(0, (.02, .26, .80), "load"), (3, (.02, .28, .84), "load"), (12, (.02, .24, .62)), (20, (.0, .10, .22)), (E, N["hips"])], ends=(0, 8))
    t.hand("R", [(0, (-.80, .50, -.10, .16), "load"), (4, (-.80, .52, -.06, .16), "load"), (13, (-.66, .56, -.42, .08)), (22, (-.30, .40, -.86, .02)), (E, N["R"])])
    t.blade([(0, (-.96, .22, .10), (-.05, .1, -.99), "load"), (4, (-.95, .26, .14), (-.05, .1, -.99), "load"), (13, (-.90, .40, -.04), (-.15, .1, -.98)), (22, (-.84, .46, -.28), (-.25, .1, -.96)), (E, *b)])
    t.hand("L", [(0, (.62, -.50, -.60, .08), "load"), (5, (.56, -.56, -.60, .08), "load"), (16, (.22, -.42, -.88, .02)), (E, PK)])
    t.head([(0, (2, 0, 0), "load"), (12, (3, 0, 0)), (E, N["head"])])
    return t, [0, E], [], (12,), [], [("THERE", 0), ("3", 3), ("8", 8), ("12", 12), ("17", 17), ("22", 22), ("end", E)]
def dash_b():
    """backwards: she lands low, the front leg long, the point stays on you all the way"""
    E = 32; t = take("KagDashB", E); b = N["bl"]; fR, fL = (.68, -1.05, .0, -50), (-.46, 1.48, 0, 4)
    t.chest([(0, (30, -46, -4), "load"), (3, (33, -47, -4), "load"), (12, (26, -44, -3)), (20, (12, -32, -1)), (E, N["chest"])], lead=(1, -2, 1))
    feet(t, [(0, fR, "hold"), (16, fR, "load"), (22, (.66, -.72, .06, -42)), (27, N["fR"], "hold"), (E, N["fR"])], [(0, fL, "hold"), (9, fL, "load"), (16, (-.48, .95, .12, 4)), (22, N["fL"], "hold"), (E, N["fL"])])
    t.hips([(0, (.0, -.34, .70), "load"), (3, (.0, -.36, .76), "load"), (12, (.0, -.26, .54)), (20, (.0, -.08, .20)), (E, N["hips"])], ends=(0, 8))
    t.hand("R", [(0, (.36, .62, -.62, .10), "load"), (5, (.42, .58, -.60, .12), "load"), (14, (.36, .60, -.70, .06)), (22, (.10, .42, -.88, .02)), (E, N["R"])])
    t.blade([(0, (.94, -.16, .12), (.1, .0, -.99), "load"), (6, (.95, -.14, .16), (.1, .0, -.99), "load"), (14, (.86, .34, .06), (.1, .1, -.99)), (20, (.20, .96, -.18), (.0, .1, -1)), (26, (-.60, .72, -.32), (-.2, .1, -.97)), (E, *b)])
    t.hand("L", [(0, (-.46, -.62, -.62, .06), "load"), (6, (-.42, -.66, -.62, .06), "load"), (16, (-.26, -.46, -.85, .02)), (E, PK)])
    t.head([(0, (2, 0, 0), "load"), (14, (2, 0, 0)), (E, N["head"])])
    return t, [0, E], [], (12,), [], [("THERE", 0), ("3", 3), ("8", 8), ("12", 12), ("17", 17), ("22", 22), ("end", E)]
def side(name, s):
    """s = -1 to her left, 1 to her right: wide on both feet, the body leans against the way, she looks at you all the time"""
    E = 32; t = take(name, E); b = N["bl"]
    if s < 0: fR, fL, yaw, R, bl = (1.18, -.62, .0, -48), (-1.24, .52, 0, 26), -30, (-.44, .84, -.20, .14), ((-.62, .76, .04), (-.2, .1, -.97))
    else: fR, fL, yaw, R, bl = (1.26, -.18, .0, -52), (-1.12, .74, 0, 14), -8, (.10, .92, -.26, .12), ((.42, .88, -.06), (.1, .1, -.98))
    t.chest([(0, (24, yaw, 13 * s), "load"), (3, (27, yaw - 1, 14 * s), "load"), (12, (20, yaw, 9 * s)), (20, (10, -25, 3 * s)), (E, N["chest"])], lead=(1, -2, 1))
    a, z = (12, 24) if s < 0 else (17, 28)
    feet(t, [(0, fR, "hold"), (a, fR, "load"), (a + 6, (.90, -.46, .10, -42)), (z, N["fR"], "hold"), (E, N["fR"])], [(0, fL, "hold"), (29 - a, fL, "load"), (35 - a, (-.82, .50, .07, 14)), (40 - a, N["fL"], "hold"), (E, N["fL"], "hold")] if s > 0 else [(0, fL, "hold"), (17, fL, "load"), (23, (-.82, .48, .07, 14)), (28, N["fL"], "hold"), (E, N["fL"])])
    t.hips([(0, (-.10 * s, .02, .62), "load"), (3, (-.12 * s, .02, .68), "load"), (12, (-.06 * s, .02, .46)), (20, (.0, .0, .18)), (E, N["hips"])], ends=(0, 8))
    t.hand("R", [(0, R, "load"), (5, R, "load"), (14, (R[0] * .7, .62, -.62, .06)), (22, (-.20, .36, -.90, .02)), (E, N["R"])])
    t.blade([(0, *bl, "load"), (5, *bl, "load"), (14, (bl[0][0] - .2, .78, -.16), (-.2, .1, -.97)), (22, (-.70, .62, -.30), (-.25, .1, -.96)), (E, *b)])
    t.hand("L", [(0, (.36, -.66, -.66, .08), "load"), (5, (.32, -.70, -.64, .08), "load"), (16, (.08, -.46, -.88, .02)), (E, PK)])
    t.head([(0, (2, 0, 0), "load"), (14, (2, 0, 0)), (E, N["head"])])
    return t, [0, E], [], (12,), [], [("THERE", 0), ("3", 3), ("8", 8), ("12", 12), ("17", 17), ("22", 22), ("end", E)]
def dash_l(): return side("KagDashL", -1)
def dash_r(): return side("KagDashR", 1)
def sheathe():
    """the end of the storm. She is there, in the middle of it, the blade still out to the side (0-5), and it is all over for her: up with it, over the shoulder (17), home, slowly the last bit, the head goes down with it.
    click 30. Nothing moves (30-52). Then she takes it out again and stands there as before"""
    E = 98; C = 30; t = take("KagSheathe", E); b = N["bl"]; t.TURN = 46; fR, fL = (.74, -.62, 0, -40), (-.66, .66, 0, 10)
    t.chest([(0, (20, 34, 5), "load"), (5, (18, 36, 5), "load"), (12, (4, 6, 0)), (18, (-5, -18, -3)), (C, (6, -20, -3), "hit"), (C + 5, (9, -20, -3), "hold"), (52, (8, -20, -3), "load"), (58, (-5, -4, 0), "go"), (64, (14, 20, 4), "hit"), (72, (15, 6, 2), "hold"), (E, N["chest"])], lead=(0, 0, 0))
    feet(t, [(0, fR, "hold"), (66, fR, "load"), (75, (.68, -.50, .06, -36)), (82, N["fR"], "hold"), (E, N["fR"])], [(0, fL, "hold"), (74, fL, "load"), (83, (-.56, .54, .05, 6)), (90, N["fL"], "hold"), (E, N["fL"])])
    t.hips([(0, (.0, .12, .46), "load"), (5, (.0, .12, .48), "load"), (18, (.0, -.04, .08)), (C, (.0, -.02, .16), "hit"), (52, (.0, -.02, .15), "load"), (64, (.0, .14, .16), "hit"), (E, N["hips"])], ends=(0, 8))
    t.hand("R", [(0, (.20, .96, -.16, .18), "load"), (5, (.14, .97, -.16, .18), "load"), (10, (.36, .52, .76, .24), "go"), (15, (-.10, .30, .95, .30), "go"), (19, (-.22, .26, .94, .30)), (26, (-.36, .24, .90, .14)), (C, (-.43, .22, .88, .0), "hit"), (52, (-.43, .22, .88, .0), "load"), (57, (-.12, .28, .95, .20), "go"), (61, (.62, .30, .72, .26), "go"), (64, (.90, .34, .06, .28), "hit"), (69, (.36, .80, -.48, .12), "go"), (76, (-.10, .72, -.68, .04), "hold"), (E, N["R"])])
    t.blade([(0, (.14, .97, -.20), (-.96, .10, -.2), "load"), (5, (.10, .97, -.20), (-.96, .10, -.2), "load"), (9, (.34, .30, .88), (.88, .0, -.34), "go"), (12, (-.30, .02, .95), (.95, .0, .30), "go"), (15, (-.90, -.30, .30), (-.30, .0, -.95), "go"), (18, (-.30, -.54, -.78), (-.95, .08, .24), "load"), (21, *BK, "load"), (52, *BK, "load"), (55, (-.30, -.52, -.80), (-.95, .10, .28), "load"), (57, (-.90, -.30, .30), (-.30, .0, -.95), "go"), (60, (-.30, .02, .95), (.95, .0, .30), "go"), (62, (.66, .22, .72), (.70, .10, -.70), "go"), (64, (.92, .38, .0), (.10, -.15, -.98), "hit"), (68, (.30, .80, -.52), (-.62, -.10, -.78), "go"), (74, (-.66, .64, -.34), (-.40, .0, -.90), "hold"), (E, *b)])
    t.hand("L", [(0, (-.46, -.56, -.68, .04), "load"), (6, (-.42, -.56, -.71, .04), "load"), (18, (-.02, -.26, -.96, .0)), (C, (.04, -.22, -.97, .0), "hit"), (54, (.04, -.22, -.97, .0), "load"), (64, (-.40, -.70, -.58, .02), "hit"), (76, (-.30, -.60, -.74, .0)), (E, PK)])
    t.head([(0, (4, 0, 0), "load"), (18, (4, 0, 0)), (C, (20, 0, 0), "hit"), (52, (20, 0, 0), "load"), (62, (0, 0, 0)), (E, N["head"])])
    return t, [0, E], [C, 57], (74,), ["click", "drawn"], [("THERE", 0), ("9", 9), ("12", 12), ("15", 15), ("18", 18), ("24", 24), ("CLICK", 30), ("still", 48), ("57", 57), ("61", 61), ("CUT", 64), ("72", 72), ("end", E)]
GD = dict(chest=(9, -30, 2), hips=(.02, -.10, .26), fR=(.70, -.86, 0, -46), fL=(-.60, .84, 0, 6), R=(.70, .52, -.10, .02), head=(5, 3, -2), bl=((.22, -.955, .16), (.97, .21, -.06)))
def guard():
    """3 Crushing Counter, the waiting: in two beats the blade is across (9), then she hardly breathes. Everything about it says: hit me. holds till 78, and if nobody does she lets it sink"""
    E = 112; t = take("KagGuard", E); g = GD; b = N["bl"]
    t.chest([(0, N["chest"]), (6, (2, -46, -3)), (10, (12, -28, 3), "hit"), (18, g["chest"], "hold"), (46, (11, -31, 2.6)), (78, (9, -30, 2), "load"), (96, (7, -26, 1)), (E, N["chest"])], lead=(0, 0, 0))
    feet(t, [(0, N["fR"], "hold"), (1, N["fR"], "load"), (6, (.68, -.70, .06, -42)), (10, g["fR"], "hit"), (84, g["fR"], "load"), (94, N["fR"], "hold"), (E, N["fR"])], [(0, N["fL"], "hold"), (4, N["fL"], "load"), (8, (-.58, .74, .07, 6)), (12, g["fL"], "hit"), (92, g["fL"], "load"), (102, N["fL"], "hold"), (E, N["fL"])])
    t.hips([(0, N["hips"]), (6, (.04, -.04, .10)), (11, (.02, -.08, .32), "hit"), (20, g["hips"], "hold"), (50, (.02, -.09, .29)), (78, g["hips"], "load"), (E, N["hips"])])
    t.hand("R", [(0, N["R"]), (5, (.30, .60, -.72, .0)), (10, (.76, .46, -.02, .05), "hit"), (18, g["R"], "hold"), (50, (.70, .52, -.12, .02)), (78, g["R"], "load"), (90, (.36, .46, -.80, .0)), (E, N["R"])])
    t.blade([(0, *b), (4, (.10, .94, -.30), (-.3, .1, -.9)), (7, (.90, .10, .42), (.40, .20, -.88), "go"), (10, (.26, -.94, .20), (.95, .24, -.06), "hit"), (18, *g["bl"], "hold"), (50, (.215, -.955, .175), g["bl"][1]), (78, *g["bl"], "load"), (87, (.80, -.30, -.40), (.3, .0, -.95)), (98, (.20, .92, -.30), (.0, .1, -1)), (E, *b)])
    t.hand("L", [(0, PK), (6, (.50, -.60, -.50, .0))] + t.both(11, 78, -1.75, 3, (-.42, .0, -.06)) + [(88, (.30, -.46, -.84, .0)), (E, PK)])
    t.head([(0, N["head"]), (10, (7, 2, -2), "hit"), (18, g["head"], "hold"), (50, (6, 3, -2)), (78, g["head"], "load"), (E, N["head"])])
    return t, [0, E], [10, 78], (E,), ["up", "down"], [("start", 0), ("5", 5), ("7", 7), ("UP", 10), ("wait", 20), ("50", 50), ("76", 76), ("88", 88), ("end", E)]
def counter():
    """what one gets: the blow runs off the blade (3), the blade goes up over her head with it, she steps straight in and brings it down with both hands and her whole weight (19)"""
    E = 78; H = 19; t = take("KagCounter", E); g = GD; b = N["bl"]; t.deep = [(H, 50, -.35)]
    t.chest([(0, g["chest"]), (3, (-4, -40, -6), "hit"), (9, (-16, -10, -2)), (14, (-25, -3, 0), "load"), (H, (42, 4, 1), "hit"), (25, (52, 5, 1), "hold"), (50, (48, 5, 1), "load"), (E, N["chest"])], lead=(0, 0, 0))
    feet(t, [(0, g["fR"], "hold"), (4, g["fR"], "load"), (10, (.62, .30, .30, -20)), (H - 1, (.62, 1.52, 0, -8), "hit"), (54, (.62, 1.52, 0, -8), "load"), (64, (.64, .50, .11, -24)), (71, N["fR"], "hold"), (E, N["fR"])], [(0, g["fL"], "hold"), (H, g["fL"], "load"), (24, (-.66, .50, .03, 18)), (28, (-.68, .20, 0, 26), "hold"), (56, (-.68, .20, 0, 26), "load"), (68, N["fL"], "hold"), (E, N["fL"])])
    t.hips([(0, g["hips"]), (3, (.0, -.24, .22), "hit"), (9, (.0, -.02, .06)), (14, (.0, .24, .02), "load"), (H, (.0, .88, .34), "hit"), (25, (.0, .96, .46), "hold"), (50, (.0, .92, .40), "load"), (E, N["hips"])], ends=(4, 10))
    t.hand("R", [(0, g["R"]), (3, (.56, .50, .46, .0), "hit"), (8, (.20, .10, .97, .10)), (14, (-.32, -.24, .92, .12), "load"), (16, (.40, -.24, .88, .20), "go"), (H, (.84, -.32, -.44, .26), "hit"), (25, (.66, -.34, -.68, .20), "hold"), (50, (.66, -.34, -.66, .16), "load"), (62, (.40, .30, -.86, .0)), (E, N["R"])])
    t.blade([(0, *g["bl"]), (3, (.10, -.80, .59), (.98, .16, .04), "hit"), (8, (-.24, -.20, .95), (.95, -.10, .22)), (14, (-.90, .0, .44), (.44, .0, .90), "load"), (16, (-.10, .0, 1.), (1., .0, .10), "go"), (18, (.80, .0, .60), (.60, .0, -.80), "go"), (H, (.88, .0, -.47), (-.47, .0, -.88), "hit"), (25, (.74, .02, -.67), (-.67, .0, -.74), "hold"), (50, (.75, .02, -.66), (-.66, .0, -.75), "load"), (57, (.90, .36, -.22), (-.1, .2, -.95)), (66, (.20, .94, -.28), (.0, .1, -1)), (E, *b)])
    t.hand("L", [(0, t.on_grip(0, -1.75, (-.42, .0, -.06))), (3, (.50, -.66, .52, .0), "hit")] + t.both(9, 50, .48, 2, (.0, -.20, .0)) + [(60, (.34, -.46, -.82, .0)), (E, PK)])
    t.head([(0, g["head"]), (3, (-4, 4, -3), "hit"), (14, (-2, 0, 0), "load"), (H, (18, 1, 0), "hit"), (26, (14, 1, 0), "hold"), (50, (8, 1, 0), "load"), (E, N["head"])])
    return t, [0, E], [3, H], (E,), ["parry", "cut"], [("guard", 0), ("PARRY", 3), ("8", 8), ("LOAD", 14), ("16", 16), ("18", 18), ("DOWN", 19), ("25", 25), ("hold", 48), ("60", 60), ("end", E)]
CLIPS = [go, stab_r, stab_l, stab_u, pierce, plunge, n1, n2, n3, n4, dash_f, dash_b, dash_l, dash_r, sheathe, guard, counter]
OPT = {"KagGo": "lockLegs = true, fadeIn = 0.06", "KagStabR": "lockLegs = true, fadeIn = 0.01", "KagStabL": "lockLegs = true, fadeIn = 0.01", "KagStabU": "lockLegs = true, free = true, fadeIn = 0.01", "KagPierce": "lockLegs = true, fadeIn = 0.01", "KagPlunge": "lockLegs = true, free = true, fadeIn = 0.01", "KagN4": "free = true",
       "KagDashF": "lockLegs = true, fadeIn = 0.01", "KagDashB": "lockLegs = true, fadeIn = 0.01", "KagDashL": "lockLegs = true, fadeIn = 0.01", "KagDashR": "lockLegs = true, fadeIn = 0.01", "KagSheathe": "lockLegs = true, fadeIn = 0.01", "KagGuard": "lockLegs = true", "KagCounter": "lockLegs = true"}
# ------------------------------------------------------------------ how she comes (user, 2026-12-24 16:47: "she should walk up with that head in her hand and toss it to the side instead of picking it up ... blade should be in her sheath
# and have a animation of her pulling it out of the sheath at the end of the animation after shes done throwing the head then do the slash and point at the camera thing")
import numpy as np
import view as V_
from mathutils import Vector as Ve
SM = V_.SH_M; SP = V_.SH_P; HP = V_.HI_P; HM = V_.HI_M
AX = SM[:, 2]                                   # the way into the sheath, seen from the chest (game axes: right, up, back)
GP = SP + SM @ HP                               # where the grip is
BM = SM @ HM                                    # how the blade lies in there: y = along it, -z = its edge
FREE = 2.56                                     # so far it has to come before the point is out
def on(t):          # a point seen from the chest, in the game's axes -> key for hand()
    def at(f, p): q = t.Pos(f) + t.Rot(f) @ Ve((float(p[0]), -float(p[2]), float(p[1]))); return ("at", q.x, q.y, q.z)
    return at
def turned(t):      # a direction seen from the chest, in the game's axes -> (forward, right, up) in the room
    def d(f, v): q = t.Rot(f) @ Ve((float(v[0]), -float(v[2]), float(v[1]))); return (q.y, q.x, q.z)
    return d
LH = (.02, -.31, -.95, .0)          # the left arm with the head in its hand
def insheath(t, F): d = turned(t); return [(f, d(f, BM[:, 1]), d(f, -BM[:, 2])) for f in F]
def carry():
    """slowly, as if she had all day: the thing hangs from her left hand, the right one is empty. 4.2 studs a second (stride / (duty * E / 60)), so no foot slides"""
    from kag10 import loop
    r = loop("KagCarry", 68, N, 2.7, .10, 5, -5, 8, ((.0, .14, -.98, .24), (.0, -.31, -.95, .07)), .10, .57, .05, ((-.6, -.6, .1), (.0, .0, -1)), head=(8, 0, 0)); t = r[0]; t.blade(insheath(t, range(0, 69, 4))); return r
SHIFT = {}          # {clip: [(frame, how far the sheath is pushed down along itself)]}
def show():
    """she stops (0). Lifts it once, beside her, looks at it with her head on one side (18-40): nothing. Out of her way with it, backhand, to her left (56). Before it has landed the right hand is over her shoulder and closes (grip 86),
    the left one holds the end of the sheath at her hip. A breath, a click (94), and out with it: up along the sheath, the left hand pushes the sheath down (out 120), over her head, one cut down through everything (132), round, and the
    point stands still in front of your eyes (164)"""
    T, G, C, O, H, P, E = 56, 86, 94, 120, 132, 164, 244
    t = take("KagShow", E); t.TURN = 46; at = on(t); aR, aL = (.50, -.34, 0, -16), (-.50, .40, 0, 8); wR, wL = (.66, -.58, 0, -34), (-.62, .46, 0, 10); cR, cL = (.52, 1.16, 0, -10), (-.60, -.10, 0, 26); pR, pL = (.46, 1.24, 0, -6), (-.64, -.50, 0, 42)
    t.chest([(0, (5, -5, 0)), (12, (1, -8, 1)), (26, (-1, 9, 3)), (40, (0, 11, 3.5), "load"), (49, (7, -32, -4), "load"), (T, (8, 26, 4), "hit"), (64, (6, 34, 5), "hold"), (76, (1, -6, 0)), (G, (-3, -26, -4), "hit"), (C, (-2, -27, -4.5), "load"), (108, (-6, -8, 1)), (O, (-9, 8, 6), "go"), (126, (-12, 4, 3), "load"), (H, (26, 24, 5), "hit"), (141, (31, 34, 6), "hold"), (149, (24, 6, 0), "load"), (P, (7, 48, 3), "hit"), (172, (8, 52, 3), "hold"), (210, (6.4, 51, 2.6)), (E, (7.6, 52, 3))], lead=(0, 0, 0))
    feet(t, [(0, aR, "hold"), (42, aR, "load"), (49, (.60, -.46, .05, -26)), (54, wR, "hold"), (O + 4, wR, "load"), (H - 5, (.58, .50, .22, -14)), (H - 1, cR, "hold"), (153, cR, "load"), (158, (.48, 1.22, .05, -8)), (162, pR, "hold"), (E, pR, "hold")], [(0, aL, "hold"), (70, aL, "load"), (76, (-.56, .46, .04, 9)), (81, wL, "hold"), (H, wL, "load"), (H + 6, (-.61, .16, .04, 20)), (H + 10, cL, "hold"), (152, cL, "load"), (159, (-.62, -.32, .05, 36)), (P, pL, "hold"), (E, pL, "hold")])
    t.hips([(0, (.0, .0, .05)), (14, (.08, -.05, .05)), (40, (.10, -.05, .06), "load"), (49, (.08, -.08, .12), "load"), (T, (-.05, .04, .10), "hit"), (76, (.0, -.08, .07)), (G, (.05, -.10, .08), "hold"), (C, (.05, -.11, .11), "load"), (O, (-.05, -.02, .04)), (126, (-.02, .12, .04), "load"), (H, (.0, .62, .26), "hit"), (141, (.0, .72, .34), "hold"), (149, (.0, .66, .30), "load"), (P, (.0, .46, .14), "hit"), (174, (.0, .47, .12), "hold"), (E, (.0, .47, .13))], ends=(0, 0))
    # the thing in her left hand, and then the end of the sheath
    s = lambda f: 0. if f <= C - 4 else .16 * W.B.sm((f - C + 4) / 4) if f <= C else .16 + (1.80 - .16) * ((f - C) / (O - C)) ** 1.9          # how far the grip has come up
    d = lambda f: 0. if f <= C else .76 * W.B.sm((f - C) / (O - C)) ** 1.15 if f <= O else .76 * (1 - W.B.sm((f - O - 3) / 12))          # how far the sheath has gone down
    SHIFT["KagShow"] = [(f, d(f)) for f in range(C, O + 17)]
    end = lambda f: SP + SM @ np.array((0, -.02, 1.93 + d(f)))
    t.hand("L", [(0, LH), (12, (.10, -.36, -.92, .0)), (26, (.70, -.56, -.02, .04)), (40, (.72, -.55, .0, .04), "load"), (46, (.80, -.06, -.30, .06)), (49, (.74, .36, -.34, .02), "load"), (53, (.86, -.40, -.06, .20), "go"), (T, (.16, -.97, .16, .24), "hit"), (63, (-.34, -.92, .12, .12), "hold"), (72, (-.36, -.70, -.60, .04))] + [(f, at(f, end(f))) for f in range(G - 4, O + 3, 2)] + [(H, (-.44, -.62, -.62, .04), "hit"), (149, (-.50, -.60, -.62, .04), "load"), (P, ("at", -1.16, -.30, 2.24), "hit"), (E, ("at", -1.16, -.30, 2.24), "hold")])
    up = lambda f: GP - AX * s(f)
    t.hand("R", [(0, (.0, .14, -.98, .0)), (26, (-.06, .16, -.98, .0)), (49, (-.10, .26, -.96, .0)), (60, (-.04, .34, -.93, .0), "load"), (70, (.44, .72, .06, .06)), (78, (.10, .52, .84, .10))] + [(f, at(f, up(f))) for f in range(G, O + 1, 2)] + [(126, (-.26, .26, .94, .30), "load"), (129, (.52, .30, .80, .32), "go"), (H, (.93, -.08, .02, .40), "hit"), (136, (.46, -.80, -.42, .20), "go"), (142, (.20, -.90, -.38, .12), "hold"), (149, (.34, -.86, -.38, .12), "load"), (154, (.74, -.44, -.50, .14), "go"), (159, (.95, .10, -.24, .26), "go"), (P, (.985, .04, .12, .44), "hit"), (172, (.985, .03, .11, .42), "hold"), (210, (.985, .03, .125, .42)), (E, (.985, .03, .11, .42))])
    t.blade(insheath(t, [0] + list(range(20, O + 1, 2))) + [(123, (-.72, -.46, .52), (-.62, .20, -.72), "go"), (126, (-.66, .10, .74), (.72, .10, .66), "load"), (129, (.30, .26, .92), (.94, -.10, -.30), "go"), (H, (.96, -.06, -.16), (-.14, -.50, -.84), "hit"), (135, (.36, -.82, -.44), (-.50, -.52, .60), "go"), (142, (-.42, -.90, -.10), (-.74, .40, -.54), "hold"), (149, (-.34, -.93, -.06), (-.70, .30, -.64), "load"), (154, (.42, -.90, -.10), (.60, .20, -.77), "go"), (159, (.93, -.34, -.10), (.20, .10, -.97), "go"), (P, (.998, .0, .04), DN, "hit"), (172, (.999, .0, .02), DN, "hold"), (210, (.998, .0, .035), DN), (E, (.999, .0, .02), DN)])
    t.head([(0, (8, 0, 0)), (14, (6, 6, 0)), (26, (2, 26, 6)), (40, (3, 27, 8), "load"), (T, (5, 4, 1), "hit"), (76, (5, 0, 0)), (G, (7, -3, -2)), (C, (7, -3, -2), "load"), (O, (2, 0, 1)), (H, (9, 2, 1), "hit"), (149, (8, 0, 0), "load"), (P, (5, 0, 0), "hit"), (E, (5, 0, 0))])
    return t, [0, E], [T, G, C, O, H, P], (E,), ["toss", "grip", "click", "out", "cut", "point"], [("stop", 0), ("12", 12), ("look", 30), ("LOAD", 49), ("TOSS", 56), ("64", 64), ("72", 72), ("GRIP", 86), ("CLICK", 94), ("102", 102), ("108", 108), ("112", 112), ("116", 116), ("OUT", 120), ("123", 123), ("126", 126), ("129", 129), ("CUT", 132), ("136", 136), ("142", 142), ("151", 151), ("157", 157), ("POINT", 164), ("hold", 210)]
CLIPS += [carry, show]
OPT.update({"KagCarry": "loop = true, fadeIn = 0.2", "KagShow": "lockLegs = true"})
def DRAWN(name, f): return False if name == "KagCarry" else f >= 86 if name == "KagShow" else True
