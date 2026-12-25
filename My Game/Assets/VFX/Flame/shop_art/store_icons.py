# 512 x 512 pictures for the Roblox pages of the gamepasses and products, from the shop's own pixel icons (icons.lua).
# Roblox shows them in a circle: the drawing stays well inside. Run: python3 store_icons.py <out folder>
import re, sys, math
from PIL import Image, ImageDraw
import os
here = os.path.dirname(os.path.abspath(__file__))
DATA = {m[0]: (m[1], m[2]) for m in re.findall(r'(\w+) = \{ "([0-9A-Fa-f]+)", "([0-9a-z]+)" \}', open(os.path.join(here, "icons.lua")).read())}
d36 = lambda c: int(c, 36)
def hx(s): return tuple(int(s[i:i+2], 16) for i in (0, 2, 4))
def mix(a, b, t): return tuple(round(x + (y - x) * t) for x, y in zip(a, b))
INK = (8, 6, 11)
P = 8  # one background pixel
def back(c1, c2):
    n = 512 // P
    im = Image.new("RGB", (n, n))
    px = im.load()
    for y in range(n):
        for x in range(n):
            dx, dy = x + .5 - n / 2, y + .5 - n / 2
            r = math.hypot(dx, dy) / (n / 2)
            a = (math.atan2(dy, dx) / math.pi * 8) % 2          # rays
            band = math.floor(min(1.3, r) * 5) / 5              # colours in steps, like in the game
            c = mix(mix(c1, INK, .28), mix(c2, INK, .72), min(1, band))
            if a < 1: c = mix(c, c1, .16 * (1 - min(1, r) * .6))
            px[x, y] = c
    return im.resize((512, 512), Image.NEAREST)
def icon(name, scale):
    pal, rects = DATA[name]
    cols = [hx(pal[i:i+6]) for i in range(0, len(pal), 6)]
    im = Image.new("RGBA", (24, 24), (0, 0, 0, 0)); px = im.load()
    for i in range(0, len(rects), 5):
        x, y, w, h, c = (d36(q) for q in rects[i:i+5])
        for yy in range(y, y + h):
            for xx in range(x, x + w): px[xx, yy] = cols[c] + (255,)
    return im.resize((24 * scale, 24 * scale), Image.NEAREST)
def put(im, name, cx, cy, scale):
    ic = icon(name, scale)
    sh = Image.new("RGBA", ic.size, INK + (0,)); sh.putalpha(ic.split()[3].point(lambda v: 150 if v else 0))
    im.paste(sh, (cx - ic.width // 2 + 8, cy - ic.height // 2 + 12), sh)
    im.paste(ic, (cx - ic.width // 2, cy - ic.height // 2), ic)
GLYPH = {"x": ["...", "#.#", ".#.", "#.#", "..."], "5": ["###", "#..", "##.", "..#", "##."]}
def word(im, s, x, y, k):                                    # white pixel letters with a dark rim: (s, x, y, size of one pixel)
    px = [(x + (q * 4 + i) * k, y + j * k) for q, ch in enumerate(s) for j, row in enumerate(GLYPH[ch]) for i, v in enumerate(row) if v == "#"]
    d = ImageDraw.Draw(im); r = max(4, k // 2)
    for a, b in px: d.rectangle((a - r, b - r, a + k - 1 + r, b + k - 1 + r + 4), fill=INK)
    for a, b in px: d.rectangle((a, b, a + k - 1, b + k - 1), fill=(255, 255, 255))
def make(out, key, c1, c2, parts):
    im = back(c1, c2)
    for p in parts: (word if p[0] == "x5" else put)(im, *p)
    im.save(os.path.join(out, key + ".png"))
    return im
M = 256
LIST = {
 "Pass_License": ((255,200,80),(200,90,40),[("License",M,M,14)]), "Pass_LuckSpins": ((255,60,130),(0,195,235),[("LuckSpins",M,M,14)]),
 "Pass_LuckCrates": ((255,196,60),(168,92,255),[("LuckCrates",M,M,14)]), "Pass_Finishers": ((236,44,64),(120,40,200),[("Finishers",M,M,14)]),
 "Pass_Candidate": ((200,30,50),(255,170,60),[("Candidate",M,M,14)]), "Pass_Tribute": ((90,220,140),(236,186,74),[("Tribute",M,M,14)]),
 "Pass_Emotes": ((255,150,70),(200,50,90),[("Emotes",M,M,14)]), "Pass_Names": ((110,200,255),(150,70,240),[("Names",M,M,14)]),
 "Pass_Cards": ((232,224,236),(214,60,80),[("Cards",M,M,14)]), "Pass_Vault": ((170,110,240),(80,90,200),[("Vault",M,M,14)]),
 "Pass_AutoRoll": ((255,90,150),(255,180,80),[("AutoRoll",M,M,14)]), "Pass_Forge": ((255,130,60),(120,60,60),[("Forge",M,M,14)]),
 "Pass_SkipRoll": ((255,90,150),(255,214,110),[("Skip",M+6,M,13)]),
 "Pass_StyleSlot": ((170,96,255),(255,200,90),[("Slot",M,M,14)]),
 "Pass_StyleSlot4": ((255,120,200),(170,96,255),[("Slot4",M,M,13)]),
 "Lucky_L1": ((255,200,80),(255,90,150),[("Lucky",M,M,17)]),
 "Lucky_L5": ((255,170,60),(200,60,240),[("Lucky",M-52,M-104,10),("Lucky",M+30,M-58,10),("Lucky",M-40,M-12,10),("Lucky",M+42,M+34,10),("Lucky",M-28,M+80,10),("x5",268,318,22)]),
 "Pack_P1": ((190,170,140),(110,90,80),[("Cash1",M,M,14)]), "Pack_P2": ((110,210,150),(50,120,110),[("Cash2",M,M,14)]), "Pack_P3": ((100,180,255),(80,80,200),[("Cash3",M,M,14)]),
 "Pack_P4": ((255,200,80),(230,90,50),[("Cash4",M,M,14)]), "Pack_P5": ((255,120,50),(255,210,90),[("Cash5",M,M,14)]), "Pack_P6": ((240,40,60),(255,190,70),[("Cash6",M,M,14)]),
 "Bundle_FirstSeal": ((120,190,255),(236,240,255),[("Talisman",M,M-16,14),("Coin",356,356,5)]),
 "Bundle_Awakening": ((80,230,180),(140,100,250),[("Crate",M,M+10,13),("AutoRoll",M,120,5),("Lucky",366,176,5)]),
 "Bundle_ShibuyaNight": ((190,80,255),(255,70,110),[("Dog",M,M,14)]),
 "Bundle_LimitBreaker": ((80,220,255),(240,70,200),[("Crate",174,300,8),("Crate",338,300,8),("Crate",M,206,10),("Lucky",M,384,5)]),
 "Bundle_Throne": ((240,50,50),(255,200,80),[("Throne",M,M,14)]),
}
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    ims = [(k, make(out, k, *v)) for k, v in LIST.items()]
    sheet = Image.new("RGB", (8 * 200, -(-len(ims) // 8) * 200), (30, 28, 36))
    mask = Image.new("L", (190, 190), 0); ImageDraw.Draw(mask).ellipse((0, 0, 189, 189), fill=255)
    for i, (k, im) in enumerate(ims): sheet.paste(im.resize((190, 190), Image.LANCZOS), ((i % 8) * 200 + 5, (i // 8) * 200 + 5), mask)
    sheet.save(os.path.join(here, "store_sheet.png")); print(len(ims), "pictures")
