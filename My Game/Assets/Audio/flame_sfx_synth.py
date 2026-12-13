# flame_sfx_synth.py - Ryomen Sukuna's Flame Arrow sound atlas (one file, sliced in game by PlaybackRegion).
# Same pipeline as wcs_sfx_synth.py (lib.py). Layers, by stage:
#   ignite  : match-strike 'fwoomp' as the fire bursts into his palm
#   crackle : living fire in his hand (hiss + crackles + flutter), plays under the whole hold
#   nock    : flare as the flame stretches into the arrow between his hands
#   charge  : roar that builds through the draw and is sucked in right before the release
#   launch  : the release: crack + heavy whump + blowtorch roar
#   travel  : jet roar riding on the arrow
#   gather  : the arrow collapsing inward just before it detonates
#   boom    : the detonation: crack, sub drop, rolling fireball
#   tail    : the fire burning out, embers and debris settling
import json, os, numpy as np, scipy.signal as sg, scipy.io.wavfile as wf, subprocess
from lib import *
rng = np.random.default_rng(41)
S = {}
def dist(y, k=3): return np.tanh(y * k) / np.tanh(k)
def add(name, y, rv=None, peak=0.89):
    if rv: y = reverb(y, *rv)
    y = hp(y, 28, 4)
    y = fade(y, 0.002, 0.04); y = y / (np.abs(y).max() + 1e-9) * peak; S[name] = y.astype(np.float32)
def flutter(n, rate=9, depth=0.5, seed=0):
    """random turbulent amplitude modulation (fire is never steady)"""
    r = np.random.default_rng(seed); k = max(4, int(n / SR * rate))
    pts = r.uniform(1 - depth, 1, k + 1)
    return np.interp(np.arange(n), np.linspace(0, n, k + 1), pts)
def crackles(n, rate, amp=0.5, lo=1800, hi=7000):
    y = np.zeros(n); count = int(rate * n / SR)
    for _ in range(count):
        pos = rng.integers(0, n - 400); L = rng.integers(20, 220)
        click = rng.standard_normal(L) * np.exp(-np.arange(L) / rng.uniform(8, 40)) * amp * rng.uniform(0.2, 1) ** 2
        y[pos:pos + L] += click
    return sg.sosfilt(sg.butter(2, [lo, hi], 'band', fs=SR, output='sos'), y)
def roar(d, lo=180, hi=900, fl=8, seed=1):
    n = int(d * SR); x = rng.standard_normal(n)
    y = sg.sosfilt(sg.butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
    return y / (np.abs(y).max() + 1e-9) * flutter(n, fl, 0.55, seed)

# ---- ignite (0.9 s)
d = 0.9; n = int(d * SR); t = t_(d)
fw = band_noise(d, lambda u: 500 + 2600 * np.exp(-((u - 0.12) / 0.1) ** 2), 1.4) * env(n, 0.03, 0, 2.2)
thump = np.sin(2 * np.pi * np.cumsum(95 * np.exp(-t / 0.12) + 45) / SR) * np.exp(-t / 0.13) * (1 - np.exp(-t / 0.004))
add("ignite", fw * 0.9 + thump * 0.7 + crackles(n, 60, 0.9) * env(n, 0.02, 0, 1.5), (0.6, 0.18))

# ---- crackle (2.2 s) living fire in the palm
d = 2.2; n = int(d * SR)
bed = lp(hp(rng.standard_normal(n), 900), 5000) * flutter(n, 11, 0.6, 3) * 0.18
low = roar(d, 120, 420, 6, 4) * 0.35
add("crackle", fade(bed + low + crackles(n, 38, 1.0) + crackles(n, 8, 1.4, 500, 1800), 0.15, 0.3), (0.5, 0.12))

# ---- nock (0.7 s) flame stretching into an arrow
d = 0.7; n = int(d * SR)
sw = band_noise(d, lambda u: 300 * (9 ** u), 1.2) * env(n, 0.22, 0, 1.4)
add("nock", sw + crackles(n, 70, 0.7) * env(n, 0.1, 0, 1.2) + roar(d, 150, 600, 14, 5) * 0.4 * env(n, 0.2, 0, 1.3), (0.6, 0.16))

# ---- charge (0.85 s) building roar, sucked in right at the end
d = 0.85; n = int(d * SR); t = t_(d); u = t / d
r = band_noise(d, lambda x: 180 * (7 ** x), 1.6) * (0.15 + 0.85 * u ** 1.6)
r *= flutter(n, 14 + 40 * 0.5, 0.45, 6)
suck = np.where(u > 0.86, 1 - (u - 0.86) / 0.14, 1) ** 0.6
rise = sweep_sine(d, 70, 150, 1.4) * u ** 2 * 0.35
add("charge", (r + rise + crackles(n, 90, 0.6) * u) * suck, None)

# ---- launch (1.4 s) explosive release
d = 1.4; n = int(d * SR); t = t_(d)
crack = rng.standard_normal(n) * np.exp(-t / 0.006) * 1.4
whump = np.sin(2 * np.pi * np.cumsum(30 + 120 * np.exp(-t / 0.07)) / SR) * np.exp(-t / 0.28) * (1 - np.exp(-t / 0.003))
jet = roar(d, 250, 2600, 26, 7) * env(n, 0.01, 0, 1.6)
hiss = hp(rng.standard_normal(n), 3500) * np.exp(-t / 0.25) * 0.35
add("launch", dist(crack + whump * 1.3 + jet * 0.9 + hiss, 2.2), (0.9, 0.2))

# ---- travel (1.6 s) blowtorch roar riding the arrow
d = 1.6; n = int(d * SR)
tr = roar(d, 160, 1800, 32, 8) * 0.8 + lp(hp(rng.standard_normal(n), 2000), 7000) * flutter(n, 40, 0.7, 9) * 0.25
add("travel", fade(tr + crackles(n, 50, 0.6), 0.05, 0.35), None)

# ---- gather (0.45 s) collapse inward
d = 0.45; n = int(d * SR); t = t_(d); u = t / d
g = band_noise(d, lambda x: 4000 * (0.15 ** (1 - x)), 1.0) * u ** 2.2
pinch = np.sin(2 * np.pi * np.cumsum(220 + 900 * u ** 3) / SR) * u ** 3 * 0.3
add("gather", g + pinch, None)

# ---- boom (3.0 s) detonation
d = 3.0; n = int(d * SR); t = t_(d)
crack = rng.standard_normal(n) * np.exp(-t / 0.01) * 1.5
sub = np.sin(2 * np.pi * np.cumsum(28 + 70 * np.exp(-t / 0.18)) / SR) * np.exp(-t / 0.9) * (1 - np.exp(-t / 0.004))
body = lp(band_noise(d, lambda x: 700 * (0.25 ** x) + 60, 2.0), 1600) * env(n, 0.012, 0, 1.7)
fireball = roar(d, 140, 1400, 10, 10) * env(n, 0.05, 0, 2.0) * 0.6
add("boom", dist(crack + sub * 1.6 + body * 1.2 + fireball, 2.6), (1.8, 0.32))

# ---- tail (2.6 s) burning out
d = 2.6; n = int(d * SR)
burn = roar(d, 120, 700, 7, 11) * env(n, 0.2, 0, 1.4) * 0.6
pebbles = scatter(n, 18, 200, 1100, 0.5, 0.0, 0.7, (0.02, 0.07)) * env(n, 0.05, 0, 1.4)
add("tail", burn + crackles(n, 40, 0.9) * env(n, 0.1, 0, 1.3) + pebbles, (1.0, 0.22))

GAP = 0.25
order = ["ignite", "crackle", "nock", "charge", "launch", "travel", "gather", "boom", "tail"]
pos, slices, parts = 0.0, {}, []
for k in order:
    y = S[k]; slices[k] = [round(pos, 4), round(len(y) / SR, 4)]
    parts += [y, np.zeros(int(GAP * SR), np.float32)]; pos += len(y) / SR + GAP
atlas = np.concatenate(parts)
out = os.environ.get("SFX_OUT", "/home/claude/wcsaudio/out"); os.makedirs(out, exist_ok=True)
wav = f"{out}/FlameArrowSFX.wav"
wf.write(wav, SR, (atlas * 32767).astype(np.int16))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav, "-c:a", "libvorbis", "-q:a", "7", f"{out}/FlameArrowSFX.ogg"], check=True)
json.dump(slices, open(f"{out}/FlameArrowSFX_slices.json", "w"), indent=1)
print(json.dumps(slices), round(len(atlas) / SR, 2), "s")
