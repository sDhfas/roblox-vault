import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf, subprocess, os
SR=44100; rng=np.random.default_rng(7)
OUT="/home/claude/sfx/out"; os.makedirs(OUT,exist_ok=True)
def t_(d): return np.arange(int(d*SR))/SR
def env(n,a,d,curve=3.0):
    """attack seconds a, then decay to 0 over remaining with power curve"""
    t=np.arange(n)/SR; A=int(a*SR); e=np.ones(n)
    e[:A]=np.linspace(0,1,A)**1.5 if A>0 else e[:A]
    rest=n-A; e[A:]=(1-np.linspace(0,1,rest))**curve
    return e
def band_noise(d,center_fn,width_oct=1.0,nper=1024):
    """noise shaped by a time-varying gaussian band (log-frequency) via STFT"""
    n=int(d*SR); x=rng.standard_normal(n+nper)
    f,tt,Z=sg.stft(x,SR,nperseg=nper,noverlap=nper*3//4)
    lf=np.log2(np.maximum(f,1.0))
    for i,ti in enumerate(tt):
        c=np.log2(max(center_fn(min(ti/d,1.0)),20))
        Z[:,i]*=np.exp(-0.5*((lf-c)/(width_oct/2))**2)
    _,y=sg.istft(Z,SR,nperseg=nper,noverlap=nper*3//4)
    y=y[:n]; return y/ (np.abs(y).max()+1e-9)
def bubble(f0,dur=0.06,rise=1.7,decay=0.03):
    t=t_(dur); f=f0*(1+(rise-1)*t/dur); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t/decay)*(1-np.exp(-t/0.002))
def scatter(n,rate,fmin,fmax,amp=0.3,start=0.0,end=1.0,dur_range=(0.03,0.08)):
    y=np.zeros(n); count=int(rate*n/SR*(end-start))
    for _ in range(count):
        pos=int(rng.uniform(start,end)*n); f0=np.exp(rng.uniform(np.log(fmin),np.log(fmax)))
        b=bubble(f0,rng.uniform(*dur_range),rng.uniform(1.3,2.2),rng.uniform(0.015,0.04))*amp*rng.uniform(0.4,1)
        e=min(n,pos+len(b)); y[pos:e]+=b[:e-pos]
    return y
def sweep_sine(d,f0,f1,curve=1.0):
    t=t_(d); u=(t/d)**curve; f=f0*(f1/f0)**u; return np.sin(2*np.pi*np.cumsum(f)/SR)
def reverb(y,length=1.0,mix=0.25,damp=4.0):
    ir=rng.standard_normal(int(length*SR))*np.exp(-np.arange(int(length*SR))/SR*damp)
    ir=sg.sosfilt(sg.butter(2,6000,'low',fs=SR,output='sos'),ir); ir/=np.sqrt((ir**2).sum())
    w=sg.fftconvolve(y,ir)[:len(y)+int(length*SR*0.6)]
    out=np.zeros(len(w)); out[:len(y)]+=y*(1-mix); out+=w*mix
    return out
def lp(y,fc,o=2): return sg.sosfilt(sg.butter(o,fc,'low',fs=SR,output='sos'),y)
def hp(y,fc,o=2): return sg.sosfilt(sg.butter(o,fc,'high',fs=SR,output='sos'),y)
def fade(y,a=0.01,b=0.05):
    A=int(a*SR);B=int(b*SR); y=y.copy(); y[:A]*=np.linspace(0,1,A); y[-B:]*=np.linspace(1,0,B); return y
def save(name,y,peak=0.89):
    y=fade(y); y=y/(np.abs(y).max()+1e-9)*peak
    wav=f"{OUT}/{name}.wav"; wf.write(wav,SR,(y*32767).astype(np.int16))
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",wav,"-c:a","libvorbis","-q:a","6",f"{OUT}/{name}.ogg"],check=True)
    print(name,round(len(y)/SR,2),"s")

# 1 vortex_open: sub rumble + swirling rising noise band with LFO wobble
d=2.2; n=int(d*SR); t=t_(d)
rum=np.sin(2*np.pi*np.cumsum(38+10*t/d+3*np.sin(2*np.pi*0.7*t))/SR)*(0.6+0.4*lp(rng.standard_normal(n),8,1)*20)
swirl=band_noise(d,lambda u:250*(6**u)*(1+0.25*np.sin(2*np.pi*5*u*d)),0.9)
y=rum*env(n,0.5,0,0.8)*0.9+swirl*env(n,1.2,0,1.2)*0.6+scatter(n,10,250,900,0.25,0.3,1.0)
save("vortex_open",reverb(y,1.2,0.3))
# 2 fall_whoosh: noise band sweeping down, bell envelope
d=1.4; n=int(d*SR)
y=band_noise(d,lambda u:2600*(0.12**u),1.1)*np.sin(np.pi*np.linspace(0,1,n))**1.4
y+=0.3*band_noise(d,lambda u:6000*(0.3**u),0.8)*np.sin(np.pi*np.linspace(0,1,n))**3
save("fall_whoosh",reverb(y,0.8,0.2))
# 3 water_loop (4 s, seamless): churning low-mid water + bubbles
d=4.0; n=int(d*SR); t=t_(d)
churn=band_noise(d,lambda u:550*(1+0.35*np.sin(2*np.pi*u*3)),1.6)*(0.7+0.3*np.sin(2*np.pi*t*0.75))
hiss=band_noise(d,lambda u:3500,1.2)*0.15
bub=scatter(n,18,280,1100,0.35)
y=churn*0.6+hiss+bub
L=int(0.4*SR); y[:L]=y[:L]*np.linspace(0,1,L)+y[-L:]*np.linspace(1,0,L); y=y[:-L]   # crossfade loop
y=y/(np.abs(y).max())*0.75
wf.write(f"{OUT}/water_loop.wav",SR,(y*32767).astype(np.int16)); subprocess.run(["ffmpeg","-loglevel","error","-y","-i",f"{OUT}/water_loop.wav","-c:a","libvorbis","-q:a","6",f"{OUT}/water_loop.ogg"],check=True); print("water_loop",round(len(y)/SR,2))
# 4 hand_emerge: thick 'glorp' + slurp band + big low bubbles
d=1.3; n=int(d*SR)
slurp=band_noise(d,lambda u:380*(2.6**u),0.7)*env(n,0.25,0,2.0)
glorp=scatter(n,14,110,320,0.7,0.0,0.7,(0.08,0.16))
drips=scatter(n,8,900,2200,0.25,0.4,1.0,(0.02,0.04))
y=slurp*0.7+glorp+drips
save("hand_emerge",reverb(y,0.7,0.2))
# 5 burst_splash: thump + broadband crash + spray tail + bubbles + sub boom
d=2.4; n=int(d*SR); t=t_(d)
thump=sweep_sine(0.6,90,32,0.5); thump=np.pad(thump*np.exp(-t_(0.6)/0.18),(0,n-len(thump)))
crash=band_noise(d,lambda u:2200*(0.6**u),2.6)*env(n,0.008,0,6.0)
spray=hp(band_noise(d,lambda u:6500,1.4),2500)*env(n,0.02,0,2.2)*0.5
ticks=scatter(n,60,1500,5000,0.18,0.05,0.8,(0.01,0.025))
bub=scatter(n,20,200,700,0.3,0.1,0.9)
y=thump*1.3+crash*0.9+spray+ticks+bub
save("burst_splash",reverb(y,1.4,0.3))
# 6 launch_whoosh: rising rush
d=1.5; n=int(d*SR)
y=band_noise(d,lambda u:280*(11**u),1.0)*np.sin(np.pi*np.linspace(0,1,n)**0.7)**1.2
y+=0.35*band_noise(d,lambda u:5000*(1.4**u),0.7)*np.linspace(0,1,n)**2*np.exp(-np.linspace(0,1,n)*1.5)
save("launch_whoosh",reverb(y,0.9,0.25))
# 7 land_splash: smaller splash + body thud
d=1.3; n=int(d*SR)
thud=np.pad(sweep_sine(0.35,120,50,0.6)*np.exp(-t_(0.35)/0.09),(0,n-int(0.35*SR)))
crash=band_noise(d,lambda u:1800*(0.6**u),2.2)*env(n,0.006,0,7.0)
ticks=scatter(n,40,1500,4500,0.15,0.03,0.6,(0.01,0.025))
y=thud*1.2+crash*0.8+ticks+scatter(n,10,250,700,0.25,0.05,0.7)
save("land_splash",reverb(y,1.0,0.25))
# 8 goo_drips: sparse thick drips (for the goo falling off)
d=2.0; n=int(d*SR)
y=scatter(n,7,180,520,0.8,0.0,0.85,(0.07,0.14))+scatter(n,6,700,1600,0.3,0.0,0.9,(0.02,0.05))
save("goo_drips",reverb(y,0.6,0.2))
