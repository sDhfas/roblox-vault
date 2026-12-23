# rig_skin.py -- the picture on the R6 rig (user 2026-12-22: "use the default roblox r6 rig with the regular smile").
#   LOOK = "default"  the plain default Roblox R6: medium stone grey blocks, round head, regular smile (always use this one)
#   LOOK = "letters"  the clothing-template skin from the user's picture (red FRONT, blue U, green R), handy to read left / right
# One 1024 x 1024 atlas.
# Cells of 256 px (column, row): torso F B R L U D | limb F B R L U D | head side / face
import numpy as np, cv2, os
RED, BLUE, GREEN, YEL, TEAL, ORG = (128, 27, 27), (33, 122, 201), (22, 140, 58), (196, 150, 24), (28, 74, 176), (188, 96, 28)       # front, up, right, left, back, down (RGB)
GREY = (118, 118, 120); INK = (196, 190, 188); S = 256
CELL = {("torso", "F"): (0, 0), ("torso", "B"): (1, 0), ("torso", "R"): (2, 0), ("torso", "L"): (3, 0), ("torso", "U"): (0, 1), ("torso", "D"): (1, 1),
        ("limb", "F"): (2, 1), ("limb", "B"): (3, 1), ("limb", "R"): (0, 2), ("limb", "L"): (1, 2), ("limb", "U"): (2, 2), ("limb", "D"): (3, 2), ("head", "S"): (0, 3), ("head", "F"): (1, 3)}
FILL = {"F": RED, "B": TEAL, "R": GREEN, "L": YEL, "U": BLUE, "D": ORG}
def _text(img, s, cx, cy, h, col, sx=1.0, th=.17):
    """centred block letters, h = height in px, sx = squeeze (the cell gets stretched on the part)"""
    f = cv2.FONT_HERSHEY_SIMPLEX; big = 6; (w, hh), _ = cv2.getTextSize(s, f, big, 1); t = max(1, int(hh * th)); pad = t * 2
    m = np.zeros((hh + 2 * pad, w + 2 * pad), np.uint8); cv2.putText(m, s, (pad, hh + pad), f, big, 255, t, cv2.LINE_AA)
    k = h / hh; m = cv2.resize(m, (max(1, int(m.shape[1] * k * sx)), max(1, int(m.shape[0] * k))), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    y0, x0 = int(cy - m.shape[0] / 2), int(cx - m.shape[1] / 2); y1, x1 = max(0, y0), max(0, x0); y2, x2 = min(S, y0 + m.shape[0]), min(S, x0 + m.shape[1]); a = m[y1-y0:y2-y0, x1-x0:x2-x0, None]
    img[y1:y2, x1:x2] = (img[y1:y2, x1:x2] * (1 - a) + np.array(col) * a).astype(np.uint8)
def _dash(img, v):
    y = int(v * S)
    for x in range(6, S, 16): cv2.line(img, (x, y), (x + 9, y), INK, 2)
def smile(img):
    """the default Roblox face: two tall oval eyes, one smile line with small end caps"""
    k = 4; big = cv2.resize(img, (S * k, S * k), interpolation=cv2.INTER_NEAREST); P = lambda x, y: (int(x * S * k), int(y * S * k)); dk = (22, 20, 22)
    for s in (-1, 1): cv2.ellipse(big, P(.5 + s * .145, .40), (int(.040 * S * k), int(.083 * S * k)), 0, 0, 360, dk, -1, cv2.LINE_AA)
    pts = []
    for i in range(41):
        a = (i / 40 - .5) * 2; pts.append(P(.5 + a * .245, .605 + .125 * (1 - a * a)))
    for i in range(40): w = int((.010 + .016 * (1 - abs(i / 20 - 1))) * S * k); cv2.line(big, pts[i], pts[i+1], dk, w, cv2.LINE_AA); cv2.circle(big, pts[i], w // 2, dk, -1, cv2.LINE_AA)
    for s in (-1, 1): cv2.ellipse(big, P(.5 + s * .247, .600), (int(.034 * S * k), int(.011 * S * k)), s * -32, 0, 360, dk, -1, cv2.LINE_AA)
    return cv2.resize(big, (S, S), interpolation=cv2.INTER_AREA)
LOOK = "default"; STONE = (163, 162, 165)       # medium stone grey
def plain():
    A = np.zeros((4 * S, 4 * S, 3), np.uint8); A[:] = STONE
    for (p, f), (c, r) in CELL.items():
        im = np.zeros((S, S, 3), np.uint8); im[:] = STONE
        if p != "head": cv2.rectangle(im, (0, 0), (S - 1, S - 1), (180, 179, 182), 9); cv2.rectangle(im, (0, 0), (S - 1, S - 1), (122, 121, 125), 4)      # the soft edge of a Roblox part
        elif f == "F": im = smile(im)
        A[r * S:(r + 1) * S, c * S:(c + 1) * S] = im
    return A
def atlas(look=None):
    if (look or LOOK) == "default": return plain()
    A = np.zeros((4 * S, 4 * S, 3), np.uint8); A[:] = GREY
    for (p, f), (c, r) in CELL.items():
        im = np.zeros((S, S, 3), np.uint8); im[:] = FILL[f] if p != "head" else GREY
        if p == "torso":
            if f in "FB": _text(im, "FRONT" if f == "F" else "BACK", S / 2, S * .46, 46, INK, .98); _dash(im, .80)
            elif f in "RL": _text(im, f, S / 2, S * .46, 46, INK, 2.0); _dash(im, .80)
            else: _text(im, f, S / 2, S / 2, 90, INK, .5)
        elif p == "limb":
            if f in "FBRL": _text(im, f, S / 2, S * .655, 42, INK, 2.0); _dash(im, .52); _dash(im, .78)
            else: _text(im, f, S / 2, S / 2, 80, INK, 1.0)
        elif f == "F": im = smile(im)
        A[r * S:(r + 1) * S, c * S:(c + 1) * S] = im
    return A
def cell_uv(part, face):
    """u0, v0, u1, v1 of a cell in Blender UV space (v up), a hair inside the cell"""
    c, r = CELL[(part, face)]; e = 1.5 / (4 * S); return c / 4 + e, 1 - (r + 1) / 4 + e, (c + 1) / 4 - e, 1 - r / 4 - e
def foe(): return (atlas("default").astype(np.float32) * (.56, .62, .74)).astype(np.uint8)       # the opponent: same rig, darker and bluer
def save(path): cv2.imwrite(path, cv2.cvtColor(atlas(), cv2.COLOR_RGB2BGR)); return path
if __name__ == "__main__": save("r6_skin.png")
