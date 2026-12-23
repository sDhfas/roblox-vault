# inspect7.py -- looks at a clip the way an animation lead would. Works on ROWS (what the game gets), so it can judge any clip, old or new.
#   check(...)  numbers with a limit, each one is something that made our clips look machine-made
#   sheet(...)  contact sheet: named poses x front / side / three-quarter / player camera, path of the fist, silhouettes, speed graph
import sys, os; sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))      # fight_core, combat_clips ... live one folder up
import math, numpy as np, cv2
from fight_core import R, parts, corners, sole, FIST, Vector
PART = {"chest": "torso", "head": "head", "rarm": "rarm", "larm": "larm", "rleg": "rleg", "lleg": "lleg"}
BGR = {"chest": (190, 90, 30), "head": (90, 120, 170), "rarm": (50, 50, 215), "larm": (60, 160, 50), "rleg": (0, 150, 215), "lleg": (170, 60, 140)}
CAMS = {"front": (.5, 1.2, -11), "side": (-10.8, .4, -1.2), "3/4": (7.2, 2.4, -7.2), "player": (2.6, 4.4, 10.5)}
def _ang(a, b): d = math.degrees(a.rotation_difference(b).angle) % 360; return min(d, 360 - d)
def tip(row, k):
    M, o = parts(row)[k]
    if k in ("rarm", "larm"): return o + M @ Vector((.5 if k == "rarm" else -.5, -FIST, 0))
    return sole(k, M, o)[0]
def measure(rows):
    n = len(rows); P = [parts(r) for r in rows]
    Q = {k: [p[v][0].to_quaternion() for p in P] for k, v in PART.items()}
    return {k: np.array([0] + [_ang(q[i-1], q[i]) for i in range(1, n)]) for k, q in Q.items()}, {k: np.array([tuple(tip(r, k)) for r in rows]) for k in ("rarm", "larm", "rleg", "lleg")}
def inside_body(row):
    """deepest point of a forearm / hand inside chest or head (studs)"""
    p = parts(row); worst = 0
    for k, s in (("rarm", .5), ("larm", -.5)):
        M, o = p[k]
        for y in (-1.5, -1.1, -.8):
            for x in (-.4, 0, .4):
                for z in (-.4, .4):
                    q = o + M @ Vector((s + x, y, z))
                    for b, (sx, sy, sz), c in (("torso", (1, 1, .5), (0, 0, 0)), ("head", (.6, .58, .6), (0, .55, 0))):
                        B, bo = p[b]; l = B.transposed() @ (q - bo) - Vector(c); worst = max(worst, min(sx - abs(l.x), sy - abs(l.y), sz - abs(l.z)))
    return max(0, worst)
def slap(rows, h, k, n=4, back=6):
    """(angle between the way the fist flies and the way the arm points in the last n frames, widest bulge of the path away from the straight line)"""
    a, w = [], []
    for f in range(h - n + 1, h + 1):
        v = tip(rows[f], k) - tip(rows[f-1], k)
        if v.length > .05: a.append(math.degrees(v.angle(parts(rows[f])[k][0] @ Vector((0, -1, 0))))); w.append(v.length)
    P = np.array([tuple(tip(rows[f], k)) for f in range(h - back, h + 1)]); u = (P[-1] - P[0]) / (np.linalg.norm(P[-1] - P[0]) + 1e-9); D = (P - P[0]) - np.outer((P - P[0]) @ u, u)
    return sum(x * y for x, y in zip(a, w)) / max(1e-9, sum(w)), float(np.linalg.norm(D, axis=1).max())
def leg_top(row, k):
    """how far the upper end of a leg comes out through the front, back or side of the body"""
    p = parts(row); M, o = p[k]; B, bo = p["torso"]; s = -.5 if k == "rleg" else .5; top = 0
    for x in (-.5, .5):
        for z in (-.5, .5):
            l = B.transposed() @ (o + M @ Vector((s + x, 0, z)) - bo)
            if l.y > -.9: top = max(top, abs(l.z) - .5, abs(l.x) - 1)
    return top
def check(name, rows, cuts, hits, limbs, turn=75, spin=(), loop=False, keys=None, exits=(), punch=()):
    """cuts, hits in frames. turn = how far the chest may turn within one hit (spin = hits that are allowed to go round)"""
    V, T = measure(rows); n = len(rows); L = []; add = lambda what, val, ok, lim: L.append((what, val, ok, lim))
    yaw = [r[1] for r in rows]
    for i, (h, k) in enumerate(zip(hits, limbs)):
        a, b = cuts[i], min(n - 1, cuts[i + 1]); H = "hit %d " % (i + 1); w0 = max(a + 1, h - 9)
        e = min(b, a + exits[i]) if i < len(exits) else b; t = max(yaw[a:e+1]) - min(yaw[a:e+1]); add(H + "chest turns", "%d deg" % t, t <= turn or i in spin, "<= %d" % turn if i not in spin else "spin")
        pc, pl = max(range(w0, h + 3), key=lambda j: V["chest"][j]), max(range(w0, h + 3), key=lambda j: np.linalg.norm(T[k][j] - T[k][j-1]))
        add(H + "body leads the limb by", "%d fr" % (pl - pc), 1 <= pl - pc <= 6 or i in spin, "1..6" if i not in spin else "spin")
        st = {q: max(range(w0, min(n, h + 6)), key=lambda j: V[q][j]) for q in V if V[q][w0:h+6].max() > 3 and V[q][w0:h+6].argmax() > 0}; same = max([sum(x == y for y in st.values()) for x in st.values()] or [0])
        add(H + "parts peaking on the same frame", "%d of %d" % (same, len(st)), same <= 3, "<= 3")
        sp = [np.linalg.norm(T[k][j] - T[k][j-1]) for j in range(w0, h + 1)]; add(H + "speed at contact", "%d%% of top" % (100 * sp[-1] / max(sp)), sp[-1] >= .5 * max(sp), ">= 50%")
        hold = 0
        while h + hold + 1 < n and np.linalg.norm(T[k][h + hold + 1] - T[k][h]) < .45: hold += 1
        add(H + "contact pose reads for", "%d fr" % hold, hold >= 5, ">= 5")
        if i in punch:          # a punch travels ALONG the arm, a slap travels across it (user, 2026-12-22: "you are still doing a slapping motion")
            a4, b7 = slap(rows, h, k); add(H + "fist flies where the arm points", "%.0f deg off" % a4, a4 <= 30, "<= 30, a slap is 60+"); add(H + "path to the target", "%.2f studs off the straight line" % b7, b7 <= .15, "<= .15")
    j = max((V[k].max(), k, int(V[k].argmax())) for k in V); add("fastest joint", "%d deg/fr (%s, fr %d)" % j, j[0] <= 48, "<= 48")
    ac = max((float(np.abs(np.diff(T[k], 2, axis=0)).max()), k, int(np.abs(np.diff(T[k], 2, axis=0)).max(axis=1).argmax()) + 1) for k in T); add("hardest jerk", "%.2f studs/fr2 (%s, fr %d)" % ac, ac[0] <= 1.6, "<= 1.6")
    P = np.array([r[3:6] for r in rows]); d = np.linalg.norm(np.diff(P, axis=0), axis=1); add("body moves per frame", "%.2f studs (fr %d)" % (d.max(), d.argmax() + 1), d.max() <= .30, "<= .30")
    add("body drifts from its spot", "%.2f studs" % np.abs(P[:, [0, 2]]).max(), np.abs(P[:, [0, 2]]).max() <= 1.2, "<= 1.2")
    A, B = parts(rows[0]), parts(rows[-1]); e = max(_ang(A[k][0].to_quaternion(), B[k][0].to_quaternion()) for k in A); add("end pose vs start pose", "%d deg" % e, e <= 6, "<= 6")
    low, lf = min((sole(k, *parts(r)[k])[1] + 3, f) for f, r in enumerate(rows) for k in ("rleg", "lleg")); add("under the floor", "%.2f (fr %d)" % (min(0, low), lf), low > -.06, "> -.06")
    tp = max((leg_top(r, k), f, k) for f, r in enumerate(rows) for k in ("rleg", "lleg")); add("leg sticks out of the body", "%.2f studs (fr %d, %s)" % tp, tp[0] <= .35, "<= .35")
    sl, sf = 0, 0
    for k in ("rleg", "lleg"):
        for f in range(1, n):
            lo = [sole(k, *parts(rows[g])[k])[1] + 3 for g in (f - 1, f)]; m = math.hypot(T[k][f][0] - T[k][f-1][0], T[k][f][2] - T[k][f-1][2])
            if max(lo) < .012 and m > sl: sl, sf = m, (f, k)
    add("planted foot slides", "%.3f studs/fr %s" % (sl, sf), sl <= .03, "<= .03")
    ib = [inside_body(r) for r in rows]; add("hand inside the body", "%.2f studs (fr %d)" % (max(ib), int(np.argmax(ib))), max(ib) <= .25, "<= .25")
    rv = 0
    for c in (0, 2, 4):          # lean, tilt, height: how often they change direction (bouncing, swaying)
        x = np.array([r[c] for r in rows[:cuts[min(spin)] if spin else n]]); th = 1.5 if c < 3 else .08; last, sgn = x[0], 0
        for q in x:
            if abs(q - last) > th:
                s = 1 if q > last else -1; rv += sgn not in (0, s); sgn = s; last = q
            elif sgn and (q - last) * sgn > 0: last = q
    per = rv / (len(x) / 60); add("body bobs and sways", "%.1f turns/s" % per, per <= 9, "<= 9")
    if keys: tot = keys["keys"]; add("curves", "%d keys, %d not Bezier" % (tot, keys["not_bezier"]), keys["not_bezier"] == 0, "all Bezier")
    return L
def show(name, L):
    bad = sum(not x[2] for x in L); print("== %s: %d of %d pass" % (name, len(L) - bad, len(L)))
    for w, v, ok, lim in L: print("  %s %-34s %-34s (%s)" % ("ok  " if ok else "FAIL", w, v, lim))
    return bad
def graph(rows, cuts, hits, limbs, w=1600, h=260):
    V, T = measure(rows); n = len(rows); img = np.full((h, w, 3), 250, np.uint8); X = lambda f: int(40 + f * (w - 60) / (n - 1)); top = 45
    for g in range(0, 46, 15): y = int(h - 25 - g * (h - 45) / top); cv2.line(img, (40, y), (w - 20, y), (225, 225, 225), 1); cv2.putText(img, str(g), (12, y + 4), 0, .38, (120, 120, 120), 1, cv2.LINE_AA)
    for c in cuts: cv2.line(img, (X(c), 10), (X(c), h - 25), (200, 200, 200), 1)
    for i, f in enumerate(hits): cv2.line(img, (X(f), 5), (X(f), h - 25), (0, 0, 200), 2); cv2.putText(img, "hit %d" % (i + 1), (X(f) + 4, 16), 0, .42, (0, 0, 200), 1, cv2.LINE_AA)
    for k, v in V.items(): cv2.polylines(img, [np.array([(X(f), int(h - 25 - min(top, x) * (h - 45) / top)) for f, x in enumerate(v)])], False, BGR[k], 2 if k in ("chest",) + tuple(limbs) else 1, cv2.LINE_AA)
    for i, k in enumerate(V): cv2.putText(img, k, (50 + i * 70, h - 7), 0, .45, BGR[k], 1, cv2.LINE_AA)
    cv2.putText(img, "turn per frame (deg)", (w - 200, h - 7), 0, .42, (90, 90, 90), 1, cv2.LINE_AA); return img
def arc(rows, f, limb, hit=None, back=12, fwd=6): return [(tip(rows[g], limb), g == hit) for g in range(max(0, f - back), min(len(rows), f + fwd + 1))]
def sheet(rows, poses, path, cams=("front", "side", "3/4", "player"), size=230, limb=None, cuts=None, hits=None, limbs=None, sil=True, foe=False, per=12):
    """poses = [(name, frame)]; limb(frame) = which limb's path is drawn (a dot per frame, red = contact). Rows: cameras, black silhouettes, speed graph"""
    from rig_view import view
    out = []; near = lambda f: min(hits, key=lambda h: abs(h - f)) if hits else None
    for s in range(0, len(poses), per):
        pp = poses[s:s+per]; pad = [np.full((size, size, 3), 255, np.uint8)] * (min(per, len(poses)) - len(pp))
        for cm in cams: out.append(np.hstack([view(rows[min(f, len(rows)-1)], CAMS[cm], size, label="%s %d" % (nme if cm == cams[0] else cm, f), foe=foe and cm == "side", arc=arc(rows, f, limb(f), near(f)) if limb and limb(f) else None) for nme, f in pp] + pad))
        if sil: out.append(np.hstack([view(rows[min(f, len(rows)-1)], CAMS["side"], size, flat=True, ss=1) for nme, f in pp] + pad))
    im = np.vstack(out)
    if cuts: im = np.vstack([im, graph(rows, cuts, hits, limbs, im.shape[1])])
    cv2.imwrite(path, im, [cv2.IMWRITE_JPEG_QUALITY, 86])
