import numpy as np, json, subprocess, scipy.io.wavfile as wf, scipy.signal as sg
from lib import *
rng=np.random.default_rng(11)
S={}
def pad(y,n): return np.pad(y,(0,max(0,n-len(y))))[:n]
def boom(d,f0,f1,tau): return sweep_sine(d,f0,f1,0.5)*np.exp(-t_(d)/tau)
def click(d=0.02,fc=3000):
    n=int(d*SR); return hp(rng.standard_normal(n),fc)*np.exp(-np.arange(n)/SR/0.004)
def whoosh(d,f0,f1,w=1.0,shape=1.3):
    n=int(d*SR); return band_noise(d,lambda u:f0*(f1/f0)**u,w)*np.sin(np.pi*np.linspace(0,1,n))**shape
def dist(y,k=3): return np.tanh(y*k)/np.tanh(k)
def add(name,y,rv=None):
    if rv: y=reverb(y,*rv)
    y=fade(y,0.002,0.03); y=y/(np.abs(y).max()+1e-9)*0.89; S[name]=y.astype(np.float32)

# ---------- M1 (v2: JJS-style -- airy low whooshes, meaty SLAP hits, no clicks)
def airy(d,f0,f1,w=1.3,shape=1.0):
    n=int(d*SR); e=np.sin(np.pi*np.linspace(0,1,n)**0.8)**shape
    return lp(band_noise(d,lambda u:f0*(f1/f0)**u,w),2600)*e
for i,(f0,f1,d) in enumerate([(260,620,0.34),(230,560,0.36),(280,680,0.32)]):
    add(f"swing{i+1}", airy(d,f0,f1,1.3,1.1)+0.35*airy(d,f0*0.6,f1*0.6,1.0,1.4), (0.25,0.1))
add("swing_heavy", airy(0.5,150,520,1.4,1.0)+0.5*airy(0.5,90,300,1.0,1.3), (0.4,0.12))
def slap(d,body=180,bright=1.0,boom=0.0):
    n=int(d*SR); t=t_(d)
    crack=band_noise(d,lambda u:2400,2.2)*np.exp(-t/0.012)            # sharp skin crack (band-limited, not a click)
    smack=band_noise(d,lambda u:900*(0.7**u),1.4)*np.exp(-t/0.045)    # fleshy mid smack
    thud=np.sin(2*np.pi*np.cumsum(body*(1-0.4*t/d))/SR)*np.exp(-t/0.06)
    y=crack*0.9*bright+smack*0.8+thud*0.7
    if boom>0: y+=pad(boom_(0.5,75,32,0.16),n)*boom
    y=lp(y,7000)
    return y*(1-np.exp(-t/0.0015))
def boom_(d,f0,f1,tau): return sweep_sine(d,f0,f1,0.5)*np.exp(-t_(d)/tau)
add("hit_light", slap(0.32,190,1.0), (0.35,0.12))
add("hit_heavy", dist(slap(0.7,140,1.1,1.3),1.6), (0.7,0.2))
n=int(0.5*SR)
mt=t_(0.5); ring=sum(np.sin(2*np.pi*f*mt)*np.exp(-mt/dd) for f,dd in [(1240,0.12),(1873,0.08),(2711,0.06),(3390,0.05)])
add("metal_hit", pad(slap(0.3,170,0.8),n)+ring*0.3,(0.5,0.15))
n=int(0.55*SR); tt=t_(0.55)
tw=np.sin(2*np.pi*(150+40*np.exp(-tt/0.03))*tt)*np.exp(-tt/0.12)+0.4*np.sin(2*np.pi*300*tt)*np.exp(-tt/0.07)+0.2*np.sin(2*np.pi*455*tt)*np.exp(-tt/0.05)
add("bow_twang", tw+airy(0.55,900,400,0.9,2.5)*0.25,(0.5,0.15))
# ---------- KAMO
d=0.55; n=int(d*SR)
add("blood_charge", band_noise(d,lambda u:300*(4**u),0.8)*env(n,0.4,0,0.6)*0.7+scatter(n,30,200,600,0.5,0,1,(0.04,0.08)),(0.4,0.15))
d=0.75; n=int(d*SR)
add("blood_shot", pad(click(0.03,2000),n)+hp(band_noise(d,lambda u:5000*(0.6**u),1.0),1500)*env(n,0.005,0,3)*0.9+pad(boom(0.25,200,80,0.06),n)*0.6+scatter(n,40,500,1800,0.2,0.1,0.8,(0.02,0.04)),(0.7,0.2))
d=0.42; n=int(d*SR)
add("blood_slash", whoosh(d,1200,4000,0.7,1.8)+scatter(n,50,300,900,0.35,0.3,1.0,(0.03,0.06))+0.3*band_noise(d,lambda u:2500,0.6)*env(n,0.15,0,2),(0.4,0.15))
d=0.9; n=int(d*SR); y=np.zeros(n)
for k in range(4):
    s=int(k*0.11*SR); w=whoosh(0.3,900,3000,0.7,1.5)+pad(click(0.02,1800),int(0.3*SR))*0.6
    y[s:s+len(w)]+=w[:n-s]
add("blood_whip", y+scatter(n,25,250,700,0.3,0.2,1.0),(0.6,0.2))
d=1.5; n=int(d*SR); tt=t_(d)
roar=band_noise(d,lambda u:180*(3**u),1.4)*env(n,0.5,0,1.2)
hum=np.sin(2*np.pi*np.cumsum(55+30*tt/d)/SR)*env(n,0.3,0,1.0)*0.6
add("aura_rise", roar+hum+0.3*band_noise(d,lambda u:4000,0.8)*env(n,0.8,0,1.5),(1.0,0.25))
# ---------- MECHAMARU
d=0.6; n=int(d*SR)
add("missile_launch", pad(click(0.03,800),n)*0.7+band_noise(d,lambda u:600*(0.5**u),1.6)*env(n,0.01,0,2.5)+whoosh(d,1500,500,1.0,1.0)*0.5,(0.5,0.15))
d=1.5; n=int(d*SR)
add("explosion", dist(pad(boom(0.8,70,28,0.3),n)*1.5+band_noise(d,lambda u:1500*(0.3**u),2.5)*env(n,0.004,0,3.5)+scatter(n,40,800,3000,0.15,0.05,0.8,(0.01,0.03)),2.2),(1.3,0.3))
d=1.0; n=int(d*SR); tt=t_(d)
add("beam_charge", sweep_sine(d,220,1400,1.5)*env(n,0.6,0,0.3)*0.5+band_noise(d,lambda u:400*(6**u),0.6)*env(n,0.8,0,0.3)*0.6,(0.5,0.2))
d=1.3; n=int(d*SR); tt=t_(d)
saw=sg.sawtooth(2*np.pi*95*tt)*0.5+sg.sawtooth(2*np.pi*190.7*tt)*0.3
add("beam_fire", lp(saw,1800)*(0.8+0.2*np.sin(2*np.pi*13*tt))*env(n,0.01,0,0.8)+band_noise(d,lambda u:2500,1.2)*env(n,0.01,0,1.2)*0.6+pad(boom(0.3,160,60,0.1),n),(0.8,0.2))
d=0.7; n=int(d*SR); y=np.zeros(n)
for k,s in enumerate([0,0.22,0.38,0.5,0.6]):
    b=np.sin(2*np.pi*1850*t_(0.06))*np.exp(-t_(0.06)/0.03); p=int(s*SR); y[p:p+len(b)]+=b[:n-p]
add("beep", y,(0.3,0.1))
d=0.8; n=int(d*SR)
add("rocket_fist", band_noise(d,lambda u:500*(2**u),1.4)*env(n,0.08,0,1.2)+whoosh(d,400,2400,1.0,1.1)*0.6+pad(click(0.02,1000),n)*0.5,(0.6,0.2))
# ---------- TODO
d=0.7; n=int(d*SR)
add("clap", pad(hp(rng.standard_normal(int(0.05*SR)),900)*np.exp(-t_(0.05)/0.012),n)*1.4+pad(boom(0.12,220,120,0.03),n)*0.5,(1.1,0.35))
d=0.5; n=int(d*SR)
rev=whoosh(d,700,3500,0.9,1.0)*np.linspace(0,1,n)**2
add("swap", rev+pad(np.pad(click(0.03,1500),(int(0.42*SR),0)),n)*0.9,(0.4,0.15))
d=1.3; n=int(d*SR); tt=t_(d)
crack=dist(pad(click(0.06,400),n)*2+pad(boom(0.6,90,30,0.2),n)*1.6,4)
zap=hp(rng.standard_normal(n),2000)*(np.abs(np.sin(2*np.pi*23*tt))>0.6)*env(n,0.005,0,3)*0.5
add("black_flash", crack+zap+band_noise(d,lambda u:1200*(0.3**u),2.0)*env(n,0.003,0,4)*0.7,(1.2,0.3))
# ---------- YUKI
d=1.6; n=int(d*SR)
add("heavy_slam", dist(pad(boom(1.0,60,22,0.35),n)*1.8+band_noise(d,lambda u:800*(0.3**u),2.4)*env(n,0.004,0,3)+scatter(n,30,120,400,0.4,0.05,0.9,(0.05,0.12)),2.5),(1.5,0.3))
d=0.8; n=int(d*SR); tt=t_(d)
add("garuda", whoosh(d,400,2000,1.0,1.0)*0.8+sweep_sine(d,900,1600,0.6)*env(n,0.2,0,1.5)*0.25+np.sin(2*np.pi*np.cumsum(1300+400*np.sin(2*np.pi*7*tt))/SR)*env(n,0.3,0,2)*0.2,(0.7,0.2))
d=1.5; n=int(d*SR); tt=t_(d)
shim=sum(np.sin(2*np.pi*f*tt+rng.uniform(0,6))*(0.5+0.5*np.sin(2*np.pi*rng.uniform(4,9)*tt)) for f in [880,1320,1760,2217,2637])
add("star_power", shim*env(n,0.5,0,1.2)*0.4+band_noise(d,lambda u:200*(5**u),1.0)*env(n,0.6,0,1.0)*0.7+np.sin(2*np.pi*np.cumsum(60+60*tt/d)/SR)*env(n,0.4,0,1)*0.5,(1.2,0.3))
d=0.8; n=int(d*SR)
add("mass_kick", whoosh(0.4,300,1800,1.1,1.0).tolist() and np.concatenate([whoosh(0.3,300,1800,1.1,1.0),dist(pad(boom(0.5,90,30,0.15),int(0.5*SR))*1.5+pad(click(0.03,800),int(0.5*SR)),2)]),(0.9,0.25))

# ---------- atlas
gap=int(0.25*SR); parts=[]; table={}; pos=0
for name,y in S.items():
    table[name]=[round(pos/SR,4),round(len(y)/SR,4)]
    parts.append(y); parts.append(np.zeros(gap,np.float32)); pos+=len(y)+gap
atlas=np.concatenate(parts)
wf.write("out/sfx_atlas.wav",SR,(atlas*32767).astype(np.int16))
subprocess.run(["ffmpeg","-loglevel","error","-y","-i","out/sfx_atlas.wav","-c:a","libvorbis","-q:a","6","out/sfx_atlas.ogg"],check=True)
json.dump(table,open("out/sfx_atlas.json","w"),indent=0)
print(len(S),"sounds, atlas",round(len(atlas)/SR,2),"s")
