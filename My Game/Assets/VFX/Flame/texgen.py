# Procedural fire flipbooks for Sukuna's Flame Arrow (Roblox ParticleEmitter Flipbook Grid4x4 / Beam textures).
import numpy as np, cv2, sys
rng = np.random.default_rng(7)

def fbm3(shape, beta=2.2, seed=0):
    """periodic gaussian random field via FFT, normalised to ~[-1,1]"""
    r = np.random.default_rng(seed)
    noise = r.standard_normal(shape)
    F = np.fft.fftn(noise)
    freqs = np.meshgrid(*[np.fft.fftfreq(n) * n for n in shape], indexing="ij")
    k = np.sqrt(sum(f.astype(np.float32) ** 2 for f in freqs))
    k[(0,) * len(shape)] = 1
    F *= 1.0 / k ** (beta / 2)
    out = np.real(np.fft.ifftn(F)).astype(np.float32)
    out /= np.abs(out).max() + 1e-6
    return out

def smooth(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)

# temperature -> colour (premultiplied look baked in; alpha separate)
RAMP_T = np.array([0.0, 0.18, 0.35, 0.55, 0.75, 0.9, 1.0])
RAMP_C = np.array([[60, 8, 2], [150, 22, 4], [225, 70, 8], [255, 135, 25], [255, 200, 70], [255, 240, 170], [255, 255, 245]], np.float32)

def ramp(T):
    T = np.clip(T, 0, 1)
    out = np.zeros(T.shape + (3,), np.float32)
    for c in range(3):
        out[..., c] = np.interp(T, RAMP_T, RAMP_C[:, c])
    return out

def sample(field, x, y):
    """bilinear sample of a periodic 2D field at float pixel coords"""
    h, w = field.shape
    return cv2.remap(field, x.astype(np.float32) % w, y.astype(np.float32) % h, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)

def sheet(frames, n=4):
    s = frames[0].shape[0]
    out = np.zeros((s * n, s * n, 4), np.uint8)
    for i, f in enumerate(frames):
        r, c = divmod(i, n)
        out[r * s:(r + 1) * s, c * s:(c + 1) * s] = f
    return out

def to_rgba(col, alpha):
    a = np.clip(alpha, 0, 1)
    rgba = np.dstack([np.clip(col, 0, 255), a * 255]).astype(np.uint8)
    return cv2.cvtColor(rgba, cv2.COLOR_RGBA2BGRA)

S = 256
yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
U = (xx / (S - 1)) * 2 - 1          # -1..1
V = 1 - yy / (S - 1)                # 0 bottom .. 1 top

def fire_lick(seed=1):
    q1 = fbm3((128, 128), 3.6, seed); q2 = fbm3((128, 128), 3.0, seed + 1); q3 = fbm3((128, 128), 2.6, seed + 2)
    frames = []
    for k in range(16):
        a = k / 15
        t = a * 1.9
        px, py = (U * 0.5 + 0.5) * 128, (1 - V) * 128
        q = np.clip(0.5 + 0.85 * (0.6 * sample(q1, px * 1.0, py * 1.0 + t * 55) + 0.4 * sample(q2, px * 2.0 + 30, py * 2.0 + t * 95)), 0, 1)
        grow = 0.55 + 0.45 * smooth(0, 0.4, a)
        x = U * 1.0
        y = (V - 0.24) / grow
        sway = 0.22 * (sample(q3, px * 0.5, py * 0.5 + t * 30)) * np.clip(y + 0.2, 0, 2)
        x = x + sway + 0.16 * sample(q2, px * 3.0 + 11, py * 2.0 + t * 140) * np.clip(y, 0, 2)
        L = np.sqrt((x * (1.2 + q * 1.5)) ** 2 + (y * 0.9) ** 2) - q * np.maximum(0, y + 0.3) * 0.95
        c = 1.5 - 15 * np.maximum(0, L) ** 1.2
        c = np.clip(c, 0, 1.6)
        c *= smooth(-0.25, 0.0, y)                         # round soft base
        # age: tears apart and cools from the tips
        tear = 0.5 + 0.5 * sample(q2, px * 1.6 + 70, py * 1.6 + t * 120)
        cut = smooth(0.45, 1.0, a) * 0.78
        c *= smooth(cut - 0.12, cut + 0.12, tear * (1.05 - 0.4 * np.clip(y, 0, 1)) + 0.25 * (1 - a))
        c *= (1 - 0.6 * smooth(0.45, 1, a)) * smooth(0, 0.12, a + 0.06)
        T = np.clip(c * 0.58, 0, 1)
        alpha = smooth(0.03, 0.3, c) * (1 - smooth(0.82, 1, a))
        frames.append(to_rgba(ramp(T), alpha))
    return sheet(frames)

def fire_ball(seed=11, smoke=False):
    n1 = fbm3((128, 128), 3.4, seed); n2 = fbm3((128, 128), 2.8, seed + 3); n3 = fbm3((128, 128), 2.6, seed + 5)
    frames = []
    r = np.sqrt(U ** 2 + V2 ** 2) if False else None
    Y = (V - 0.5) * 2
    rr = np.sqrt(U ** 2 + Y ** 2)
    ang = np.arctan2(Y, U)
    for k in range(16):
        a = k / 15
        R = 0.32 + 0.55 * (1 - (1 - a) ** 2.2)
        px, py = (U * 0.5 + 0.5) * 128, (0.5 - Y * 0.5) * 128
        roll = a * 25
        # billowy (ridged) noise, pushed outward with age
        b1 = np.abs(sample(n1, px * 0.9 - U * roll, py * 0.9 - Y * roll + a * 30))
        b2 = np.abs(sample(n2, px * 1.9 + 9, py * 1.9 + a * 60))
        edge = R * (0.7 + 0.55 * b1 + 0.18 * b2)
        D = np.clip(1 - rr / edge, 0, 1)
        D = D ** 0.5 * (0.7 + 0.45 * np.abs(sample(n3, px * 1.6, py * 1.6 + a * 40)))
        # fake lighting from above-left: brighter lit side of every billow
        gy, gx = np.gradient(cv2.GaussianBlur(D, (0, 0), 3))
        light = np.clip(0.65 + 9.0 * (-gx * 0.5 + gy * 0.8), 0.25, 1.3)
        if smoke:
            col = np.full(D.shape + (3,), 255, np.float32) * light[..., None] * (0.55 + 0.45 * D[..., None])
            alpha = smooth(0.02, 0.35, D) * (0.85 - 0.6 * a) * (1 - smooth(0.7, 1, a))
            frames.append(to_rgba(col, alpha))
            continue
        heat = D * (1.25 - 1.15 * a ** 0.8)
        T = np.clip(heat * (0.75 + 0.35 * light), 0, 1)
        fire = ramp(T)
        sooty = np.array([38, 28, 30], np.float32) * light[..., None]
        sootmix = smooth(0.35, 0.05, T)[..., None] * smooth(0.15, 0.6, a)
        col = fire * (1 - sootmix) + sooty * sootmix
        alpha = smooth(0.02, 0.25, D) * (1 - smooth(0.75, 1, a))
        frames.append(to_rgba(col, alpha))
    return sheet(frames)

def jet(seed=21, w=512, h=128):
    """beam texture: U = along length (seamless), V = across"""
    n1 = fbm3((h, w), 3.2, seed); n2 = fbm3((h, w), 2.4, seed + 1)
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    v = (y / (h - 1)) * 2 - 1
    stretch = sample(n1, x * 1.0, y * 2.0)       # long streaks
    fine = sample(n2, x * 1.0, y * 3.0)
    across = np.exp(-(v * (1.6 + 0.6 * stretch)) ** 2 * 2.2)
    T = across * (0.78 + 0.32 * stretch + 0.16 * fine)
    T = np.clip(T, 0, 1)
    alpha = smooth(0.06, 0.4, T)
    return to_rgba(ramp(T * 1.08), alpha)

def ember(s=64):
    y, x = np.mgrid[0:s, 0:s].astype(np.float32)
    r = np.sqrt((x - s / 2 + .5) ** 2 + (y - s / 2 + .5) ** 2) / (s / 2)
    T = np.clip(1 - r, 0, 1) ** 1.6 * 1.25
    return to_rgba(ramp(np.clip(T, 0, 1)), smooth(0.0, 0.5, T))

V2 = None
if __name__ == "__main__":
    cv2.imwrite("tex/FlameLick.png", fire_lick())
    cv2.imwrite("tex/FlameBall.png", fire_ball())
    cv2.imwrite("tex/FlameSmoke.png", fire_ball(31, smoke=True))
    cv2.imwrite("tex/FlameJet.png", jet())
    cv2.imwrite("tex/FlameEmber.png", ember())
    print("ok")
