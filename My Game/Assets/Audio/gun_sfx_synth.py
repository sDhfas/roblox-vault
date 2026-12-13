# gun_sfx_synth.py -- Mai Zenin gun sounds, synthesized (numpy), packed into ONE atlas (like combat_sfx_synth.py).
import numpy as np, json, wave
SR = 44100
rng = np.random.default_rng(7)
def t(d): return np.arange(int(SR * d)) / SR
def noise(d): return rng.standard_normal(int(SR * d))
def lp(x, a):            # one-pole lowpass, a in (0,1): higher = brighter
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x):
        acc += a * (v - acc); y[i] = acc
    return y
def hp(x, a): return x - lp(x, a)
def env(d, attack, decay):
    tt = t(d); e = np.minimum(1, tt / max(attack, 1e-4)) * np.exp(-tt / decay); return e
def norm(x, g=0.9): return x / (np.max(np.abs(x)) + 1e-9) * g
def echo(x, delay, fb, n=3):
    out = np.concatenate([x, np.zeros(int(SR * delay * n))])
    for k in range(1, n + 1):
        s = int(SR * delay * k); out[s:s + len(x)] += x * (fb ** k)
    return out

def gunshot(d, crack_decay, body_decay, thump_hz, thump_decay, bright=0.6, tail=0.0):
    crack = hp(noise(d), 0.25) * env(d, 0.0005, crack_decay)
    body = lp(noise(d), bright) * env(d, 0.001, body_decay)
    tt = t(d); thump = np.sin(2 * np.pi * thump_hz * tt * (1 - 0.5 * tt / d)) * env(d, 0.001, thump_decay)
    x = crack * 0.9 + body * 1.2 + thump * 1.4
    if tail:
        x = echo(x, tail, 0.35, 3)
    return norm(x)

def revolver(): return gunshot(0.55, 0.012, 0.09, 95, 0.08, 0.5, 0.09)
def ar_shot(): return gunshot(0.28, 0.008, 0.045, 120, 0.04, 0.55)
def sniper(): return gunshot(1.6, 0.02, 0.25, 55, 0.35, 0.35, 0.22)
def rocket_launch():
    d = 1.3; tt = t(d)
    thump = np.sin(2 * np.pi * 60 * tt) * env(d, 0.002, 0.12)
    whoosh = lp(noise(d), 0.08 + 0.1 * np.exp(-tt / 0.4).mean()) * env(d, 0.03, 0.45)
    hiss = hp(noise(d), 0.3) * env(d, 0.01, 0.6) * 0.5
    return norm(thump * 1.5 + whoosh * 2.0 + hiss)
def click():
    d = 0.08; x = hp(noise(d), 0.5) * env(d, 0.0003, 0.004)
    x += np.sin(2 * np.pi * 2400 * t(d)) * env(d, 0.0003, 0.006) * 0.5
    return norm(x, 0.7)
def ratchet():
    d = 0.75; x = np.zeros(int(SR * d))
    for k in range(9):
        s = int(SR * (0.03 + k * 0.075 * (1 + k * 0.06)))
        c = click() * (0.9 - k * 0.06)
        if s + len(c) < len(x): x[s:s + len(c)] += c
    return norm(x, 0.8)
def shell():
    d = 0.35; tt = t(d); x = np.zeros_like(tt)
    for f in (3100, 4700, 6200): x += np.sin(2 * np.pi * f * tt) * env(d, 0.0005, 0.05)
    x2 = np.roll(x * 0.5, int(SR * 0.09))
    return norm(x + x2, 0.5)
def clatter():
    d = 0.9; x = np.zeros(int(SR * d))
    for k, (s, g) in enumerate(((0.0, 1), (0.12, 0.6), (0.21, 0.45), (0.3, 0.3), (0.36, 0.2))):
        dd = 0.25; tt = t(dd)
        hit = lp(noise(dd), 0.4) * env(dd, 0.001, 0.03) + np.sin(2 * np.pi * (220 + 80 * k) * tt) * env(dd, 0.001, 0.06) * 0.8
        i = int(SR * s); x[i:i + len(hit)] += hit * g
    return norm(x, 0.8)
def snap():
    d = 0.3; x = np.zeros(int(SR * d))
    a = click(); b = click()
    x[:len(a)] += a; i = int(SR * 0.11); x[i:i + len(b)] += b * 1.2
    x += lp(noise(d), 0.3) * env(d, 0.001, 0.03) * 0.4
    return norm(x, 0.8)
def summon():
    d = 0.8; tt = t(d)
    x = sum(np.sin(2 * np.pi * f * tt * (1 + 0.4 * tt)) / (i + 1) for i, f in enumerate((440, 660, 990, 1320)))
    x = x * env(d, 0.15, 0.35) + hp(noise(d), 0.4) * env(d, 0.05, 0.2) * 0.3
    x[int(SR * 0.42):int(SR * 0.42) + int(SR * 0.3)] += snap()[:int(SR * 0.3)] * 0.8
    return norm(x, 0.7)
def gold_ping():
    d = 0.6; tt = t(d)
    x = sum(np.sin(2 * np.pi * f * tt) * env(d, 0.002, 0.18 / (i + 1)) for i, f in enumerate((1760, 2640, 3520)))
    return norm(x, 0.55)

SOUNDS = [("gun_revolver", revolver), ("gun_ar", ar_shot), ("gun_sniper", sniper), ("gun_rocket", rocket_launch),
          ("gun_click", click), ("gun_spin", ratchet), ("gun_shell", shell), ("gun_drop", clatter),
          ("gun_snap", snap), ("gun_summon", summon), ("gun_gold", gold_ping)]
GAP = 0.25
parts, slices, pos = [], {}, 0.0
for name, fn in SOUNDS:
    x = fn().astype(np.float32)
    slices[name] = [round(pos, 4), round(len(x) / SR, 4)]
    parts.append(x); parts.append(np.zeros(int(SR * GAP), np.float32))
    pos += len(x) / SR + GAP
atlas = np.concatenate(parts)
pcm = (np.clip(atlas, -1, 1) * 32000).astype(np.int16)
with wave.open("mai_gun_sfx.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
json.dump(slices, open("mai_gun_sfx_slices.json", "w"), indent=1)
print(json.dumps(slices)); print("total", round(pos, 2))
