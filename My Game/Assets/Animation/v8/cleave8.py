# CLEAVE v8 (2026-12-22, user): "more life and malice": the arm comes up like an uppercut, takes the throat, lifts; he looks them over, cuts them
# apart, loses interest and tosses the body aside like a stuffed animal he is done with -- without even looking where it lands.
import air8 as B, r6lib as A, math
from air8 import curve, sm
S = dict(chest=(-1, -12, -3), hips=(.05, -.02, .13), R=(.02, .19, -1, -.02), L=(.15, -.15, -1, -.02), fR=(.56, -.22, 0, -20), fL=(-.52, .20, 0, 4), head=(-3, 0, 3))
GRIP, GAP, N, TOSS, END = 41, 6.3, 8, 112, 160          # first cut, frames between cuts, cuts, hand opens, end
CUT = [round(GRIP + GAP * i) for i in range(N)]
CUTS = [0, END]; HITS = [7, TOSS]; LIMBS = ("rarm", "rarm"); EXITS = (END,)
LOW = dict(chest=(33, -42, -6), hips=(.04, .06, .30), R=(-.72, .36, -.60, .02), L=(.62, -.30, -.62, -.06), fR=(.62, -1.12, 0, -34), fL=(-.52, .78, 0, 8), head=(6, -4, 0))
def lunge():
    A.build("Lunge"); t = B.Take("Lunge", 25); c = LOW["chest"]
    t.chest([(0, S["chest"]), (5, (30, -36, -6)), (9, c, "hold"), (25, (c[0] - 2, c[1] - 5, c[2]))])
    gR = [(0, S["fR"], "hold"), (3, S["fR"], "load"), (8, (.60, -1.30, .34, -34)), (25, (*LOW["fR"][:2], .22, -34), "hold")]; gL = [(0, S["fL"], "hold"), (5, (-.50, .72, .26, 6)), (11, (-.52, .92, .20, 8)), (25, (-.52, .80, .10, 8), "hold")]
    t.feet("R", gR); t.feet("L", gL); H = [(0, S["hips"]), (3, (.05, -.06, .34), "load"), (9, (.04, .10, ("abs", 2.60))), (25, (.04, .06, ("abs", 2.58)))]; t.hips(H); t.feet("R", gR); t.feet("L", gL)
    t.hand("R", [(0, S["R"]), (4, (.10, .30, -.92, -.10)), (9, (-.66, .38, -.64, .04)), (25, (-.76, .36, -.54, .02))]); t.hand("L", [(0, S["L"]), (6, (.66, -.26, -.62, 0)), (25, (.60, -.32, -.64, -.04))])
    t.head([(0, S["head"]), (7, (4, -2, 0)), (25, LOW["head"])]); return t
def make():
    A.build("Cleave"); t = B.Take("Cleave", END); g = lambda i: CUT[i]
    # user 2026-12-22: "I don't like the jiggle he does when he cleaves them". Nothing of him answers to the single cuts any more: one flick of the
    # left hand starts them, then he stands dead still and only looks (one slow lean, one slow tilt of the head over all eight)
    t.chest([(0, LOW["chest"]), (4, (24, -20, -2)), (7, (6, 18, 4)), (12, (-11, 34, 6)), (17, (-14, 37, 6), "hold"), (25, (-5, 31, 5)), (33, (2, 27, 7), "hold"), (38, (4, 26, 6)), (43, (-1, 30, 6)), (70, (-5, 31, 7)), (87, (-5, 31, 6))]
            + [(90, (3, 27, 3), "hold"), (97, (9, 46, -3)), (104, (11, 62, -7), "load"), (108, (8, 28, -2)), (112, (4, -16, 3)), (118, (6, -52, 9), "hold"), (128, (4, -46, 7)), (140, (0, -24, -1)), (150, (-1, -14, -4)), (END, S["chest"])])
    gR = [(0, LOW["fR"], "hold"), (5, LOW["fR"], "load"), (11, (.60, -.62, .10, -34)), (16, (.60, -.52, 0, -32), "hold"), (103, (.60, -.52, 0, -32), "load"), (109, (.74, -.20, .10, -40)), (114, (.86, .02, 0, -46), "hold"), (134, (.86, .02, 0, -46), "load"), (140, (.70, -.12, .12, -30)), (146, S["fR"], "hold"), (END, S["fR"])]
    gL = [(0, LOW["fL"], "hold"), (106, LOW["fL"], "load"), (113, (-.52, .78, 0, -14), "hold"), (145, (-.52, .78, 0, -14), "load"), (150, (-.52, .48, .12, -4)), (155, S["fL"], "hold"), (END, S["fL"])]
    t.feet("R", gR); t.feet("L", gL)
    H = [(0, LOW["hips"]), (4, (.04, .22, .28)), (8, (.02, .42, .08)), (13, (.0, .46, -.02)), (18, (.0, .46, -.03), "hold"), (26, (.02, .42, .06)), (38, (.03, .40, .08)), (44, (.03, .38, .06)), (87, (.02, .35, .05))] \
        + [(91, (.04, .36, .12), "hold"), (98, (-.06, .34, .16)), (104, (-.14, .32, .20), "load"), (112, (.26, .34, .10)), (118, (.40, .34, .14), "hold"), (130, (.38, .32, .12)), (142, (.18, .16, .12)), (END, S["hips"])]
    t.hips(H)
    # the right arm: comes up from behind him in one line, takes the throat (frame 7) and carries on up
    grip = lambda f, r, u, s: (f, (.74, r, u, s))
    cuts = [(46, (.77, -.05, .69, .06)), (72, (.74, -.05, .77, .14)), (87, (.74, -.05, .78, .15))]
    t.hand("R", [(0, LOW["R"]), (2, (-.36, .28, -.88, .0), "load"), (5, (.66, .06, -.74, .14), "drive"), (7, (.93, -.04, .28, .34), "hit"), (11, (.80, -.05, .62, .36)), (16, (.62, -.05, .82, .34), "hold"), (24, (.78, -.05, .66, .16)), (32, (.80, -.06, .62, -.04), "hold"), (35, (.80, .02, .56, .04)), (38, (.78, -.06, .66, .02))] + cuts
           + [(91, (.80, -.04, .56, .12), "hold"), (98, (.66, -.50, .52, .20)), (104, (.46, -.80, .46, .26), "load"), (108, (.90, -.18, .40, .36), "drive"), (112, (.74, .62, .40, .50), "hit"), (118, (-.10, .95, .34, .34), "hold"), (129, (.04, .90, -.14, .20)), (142, (.08, .44, -.89, .02)), (END, S["R"])])
    # the left does nothing at all at first, then turns up at his side as if he were weighing something, and drops again
    t.hand("L", [(0, LOW["L"]), (7, (-.30, -.44, -.80, .02)), (14, (-.52, -.60, -.60, .08), "hold"), (26, (-.16, -.40, -.90, .0)), (33, (-.10, -.44, -.89, -.02), "hold"), (38, (.02, -.34, -.94, -.10), "load"), (41, (.44, -.80, -.30, .12), "hit"), (47, (.36, -.88, -.24, .10)), (72, (.30, -.90, -.28, .09)), (86, (.26, -.88, -.36, .08)), (95, (.02, -.62, -.78, .04), "hold"), (104, (-.36, -.62, -.68, .06)), (112, (.18, -.70, -.68, .06)), (118, (.36, -.46, -.80, .02), "hold"), (132, (.18, -.30, -.93, .0)), (END, S["L"])])
    t.head([(0, LOW["head"]), (7, (-4, 2, 0)), (15, (-15, 3, 4)), (25, (-13, 1, 12)), (34, (-9, -2, 19), "hold"), (44, (-8, 0, 15)), (70, (-13, 3, 3)), (90, (-8, 8, -6)), (104, (-3, 21, -5)), (114, (-4, 21, 2)), (126, (-5, 14, 5)), (END, S["head"])])
    # (user 2026-12-22: "his head like twitches at the end of cleave": no neck crack, no hand shake after the throw. One slow move, then he is done)
    t.mark(grab=7, cut1=CUT[0], cut8=CUT[-1], toss=TOSS); return t
POSES = [("low", 0), ("drive", 4), ("GRAB", 7), ("up", 11), ("lift", 17), ("look", 26), ("close", 34), ("CUT 1", 41), ("cut 2", 47), ("cut 5", 66), ("CUT 8", 85), ("bored", 91), ("swing", 98), ("load", 104), ("drive", 108), ("TOSS", 112), ("follow", 117), ("shake", 127), ("shake", 134), ("neck", 141), ("roll", 149), ("end", 160)]
# ------------------------------------------------------------------ the body in his hand
THROAT = A.Vector((0, 1.05, -.30))         # where he holds them, seen from their HumanoidRootPart (roblox axes)
def carry(rows):
    """hangs the victim from his fist. -> [(frame, hand point, rotation matrix)] in his own space (roblox axes, scale 1).
       swing: how far the legs hang (towards him, to his right), keyed like a weight on a string: always late, always past the middle"""
    import inspect7 as I
    P = [I.tip(r, "rarm") for r in rows]; V = A.Vector; out = []; g = CUT
    # through the cuts he sways slowly, like something heavy on a hook (no jerk per cut)
    near = curve([(7, 0), (10, 9), (13, 6), (19, -15), (26, 5), (33, -6), (39, -1), (46, -9), (62, -3), (78, -8), (90, -2), (99, -3), (105, -10), (109, -24), (TOSS, -36)])
    side = curve([(7, 0), (12, 3), (19, -4), (27, 4), (35, -2), (39, 0), (48, 6), (66, -5), (84, 4), (92, 3), (99, 24), (104, 2), (107, -36), (110, -62), (TOSS, -74)])
    turn = curve([(7, 0), (14, 6), (24, -5), (38, 2), (48, -8), (68, 7), (86, -4), (93, 0), (100, 16), (106, -20), (TOSS, -46)])
    for f in range(7, TOSS + 1):
        a, b, y = (math.radians(q(f)) for q in (near, side, turn)); face = math.pi * .0 + math.atan2(-(P[f].x - rows[f][3]), -(P[f].z - rows[f][5])) * .5
        R = A.Matrix.Rotation(b, 3, 'Z') @ A.Matrix.Rotation(-a, 3, 'X') @ A.Matrix.Rotation(math.pi + y + face, 3, 'Y'); out.append((f, P[f], R))
    return out
