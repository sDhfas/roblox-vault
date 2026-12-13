import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf, subprocess, os
SR=44100; rng=np.random.default_rng(7)
OUT="/home/claude/sfx2/out"; os.makedirs(OUT,exist_ok=True)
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

