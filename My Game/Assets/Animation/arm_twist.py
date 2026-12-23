# arm_twist.py -- keeps R6 arms from rolling about their own axis (2026-12-21).
# r6_ik.solve_arm takes the shortest swing from "hanging down" to the wanted direction. That is ill-defined when the arm points
# straight up seen from the torso: passing near it, the arm rolls up to 180 degrees in one frame (a twitch, although it points
# the right way). Here each frame's rotation is carried over from the frame before by the shortest swing (no roll at all), and
# the leftover roll is let out slowly (RELAX per second, everything gone at the end of the clip).
import math
from mathutils import Matrix, Vector, Quaternion
import r6_ik as K
DOWN = Vector((0.0, -1.0, 0.0)); RELAX = 5.0
def _m(e): x, y, z = [math.radians(v) for v in e]; return Matrix.Rotation(x, 3, 'X') @ Matrix.Rotation(y, 3, 'Y') @ Matrix.Rotation(z, 3, 'Z')
def untwist(rows, fps=60, cols=(9, 12)):
    out = [list(r) for r in rows]; n = len(rows); worst = 0
    for c in cols:
        prev = None
        for f in range(n):
            q0 = _m(rows[f][c:c + 3]).to_quaternion()
            if prev is None: q = q0
            else:
                d0, d1 = prev @ DOWN, q0 @ DOWN; q = d0.rotation_difference(d1) @ prev
                t = q0 @ q.inverted()                                     # what is left is a pure roll about the arm
                ax, an = t.to_axis_angle(); an = (an + math.pi) % (2 * math.pi) - math.pi
                left = (n - 1 - f) / fps; k = 1 - math.exp(-RELAX / fps); k = max(k, 1 / max(1, left * fps + 1)) if left < .3 else k
                q = Quaternion(ax, an * k) @ q; worst = max(worst, abs(math.degrees(an * k)))
            prev = q.copy(); e = K.euler_of(q.to_matrix()); out[f][c:c + 3] = [round(v, 1) for v in e]
    return out, worst
def speed(rows, c):   # biggest turn between two frames, degrees
    Q = [_m(r[c:c + 3]).to_quaternion() for r in rows]; w = 0
    for a, b in zip(Q, Q[1:]): d = math.degrees(a.rotation_difference(b).angle) % 360; w = max(w, min(d, 360 - d))
    return round(w, 1)
