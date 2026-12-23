# wcs_export.py - turns RigAnimator joint frames (from Blender, or wcs_core.build() directly) into the ModuleScript
# ReplicatedStorage.Shared.SukunaWorldCut. Used by SukunaWalk_R6.py; without Blender: python wcs_export.py
# Rows are 60 fps. Only the frames a straight line cannot stand in for are kept (0.14 degrees / 0.004 studs). The Lua around them
# (wcs_module_template.lua) adds the breathing and the trembling hold live and stretches the clip to SukunaData.World.
import os
import numpy as np
import walk_core as W
import wcs_core

HERE = os.path.dirname(os.path.abspath(__file__))
STUDS = [3, 4, 5, 21, 22, 23, 24, 25, 26]  # position columns, the rest are degrees


def _keep(A):
    tol = np.full(27, 0.14)
    tol[STUDS] = 0.004
    keep, i = [0], 0
    while i < len(A) - 1:
        j = i + 1
        while j + 1 < len(A):
            k = j + 1
            u = (np.arange(i, k + 1) - i) / (k - i)
            if (np.abs(A[i] + (A[k] - A[i]) * u[:, None] - A[i:k + 1]) > tol).any():
                break
            j = k
        keep.append(j)
        i = j
    return keep


def _num(v, c):
    s = ("%.4f" if c in STUDS else "%.2f") % v
    s = s.rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def module(joint_frames, blend_name=None, source=None):
    A = np.array(W.luau_rows(joint_frames))
    body = "\n".join("\t{" + ",".join([str(k)] + [_num(v, c) for c, v in enumerate(A[k])]) + "}," for k in _keep(A))
    text = open(os.path.join(HERE, "wcs_module_template.lua"), encoding="utf-8").read().replace("--ROWS--", body)
    if blend_name:  # say so when the rows came back out of Blender
        text = text.replace("wcs_core.py v3, 2026-12-21)", "wcs_core.py v3 through %s, %s)" % (blend_name, source), 1)
    return text


if __name__ == "__main__":
    import sys
    text = module(wcs_core.build())
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "SukunaWorldCut.lua")
    open(out, "w", encoding="utf-8", newline="\n").write(text)
    print(out, len(text.encode()), "bytes")
