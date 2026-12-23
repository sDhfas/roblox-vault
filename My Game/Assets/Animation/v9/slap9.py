# slap9.py -- "punches, not slaps" for every M1 clip (user, 2026-12-22). A straight punch flies along the arm: <= 30 degrees off, path nearly straight. A slap: 60 and more.
import sys, r6lib as A, inspect7 as I
M1 = {"RyuM1": "larm", "RyuM2": "rarm", "RyuM3": "larm", "KashimoM1": "rarm", "KashimoM2": "larm", "ChosoM1": "rarm", "ChosoM2": "larm", "ChosoM3": "rarm", "ChosoM4": "rarm", "MechaM1": "larm", "MechaM2": "rarm", "MechaM3": "rarm", "MechaM4": "rarm"}
def line(n, k):
    _, rows, info = A.load("clips/%s.blend" % n); h = info["hits"][0]; a, w = I.slap(rows, h, k); return "%-10s %s hit @%d: fist flies %.0f deg off the arm, path bulges %.2f studs" % (n, k, h, a, w)
if __name__ == "__main__":
    for n, k in M1.items():
        if len(sys.argv) < 2 or n in sys.argv[1:]: print(line(n, k))
