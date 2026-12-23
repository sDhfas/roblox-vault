from fight_core import *
# YUKI v6 (user 2026-12-21: "i had yuki doing a back kick as her finisher", "i dont really like the pose she is doing none of them
# transfer well"). Low, loose hands (never a raised guard: an R6 arm has no elbow, a guard is a plank), a bladed springy stance.
# One movement from the first punch to the last kick: every follow-through IS the next wind-up, and from the hook on she only ever
# turns one way: hook -> spin on the front foot -> both hands on the floor -> mule kick -> pushes off the hands -> comes round into her stance.
# au = 1: the hips ride on the legs (low = wide), so no leg disappears into the body and sticks out through her clothes.
ST = dict(root=(-8, -28, 0), p=(0, -.24, .02), lf=(-.46, 0, -.88), rf=(.62, 0, .80), ly=-8, ry=-38, au=1, cr=.30,
          la=(.50, .06, -.86, -.05), ra=(-.20, .40, -.89, -.04), head=(0, 0, 0))
CUTS = [0, .47, .94, 1.41, 2.28]; HITS = [.20, .67, 1.17, 1.64]
FLOW = {"ra": (34, .62), "la": (34, .62), "head": (26, .80), "p": (46, .85), "cr": (34, .60)}
TIGHTS = {"la": [(.165, .225), (1.135, 1.195), (1.50, 1.86)], "ra": [(.635, .695), (1.50, 1.86)], "p": [(.17, .22), (.64, .69), (1.14, 1.19), (1.46, 1.84)], "head": [(1.55, 1.80)]}
def m1():
    c = Clip("YukiM1", ST, lag=(0, 0), flow=FLOW, tight=TIGHTS)
    # ---- 1 left straight: the arm drops back past the hip, the band stretches, then it is let go. Front foot steps in
    c.k(.075, root=(-2, 8, 1), p=(.05, -.3, .18), cr=.40, la=(-.52, -.30, -.80, -.08), ra=(.40, .12, -.90, -.06), lf=(-.47, .07, -.84), head=(0, 0, 3))
    c.k(.115, root=(-1, 14, 1), p=(.05, -.3, .22), cr=.44, la=(-.70, -.34, -.66, -.06), ra=(.55, .10, -.83, -.06), lf=(-.48, .10, -.90))
    c.k(.155, root=(-8, -14, 0), p=(.02, -.3, -.10), cr=.36, la=(.20, -.22, -.96, .02), ra=(.20, .22, -.95, -.02), lf=(-.48, .07, -1.00))
    c.k(.20, "sharp", ev="hit1", root=(-15, -50, -3), p=(.07, -.3, -.52), cr=.20, la=(1, .04, .08, .36), ra=(-.50, .42, -.76, 0), lf=(-.48, 0, -1.06), ly=-24, head=(1, -4, -4), lt=-35)
    c.k(.24, root=(-17, -58, -3), p=(.09, -.3, -.62), cr=.28, la=(1, .10, .04, .42), ra=(-.70, .46, -.56, 0), ly=-30)
    c.k(.34, root=(-14, -59, -2), p=(.09, -.3, -.55), cr=.34, la=(.90, .20, -.30, .08), ra=(-.76, .44, -.46, -.02), rf=(.62, .07, .56), ry=-50, head=(0, -2, 0), lt=-10)
    # ---- 2 right straight out of the same turn: she is wound up already, the back leg drives through
    c.k(.47, root=(-9, -64, -1), p=(.09, -.3, -.44), cr=.28, la=(.62, .16, -.76, -.05), ra=(-.80, .42, -.40, -.02), rf=(.62, 0, .36), head=(0, 2, 4), lt=0)
    c.k(.555, root=(-8, -69, -1), p=(.08, -.3, -.38), cr=.38, la=(.66, .10, -.72, -.05), ra=(-.84, .40, -.32, -.02), ly=-34)
    c.k(.615, root=(-13, -22, 0), p=(.02, -.3, -.56), cr=.30, la=(.30, -.12, -.94, 0), ra=(.12, .24, -.96, .02), rf=(.61, .10, -.10), ry=-16, lf=(-.47, .04, -.98), ly=-8)
    c.k(.67, "sharp", ev="hit2", root=(-19, 44, 4), p=(-.07, -.3, -.80), cr=.16, la=(-.55, -.48, -.68, 0), ra=(1, -.05, .02, .38), rf=(.60, .02, -.58), ry=28, lf=(-.47, 0, -.88), ly=16, head=(2, 5, 5), rt=35)
    c.k(.71, root=(-22, 54, 4), p=(-.10, -.3, -.90), cr=.24, la=(-.68, -.52, -.56, 0), ra=(1, -.12, -.06, .44), rf=(.60, 0, -.66), ry=36, ly=24)
    c.k(.81, root=(-17, 56, 3), p=(-.11, -.3, -.82), cr=.32, la=(-.66, -.58, -.52, 0), ra=(.82, -.22, -.54, .08), head=(0, 2, 0), rt=10)
    # ---- 3 left hook: the arm that swung back comes all the way round, she leans into the turn
    c.k(.94, root=(-11, 62, 1), p=(-.12, -.3, -.72), cr=.26, la=(-.62, -.62, -.52, 0), ra=(.52, -.04, -.86, -.05), head=(0, -2, -4), rt=0)
    c.k(1.045, root=(-9, 68, 1), p=(-.13, -.3, -.66), cr=.40, la=(-.72, -.62, -.38, 0), ra=(.60, .02, -.80, -.05), ly=30, ry=40)
    c.k(1.11, root=(-11, 26, 4), p=(-.05, -.3, -.70), cr=.30, la=(.16, -.97, -.12, .06), ra=(.10, .30, -.95, 0), ly=2, ry=20)
    c.k(1.17, "sharp", ev="hit3", root=(-11, -30, 7), p=(.08, -.3, -.80), cr=.10, la=(1, -.08, .14, .30), ra=(-.45, .52, -.72, 0), ly=-40, ry=-6, head=(2, -5, -7), lt=-30)
    c.k(1.21, root=(-10, -53, 6), p=(.11, -.3, -.80), cr=.16, la=(.66, .74, .10, .20), ra=(-.62, .30, -.72, 0), ly=-60, rf=(.58, .05, -.52), ry=-24)
    # ---- 4 the hook never stops: it pulls her round on the front foot, down onto her hands, and the back leg comes out
    c.k(1.29, root=(-7, -76, 4), p=(.10, -.34, -.74), cr=.26, la=(.10, .98, -.18, .06), ra=(-.80, -.10, -.60, 0), ly=-90, rf=(.48, .12, -.34), ry=-54, head=(0, -14, 0), lt=0)
    c.k(1.41, root=(4, -112, 0), p=(.06, -.56, -.60), au=.35, la=(-.62, .56, -.55, 0), ra=(-.72, -.58, -.38, 0), ly=-124, lf=(-.36, .05, -.98), rf=(.38, .36, -.30), ry=-108, head=(-4, -40, 0))
    root = (54, -156, 0); p = (.02, -1.04, -.24)
    c.k(1.485, root=root, p=p, au=0, la=hand_at(-1, root, p, (-.95, .62, -2.60)), ra=hand_at(1, root, p, (-.80, -.62, -2.60)), ly=-160, lf=(-.14, .06, -1.06), rf=(.16, .74, .20), ry=-160, nk=(18, 40, 0), nw=.55, head=(-20, -95, 0))
    H = dict(la=(-1.02, .80, -2.92), ra=(-1.02, -.70, -2.92))
    def hands(q, r, **kw): return dict(root=q, p=r, la=hand_at(-1, q, r, H["la"]), ra=hand_at(1, q, r, H["ra"]), **kw)
    c.k(1.545, **hands((96, -178, 0), (.02, -1.27, .16)), ly=-184, lf=(.04, 0, -1.06), rf=(-.02, .34, -.40), ry=-180, nk=(38, 26, 0), nw=1, head=(-30, -180, 0))
    def kick(t, q, r, d, n, mode="auto", ev=None, **kw): c.k(t, mode, ev, **hands(q, r), rf=foot_at(1, q, r, d, n, kw.get("ry", -180)), **kw)
    kick(1.595, (103, -180, 0), (.02, -1.29, .10), (.80, .04, -.60), 1.75, ly=-186, ry=-180)
    kick(1.64, (110, -183, 0), (.02, -1.28, -.02), (.92, .06, .40), 2.12, "sharp", "hit4", ly=-188, ry=-180, nk=(46, 34, 0))
    kick(1.68, (113, -185, 0), (.02, -1.27, -.08), (.90, .06, .46), 2.14, ly=-188, ry=-180)
    kick(1.80, (111, -185, 0), (.02, -1.30, -.04), (.91, .06, .42), 2.13, ly=-190, ry=-182)
    # pushes off, the kicking leg swings down and round and pulls her back up
    root = (62, -216, 0); p = (.04, -.80, -.16)
    c.k(1.91, root=root, p=p, la=(-.66, .52, -.55, 0), ra=(-.62, -.46, -.64, 0), ly=-216, lf=(-.02, 0, -1.08), rf=(.46, 1.30, -1.90), ry=-214, nk=(20, 10, 0), nw=.55, head=(-10, -268, 0))
    c.k(2.00, root=(16, -288, 0), p=(.04, -.36, -.42), au=.3, cr=.2, la=(-.30, .30, -.90, 0), ra=(-.10, -.70, -.70, 0), ly=-290, lf=(-.28, .10, -1.12), rf=(.84, .34, -.40), ry=-300, nw=0, head=(0, -338, 0))
    c.k(2.09, root=(-8, -360, 2), p=(.02, -.34, -.40), au=1, cr=.34, la=(.30, -.10, -.95, -.02), ra=(.35, .30, -.88, 0), ly=-352, lf=(-.46, 0, -1.20), rf=(.68, 0, .46), ry=-376, head=(0, -362, 0))
    END = {**ST, "root": (-8, -388, 0), "ly": -368, "ry": -398, "head": (0, -360, 0), "lf": (-.46, 0, -1.20), "rf": (.62, 0, .48), "p": (0, -.24, -.30)}
    c.k(2.16, root=(-11, -395, 0), p=(.0, -.3, -.34), cr=.42, la=(.60, .06, -.80, -.04), ra=(-.34, .42, -.84, 0), ly=-370, rf=(.62, 0, .48), ry=-398)
    c.k(2.28, "stop", **END); return c
if __name__ == "__main__":
    import film, poke
    c = m1(); rows = c.bake(); print(report(c, rows)); print(trouble(c, 6)); poke.table(c, 4, rows)
    film.film(c, 0, .96, "/tmp/w/y1.jpg", cams=("g", "q", "s"), size=230, cols=11, step=1/20, rows=rows)
    film.film(c, .95, 2.28, "/tmp/w/y2.jpg", cams=("g", "q", "s"), size=230, cols=11, step=1/20, rows=rows, trails=("rleg", "larm"))
