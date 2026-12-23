# old against new, same rig, same camera: full speed, then a third of the speed. python versus.py out.mp4
import sys, os; sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))      # fight_core, combat_clips ... live one folder up
import sys, json, subprocess, numpy as np, cv2, importlib
from multiprocessing import Pool
S = 460
def job(a):
    from rig_view import view
    from inspect7 import CAMS
    row, cam = a; return view(row, CAMS[cam], S, foe=cam == "side", ss=2)
if __name__ == "__main__":
    import r6lib as A, combat_clips as C
    sets = []
    for nme, old, new in (("SUKUNA", C.suk_m1, "sukuna7"), ("YUKI", C.yuki, "yuki7")):
        m = importlib.import_module(new); t = m.make(); sets.append((nme, old().bake(), A.rows(t.end), m.HITS))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (2 * S, 2 * S), "-r", "60", "-i", "-", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", sys.argv[1]], stdin=subprocess.PIPE)
    with Pool(2) as P:
        for nme, o, n, hits in sets:
            N = max(len(o), len(n)); J = [(R[min(f, len(R) - 1)], c) for f in range(N) for c in ("side", "player") for R in (o, n)]; V = P.map(job, J, 8); F = []
            for f in range(N):
                a, b, c, d = V[4*f:4*f+4]; im = np.vstack([np.hstack([a, b]), np.hstack([c, d])]).copy()
                cv2.line(im, (S, 0), (S, 2 * S), (255, 255, 255), 2); hit = min((abs(f - h) for h in hits)) <= 1
                for x, s in ((12, "%s  before" % nme), (S + 12, "%s  after" % nme)): cv2.putText(im, s, (x, 30), 0, .75, (25, 25, 25), 2, cv2.LINE_AA)
                if hit: cv2.circle(im, (2 * S - 26, 24), 9, (0, 0, 230), -1, cv2.LINE_AA)
                F.append(im)
            for k in range(2):
                for im in F: ff.stdin.write(im.tobytes())
                for _ in range(20): ff.stdin.write(F[-1].tobytes())
            for im in F:
                im = im.copy(); cv2.putText(im, "slow", (2 * S - 110, 30), 0, .7, (25, 25, 25), 2, cv2.LINE_AA)
                for _ in range(3): ff.stdin.write(im.tobytes())
    ff.stdin.close(); ff.wait()
