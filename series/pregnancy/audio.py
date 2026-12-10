import numpy as np, wave
SR=44100
def wr(n,x):
    x=np.clip(x,-1,1); w=wave.open(n,'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
def note(f,d,a=0.2,h=(1,.5,.25)):
    t=np.arange(int(d*SR))/SR; x=sum(a*k*np.sin(2*np.pi*f*(i+1)*t) for i,k in enumerate(h))
    env=np.minimum(1,t/0.8)*np.minimum(1,(d-t)/0.8); return x*env
mf=lambda m:440*2**((m-69)/12)
chords=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]]
L=100; out=np.zeros(int(L*SR)+6*SR)
i=0;t0=0
while t0<L:
    c=chords[i%4]
    for m in c: s=note(mf(m),4.2,0.07); out[int(t0*SR):int(t0*SR)+len(s)]+=s
    s=note(mf(c[0]-12),4.2,0.08); out[int(t0*SR):int(t0*SR)+len(s)]+=s
    for k,m in enumerate([c[0]+12,c[1]+12,c[2]+12,c[1]+12]*2):
        tt=np.arange(int(0.5*SR))/SR; p=0.05*np.sin(2*np.pi*mf(m)*tt)*np.exp(-tt*6)
        a=int((t0+k*0.5)*SR); out[a:a+len(p)]+=p
    t0+=4;i+=1
out=out[:int(L*SR)]; f=np.ones_like(out); n=int(2*SR); f[-n:]=np.linspace(1,0,n); f[:n]=np.linspace(0,1,n)
wr('music.wav',out*f/np.abs(out).max()*0.9)
t=np.arange(int(0.5*SR))/SR
noise=np.random.randn(len(t)); 
from numpy.fft import rfft,irfft
wh=np.convolve(noise,np.ones(30)/30,'same')*np.sin(np.pi*t/0.5)**2*0.5; wr('whoosh.wav',wh)
t=np.arange(int(0.15*SR))/SR; wr('pop.wav',0.5*np.sin(2*np.pi*(900-3000*t)*t)*np.exp(-t*30))
t=np.arange(int(1.2*SR))/SR; wr('shimmer.wav',sum(0.12*np.sin(2*np.pi*f*t) for f in [1318,1568,2093,2637])*np.exp(-t*3))
t=np.arange(int(0.25*SR))/SR; sh=np.random.randn(len(t))*np.exp(-t*25)*0.6; sh[int(0.1*SR):]+=np.random.randn(len(t)-int(0.1*SR))*np.exp(-t[:len(t)-int(0.1*SR)]*40)*0.5; wr('shutter.wav',sh)
print('ok')
