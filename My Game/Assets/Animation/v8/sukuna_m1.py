from fight_core import *
# SUKUNA v6 (user 2026-12-21: "Sukuna punches like to blocky add some life to it"). v5 threw his arms off an upright, level body and stood
# still between hits. Now: he is loose. The hips start every strike, the shoulders roll into it, the arm comes last like the end of a whip,
# it swings past the target and pulls him along; that swing is the next wind-up. Every hit has its own path: straight from the hip,
# over the top, wide and rising, and a kick he folds up for and lets go of.
# He steps in once (right foot) and turns over that base; the back leg comes through as the kick. His legs stay under him and long
# (au = 1): his trousers are one stiff piece on the chest, a bent-away leg comes out of them like a slab.
SST = dict(root=(1, -12, 3), p=(.05, -.10, .02), rf=(.56, 0, .22), lf=(-.52, 0, -.20), ry=-20, ly=4, au=1, cr=.13, ra=(.02, .19, -1, -.02), la=(.15, -.15, -1, -.02), head=(3, 0, -3))
SCUTS = [0, .50, .97, 1.50, 2.53]; SHITS = [.24, .73, 1.24, 1.90]
FLOW = {"ra": (27, .56), "la": (27, .56), "head": (21, .72), "p": (40, .82), "cr": (28, .62)}
TIGHTS = {"ra": [(.175, .265), (1.195, 1.265)], "la": [(.695, .755)], "p": [(.21, .26), (.70, .75), (1.21, 1.26), (1.86, 1.92)]}
def suk_m1():
    c = Clip("SukunaM1", SST, lag=(0, 0), flow=FLOW, tight=TIGHTS)
    # ---- 1 straight from the hip: sinks back on the turn, the hand is still hanging behind him when the shoulders already go
    c.k(.08, root=(4, -30, 3), p=(.09, -.2, .13), cr=.24, ra=(-.45, .30, -.85, -.06), la=(.40, -.04, -.92, -.04), rf=(.56, .06, .12), head=(2, 0, 3))
    c.k(.14, root=(4, -42, 4), p=(.10, -.2, .17), cr=.30, ra=(-.78, .36, -.54, -.05), la=(.62, .06, -.78, -.05), rf=(.56, .12, -.16))
    c.k(.19, root=(-5, 0, 1), p=(.04, -.2, -.14), cr=.24, ra=(.12, .22, -.96, .02), la=(.30, -.20, -.93, 0), rf=(.50, .07, -.56))
    c.k(.24, "sharp", "hit1", root=(-15, 50, 4), p=(-.04, -.2, -.58), cr=.05, ra=(1, -.10, .10, .38), la=(-.52, -.42, -.74, 0), rf=(.42, 0, -.88), ry=16, ly=26, head=(-1, 4, -5), rt=40)
    c.k(.285, root=(-19, 62, 6), p=(-.06, -.2, -.70), cr=.09, ra=(1, -.18, .02, .46), la=(-.72, -.48, -.48, 0), ry=28, ly=34)
    c.k(.38, root=(-14, 64, 3), p=(-.06, -.2, -.66), cr=.14, ra=(.84, -.28, -.46, .12), la=(-.78, -.50, -.36, 0), lf=(-.52, .05, -.26), head=(0, 6, 0), rt=12)
    # ---- 2 over the top with the arm that swung back
    c.k(.50, root=(-6, 71, 1), p=(-.07, -.2, -.52), cr=.18, ra=(.55, -.16, -.82, -.02), la=(-.76, -.60, -.10, 0), lf=(-.52, 0, -.32), ry=36, ly=44, rt=0, head=(1, 8, 3))
    c.k(.59, root=(1, 77, -1), p=(-.06, -.2, -.46), cr=.08, ra=(.64, -.10, -.76, -.04), la=(-.56, -.74, .34, 0))
    c.k(.665, root=(-7, 28, -2), p=(-.02, -.2, -.64), cr=.12, ra=(.30, .10, -.95, 0), la=(.12, -.58, .80, .06), lf=(-.52, .05, -.40), ry=20, ly=16)
    c.k(.73, "sharp", "hit2", root=(-21, -42, -3), p=(.08, -.2, -.90), cr=.08, ra=(-.50, .48, -.72, 0), la=(1, .02, -.02, .38), lf=(-.52, .03, -.72), ry=-10, ly=-26, head=(-3, -4, 5), lt=-40)
    c.k(.775, root=(-24, -56, -6), p=(.10, -.2, -.98), cr=.16, ra=(-.74, .56, -.38, 0), la=(.80, .22, -.56, .32), lf=(-.52, 0, -.82), ry=-26, ly=-40)
    c.k(.87, root=(-19, -63, -5), p=(.10, -.2, -.92), cr=.20, ra=(-.70, .64, -.30, 0), la=(.40, .26, -.88, .02), head=(0, -5, 0), lt=-10)
    # ---- 3 wide and rising: he comes up out of the crouch into it
    c.k(.97, root=(-13, -67, -3), p=(.10, -.2, -.84), cr=.14, ra=(-.62, .56, -.55, 0), la=(.22, .16, -.96, -.02), lt=0, head=(1, -8, -3), ry=-36, ly=-48)
    c.k(1.075, root=(-13, -76, -2), p=(.10, -.2, -.80), cr=.30, ra=(-.82, .52, -.24, 0), la=(.50, .22, -.84, -.04), head=(0, -8, -5))
    c.k(1.165, root=(-13, -24, -4), p=(.04, -.2, -.86), cr=.26, ra=(.02, .98, -.20, .06), la=(.10, -.16, -.98, 0), ry=-4, ly=-14)
    c.k(1.24, "sharp", "hit3", root=(-6, 34, -8), p=(-.05, -.2, -.96), cr=.03, ra=(1, 0, .20, .30), la=(-.42, -.50, -.76, 0), ry=22, ly=20, head=(2, 6, -7), rt=30)
    c.k(1.285, root=(-1, 58, -8), p=(-.08, -.2, -.98), cr=.02, ra=(.64, -.74, .22, .22), la=(-.62, -.46, -.64, 0), ry=36, ly=36)
    c.k(1.385, root=(2, 74, -5), p=(-.08, -.2, -.92), cr=.08, ra=(.08, -.98, .02, .06), la=(-.72, -.30, -.63, 0), ry=44, ly=46, head=(2, 8, 0), rt=0)
    # ---- 4 the swing turns him side-on; the back knee comes up through it, he folds over it, and lets it go
    c.k(1.50, root=(-3, 66, -2), p=(.0, -.2, -.88), cr=.14, ra=(-.06, -.82, -.56, 0), la=(-.62, -.50, -.60, 0), lf=(-.48, .14, -.58), ly=44, ry=40, head=(1, 4, 0))
    def knee(t, q, r, d, n, mode="auto", ev=None, **kw): c.k(t, mode, ev, root=q, p=r, lf=foot_at(-1, q, (r[0], -.10, r[2]), d, n, kw.get("ly", 0)), **kw)
    knee(1.62, (2, 34, 2), (.10, -.2, -.80), (.52, -.10, -.86), 1.70, cr=.10, ly=26, ry=30, ra=(.36, -.30, -.88, 0), la=(-.50, -.52, -.69, 0))
    knee(1.735, (-5, 14, 3), (.15, -.2, -.70), (.92, -.02, -.38), 1.62, cr=.12, ly=12, ry=20, ra=(.70, -.10, -.70, 0), la=(-.52, -.40, -.75, 0), head=(-1, 0, 4))
    knee(1.82, (-9, 9, 4), (.16, -.2, -.66), (.96, .0, -.22), 1.56, cr=.18, ly=8, ra=(.80, -.08, -.59, 0), la=(-.58, -.38, -.72, 0))
    knee(1.90, (22, -22, -5), (.16, -.2, -1.00), (.95, .02, .24), 2.12, "sharp", "hit4", cr=.02, ly=-6, ry=4, ra=(-.10, .52, -.84, 0), la=(-.18, -.62, -.76, 0), head=(5, -2, -3))
    knee(1.945, (28, -29, -6), (.16, -.2, -1.10), (.94, .02, .30), 2.14, cr=.0, ly=-8, ra=(-.60, .60, -.52, 0), la=(.02, -.80, -.60, 0))
    knee(2.06, (24, -26, -5), (.16, -.2, -1.04), (.96, .02, .22), 2.10, cr=.04, ly=-8, ra=(-.62, .50, -.60, 0), la=(.12, -.66, -.74, 0), ry=2)
    c.k(2.20, "sharp", root=(-14, -10, 1), p=(.04, -.2, -.96), cr=.34, lf=(-.52, 0, -1.16), ly=0, ry=-6, ra=(.34, .36, -.87, 0), la=(.38, -.34, -.86, 0), head=(-2, 0, 0))
    c.k(2.28, root=(-16, -12, 1), p=(.03, -.2, -.94), cr=.40, ra=(.48, .28, -.83, 0), la=(.52, -.26, -.81, 0))
    c.k(2.41, root=(3, -14, 4), p=(.05, -.2, -.60), cr=.14, lf=(-.52, .07, -.86), rf=(.50, .04, -.60), ra=(-.04, .26, -.96, 0), la=(.10, -.22, -.97, 0), ry=-14, head=(6, 0, -5))
    c.k(2.53, "stop", **{**SST, "p": (.05, -.10, -.42), "rf": (.56, 0, -.22), "lf": (-.52, 0, -.64)}); return c
if __name__ == "__main__":
    import film, poke
    c = suk_m1(); rows = c.bake(); print(report(c, rows)); print(trouble(c, 6)); poke.table(c, 4, rows)
    film.film(c, 0, 1.25, "/tmp/w/s1.jpg", cams=("g", "q", "s"), size=215, cols=13, step=1/20, rows=rows)
    film.film(c, 1.25, 2.53, "/tmp/w/s2.jpg", cams=("g", "q", "s"), size=215, cols=13, step=1/20, rows=rows, trails=("rarm", "lleg"))
