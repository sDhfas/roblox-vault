# Cel-shaded "anime Fuga" textures (Shibuya reference): flat colour bands, hard edges, dark crust rims.
# Outputs (RGBA PNG) into the folder given as argv[1]:
#   FugaCelBlast.png  1024x1024  4x4 flipbook: a fire blob that bursts, cools white->orange->red and breaks into holes
#   FugaCelRiver.png  512x128    tileable (along U) flame river for ground Beams: peach core / orange / red / crust rim
#   FugaCelShard.png  256x256    jagged flame feather / spear (points UP) for velocity-parallel particles
#   FugaCelWash.png   1024x512   full-screen engulf overlay: yellow/orange blotches with dark burnt holes
#   FugaCelCrust.png  512x512    dark red ember crust with glowing cracks (ground aftermath decal)
import numpy as np, cv2, sys, os
OUT = sys.argv[1] if len(sys.argv) > 1 else "."

def fbm(shape, beta=2.4, seed=0):
    r = np.random.default_rng(seed)
    F = np.fft.fft2(r.standard_normal(shape))
    fy = np.fft.fftfreq(shape[0])[:, None] * shape[0]
    fx = np.fft.fftfreq(shape[1])[None, :] * shape[1]
    k = np.sqrt(fx * fx + fy * fy); k[0, 0] = 1
    o = np.real(np.fft.ifft2(F / k ** (beta / 2))).astype(np.float32)
    return o / (np.abs(o).max() + 1e-6)

# anime palette, hottest first
P = {
    "white": (255, 251, 232), "cream": (255, 236, 168), "yellow": (255, 206, 72), "orange": (255, 140, 30),
    "red": (226, 62, 18), "deep": (142, 18, 12), "crust": (46, 6, 6),
}
BANDS = [(0.86, "white"), (0.72, "cream"), (0.58, "yellow"), (0.42, "orange"), (0.27, "red"), (0.14, "deep"), (0.0, "crust")]

def cel(T):
    """posterise temperature 0..1 into flat bands (hard edges, 1px antialias via small blur afterwards)"""
    col = np.zeros(T.shape + (3,), np.float32)
    for thr, name in reversed(BANDS):
        col[T >= thr] = P[name]
    return col

def aa(img, k=3):
    return cv2.GaussianBlur(img, (k, k), 0)

def save(name, col, alpha):
    a = np.clip(alpha, 0, 1)
    rgba = np.dstack([np.clip(col, 0, 255), a * 255]).astype(np.uint8)
    cv2.imwrite(os.path.join(OUT, name), cv2.cvtColor(rgba, cv2.COLOR_RGBA2BGRA))

# ------------------------------------------------------------------ 1. CelBlast flipbook
def blast():
    S = 256
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    X, Y = (xx - S / 2) / (S / 2), (yy - S / 2) / (S / 2)
    R = np.sqrt(X * X + Y * Y)
    A = np.arctan2(Y, X)
    n1, n2, n3 = fbm((S, S), 3.8, 11), fbm((S, S), 3.4, 12), fbm((S, S), 3.0, 13)
    sheet = np.zeros((S * 4, S * 4, 4), np.uint8)
    for k in range(16):
        t = k / 15
        grow = 0.5 + 0.5 * (1 - (1 - t) ** 2.5)              # bursts out, then slows
        lobes = 0.08 * np.sin(A * 3 + 1.3) + 0.06 * np.sin(A * 7 + 4 * t)
        edge = grow * (0.74 + lobes) + 0.3 * n1 + 0.1 * n2   # irregular, aggressive silhouette
        body = np.clip(1 - R / np.maximum(edge, 0.05), 0, 1)
        heatk = 1.25 - 0.95 * t                              # cools over life
        T = body ** 0.6 * heatk + 0.22 * n3 - 0.05
        # burnt holes open up late (the dark blotches in the reference)
        holes = (n2 + 0.5 * n1) > (0.95 - 1.1 * max(0, t - 0.3))
        T = np.where(holes & (body > 0.08), 0.05, T)
        alpha = (body > 0.02).astype(np.float32)
        alpha *= (n3 * 0.5 + 0.5 > 1.5 * max(0, t - 0.55)).astype(np.float32)  # breaks up at the end
        col = cel(np.clip(T, 0, 1))
        rim = (body > 0.02) & (body < 0.07)                  # dark crust outline
        col[rim] = P["crust"]
        col, alpha = aa(col), aa(alpha)
        f = np.dstack([np.clip(col, 0, 255), alpha * 255]).astype(np.uint8)
        r, c = divmod(k, 4)
        sheet[r * S:(r + 1) * S, c * S:(c + 1) * S] = f
    cv2.imwrite(os.path.join(OUT, "FugaCelBlast.png"), cv2.cvtColor(sheet, cv2.COLOR_RGBA2BGRA))

# ------------------------------------------------------------------ 2. CelRiver (tileable along U)
def river():
    W, H = 512, 128
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = yy / (H - 1)
    big = fbm((H, W), 3.6, 21)       # periodic in both axes -> tiles along U
    fine = fbm((H, W), 3.0, 22)
    wob = fbm((8, W), 2.8, 23)[3][None, :]
    centre = 0.5 + 0.12 * wob
    d = np.abs(v - centre) / 0.5                         # 0 centre .. 1 edge
    width = 0.86 + 0.2 * big + 0.1 * fine                # jagged rim
    body = np.clip(1 - d / width, 0, 1)
    T = body ** 1.1 * 0.95 + 0.2 * big
    rocks = (fine + 0.6 * big > 0.55) & (body > 0.2) & (body < 0.75)    # dark rock islands inside the river
    T = np.where(rocks, 0.18, T)
    alpha = (body > 0.02).astype(np.float32)
    col = cel(np.clip(T, 0, 1))
    col[(body > 0.02) & (body < 0.1)] = P["crust"]
    save("FugaCelRiver.png", aa(col), aa(alpha))

# ------------------------------------------------------------------ 3. CelShard (flame feather pointing up)
def shard():
    S = 256
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    u = (xx - S / 2) / (S / 2)
    v = 1 - yy / (S - 1)                                  # 0 bottom .. 1 tip
    n = fbm((S, S), 3.2, 31)
    prof = 0.62 * np.sin(np.pi * np.clip(v * 1.05, 0, 1)) ** 0.7 * np.clip(1 - v, 0, 1) ** 0.5
    saw = 0.12 * np.abs(((v * 7 + 0.3 * n) % 1) - 0.5) * 2   # jagged notches along the sides
    bend = 0.12 * np.sin(v * 3.2) * v
    w = np.maximum(prof - saw + 0.04 * n, 0.001)
    body = np.clip(1 - np.abs(u - bend) / w, 0, 1) * (v > 0.02) * (v < 0.99)
    T = body ** 0.8 * (0.55 + 0.35 * (1 - v)) + 0.1 * n
    alpha = (body > 0.03).astype(np.float32)
    col = cel(np.clip(T, 0, 1))
    col[(body > 0.03) & (body < 0.16)] = P["deep"]
    save("FugaCelShard.png", aa(col), aa(alpha))

# ------------------------------------------------------------------ 4. CelWash (screen engulf)
def wash():
    W, H = 1024, 512
    a = fbm((H, W), 3.8, 41); b = fbm((H, W), 3.0, 42)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    streak = fbm((H // 8, W), 2.0, 43)                    # diagonal streaky shards like the anime frame
    T = 0.68 + 0.45 * a + 0.15 * b
    holes = (b + 0.4 * a) < -0.5
    T = np.where(holes, 0.08, T)
    col = cel(np.clip(T, 0, 1))
    alpha = np.ones((H, W), np.float32)
    # ragged edges so the wash can slide in
    edge = np.minimum.reduce([xx / W, 1 - xx / W, yy / H, 1 - yy / H])
    alpha *= (edge + 0.05 * b > 0.015).astype(np.float32)
    save("FugaCelWash.png", aa(col, 5), aa(alpha, 5))

# ------------------------------------------------------------------ 5. CelCrust (ground aftermath)
def crust():
    S = 512
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    X, Y = (xx - S / 2) / (S / 2), (yy - S / 2) / (S / 2)
    R = np.sqrt(X * X + Y * Y)
    n = fbm((S, S), 3.6, 51); m = fbm((S, S), 3.2, 52)
    cell = np.abs(cv2.GaussianBlur(fbm((S, S), 3.0, 53), (5, 5), 0))                   # thin bright cracks where the field crosses 0
    edge = 0.82 + 0.2 * n
    body = np.clip(1 - R / edge, 0, 1)
    T = 0.05 + 0.1 * (m > 0.1) + 0.06 * (m > 0.45)
    T = np.where(cell < 0.04, 0.3 + 0.4 * body, T)     # glowing cracks, hotter in the middle
    col = cel(np.clip(T, 0, 1))
    alpha = (body > 0.01).astype(np.float32) * np.clip(body * 4, 0, 1)
    save("FugaCelCrust.png", aa(col), aa(alpha))

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    blast(); river(); shard(); wash(); crust()
    print("ok")
