# wcs_sfx_synth.py - Ryomen Sukuna's World Cutting Slash sound atlas (one file, sliced in game by PlaybackRegion).
# Same pipeline as combat_sfx_synth.py (lib.py). Layers, by stage:
#   activate  : sub swell + dark rumble + faint metallic shimmer        (stage 1: something is very wrong)
#   drone     : riser that ends in a HARD STOP exactly at the cut       (stage 2 bed, 1.30 s, aligned to the release)
#   chant1-3  : gong-like strike per chant phrase, each higher/brighter (stage 2 accents)
#   cut       : razor transient + 'shing' + high ring                   (stage 3: the cut itself)
#   boom      : sub drop + distorted crack + long tail                  (stage 3: the weight)
#   tear      : space ripping, sweeps down, crackling grains            (stage 3: travels along the line)
#   after     : debris rumble + stone crackle + faint ear ring          (stage 4)
import json, os, numpy as np, scipy.signal as sg, scipy.io.wavfile as wf, subprocess
from lib import *
rng = np.random.default_rng(23)
S = {}
def pad(y, n): return np.pad(y, (0, max(0, n - len(y))))[:n]
def dist(y, k=3): return np.tanh(y * k) / np.tanh(k)
def add(name, y, rv=None, peak=0.89):
    if rv: y = reverb(y, *rv)
    y = fade(y, 0.002, 0.04); y = y / (np.abs(y).max() + 1e-9) * peak; S[name] = y.astype(np.float32)
def bell(t, f0, parts, taus, amps):
    return sum(a * np.sin(2 * np.pi * f0 * p * t + rng.uniform(0, 6)) * np.exp(-t / tau) for p, tau, a in zip(parts, taus, amps))

# ---- activate (1.3 s): something heavy wakes up
d = 1.3; n = int(d * SR); t = t_(d)
sub = np.sin(2 * np.pi * np.cumsum(34 + 18 * (t / d) ** 0.7) / SR) * env(n, 0.25, 0, 1.4)
rum = lp(band_noise(d, lambda u: 90 + 140 * u, 1.6), 400) * env(n, 0.35, 0, 1.2)
shim = hp(band_noise(d, lambda u: 5200, 0.5), 3500) * env(n, 0.6, 0, 1.0) * 0.18
add("activate", sub * 1.0 + rum * 0.8 + shim, (1.2, 0.25))

# ---- drone (1.30 s, hard stop at the end = the release)
d = 1.30; n = int(d * SR); t = t_(d)
u = t / d
rise = band_noise(d, lambda x: 160 * (16 ** (x ** 1.6)), 0.9) * (u ** 2.2)
tone = np.sin(2 * np.pi * np.cumsum(55 * (2.0 ** (u * 1.2))) / SR) * (0.35 + 0.65 * u) * (0.85 + 0.15 * np.sin(2 * np.pi * (6 + 14 * u) * t))
air = hp(band_noise(d, lambda x: 7000, 0.6), 4000) * u ** 3 * 0.35
y = rise * 0.9 + tone * 0.55 + air
y[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))   # hard stop
S["drone"] = (y / (np.abs(y).max() + 1e-9) * 0.85).astype(np.float32)   # no tail on purpose

# ---- chant strikes (gong-ish, inharmonic, with a low thud + reversed air pull-in)
for i, (f0, bright) in enumerate([(98, 0.7), (123, 0.85), (147, 1.0)]):
    d = 1.4; n = int(d * SR); t = t_(d)
    g = bell(t, f0, [1, 2.04, 2.76, 3.91, 5.43, 6.8], [0.9, 0.55, 0.42, 0.3, 0.2, 0.14], [1, 0.6 * bright, 0.45, 0.35 * bright, 0.25 * bright, 0.15 * bright])
    g *= (1 - np.exp(-t / 0.003))
    thud = np.sin(2 * np.pi * np.cumsum(70 * (1 - 0.35 * np.minimum(t / 0.3, 1))) / SR) * np.exp(-t / 0.18)
    strike = hp(rng.standard_normal(n), 1500) * np.exp(-t / 0.01) * 0.35
    pre = int(0.22 * SR)   # reversed air swell that pulls INTO the strike
    suck = band_noise(0.22, lambda x: 900 * (4 ** x), 1.0) * np.linspace(0, 1, pre) ** 3 * 0.45
    y = np.concatenate([suck, g * 0.8 + thud * 0.9 + strike])
    add(f"chant{i+1}", y, (1.6, 0.3))
CHANT_PRE = 0.22   # the strike lands this long after each chant slice starts

# ---- cut (0.8 s): razor + shing + ring
d = 0.8; n = int(d * SR); t = t_(d)
crack = hp(rng.standard_normal(n), 1800) * np.exp(-t / 0.006)
snap = band_noise(d, lambda x: 9000 * (0.2 ** min(x * 12, 1)), 1.3) * np.exp(-t / 0.03)   # 9k -> 1.8k whip in ~65 ms
shing = band_noise(d, lambda x: 6500 * (1.4 ** x), 0.35) * np.exp(-t / 0.09)
ring = bell(t, 4180, [1, 1.51, 2.32], [0.35, 0.22, 0.12], [1, 0.5, 0.3])
air = band_noise(d, lambda x: 2600 * (0.4 ** x), 1.2) * np.exp(-t / 0.05)
add("cut", crack * 1.3 + snap * 1.0 + shing * 0.8 + ring * 0.3 + air * 0.6, (0.6, 0.18))

# ---- boom (2.4 s): the weight under the cut
d = 2.4; n = int(d * SR); t = t_(d)
sub = sweep_sine(d, 72, 26, 0.45) * np.exp(-t / 0.75)
body = dist(sweep_sine(0.5, 140, 55, 0.5) * np.exp(-t_(0.5) / 0.09), 3)
grit = lp(band_noise(d, lambda x: 900 * (0.25 ** x), 2.2), 3000) * np.exp(-t / 0.35) * 0.6
add("boom", dist(sub * 1.4 + pad(body, n) * 0.9 + grit, 1.8), (1.8, 0.3))

# ---- tear (1.3 s): space ripping open, travels along the line
d = 1.3; n = int(d * SR); t = t_(d)
rip = band_noise(d, lambda x: 3400 * (0.12 ** x), 1.1) * env(n, 0.015, 0, 1.6)
comb = rip + 0.7 * np.roll(rip, int(0.0022 * SR)) * np.sin(2 * np.pi * 3 * t)   # moving comb = flanged tearing
grains = scatter(n, 120, 700, 4200, 0.35, 0.02, 0.85, (0.006, 0.02)) * env(n, 0.01, 0, 1.8)
add("tear", comb * 0.9 + grains, (0.9, 0.22))

# ---- aftermath (3.2 s): rumble, stones settling, faint ear ring
d = 3.2; n = int(d * SR); t = t_(d)
rum = lp(band_noise(d, lambda x: 120 * (0.6 ** x), 1.8), 500) * env(n, 0.05, 0, 1.3)
stones = scatter(n, 22, 180, 900, 0.55, 0.0, 0.75, (0.03, 0.09)) * env(n, 0.02, 0, 1.5)
ring = np.sin(2 * np.pi * 7600 * t) * np.exp(-t / 0.9) * env(n, 0.08, 0, 0.6) * 0.05
add("after", rum * 0.9 + stones + ring, (1.4, 0.3))

# ---- atlas
GAP = 0.25
order = ["activate", "drone", "chant1", "chant2", "chant3", "cut", "boom", "tear", "after"]
pos, slices, parts = 0.0, {}, []
for k in order:
    y = S[k]; slices[k] = [round(pos, 4), round(len(y) / SR, 4)]
    parts += [y, np.zeros(int(GAP * SR), np.float32)]; pos += len(y) / SR + GAP
atlas = np.concatenate(parts)
out = os.environ.get("SFX_OUT", "/home/claude/wcsaudio/out"); os.makedirs(out, exist_ok=True)
wav = f"{out}/WorldCutSFX.wav"
wf.write(wav, SR, (atlas * 32767).astype(np.int16))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav, "-c:a", "libvorbis", "-q:a", "7", f"{out}/WorldCutSFX.ogg"], check=True)
slices["_chant_pre"] = CHANT_PRE
json.dump(slices, open(f"{out}/WorldCutSFX_slices.json", "w"), indent=1)
print(json.dumps(slices), round(len(atlas) / SR, 2), "s")
