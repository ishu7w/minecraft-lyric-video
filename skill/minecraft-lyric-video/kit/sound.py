# sound.py : loads sound and finds drum hits, voice starts and the beat. Only numpy and ffmpeg.
import subprocess as sp,numpy as np
def load(f,sr=22050): return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True,stdin=sp.DEVNULL).stdout,np.float32),sr
def stft(y,n=2048,h=512):
    y=np.pad(y,n//2); w=.5-.5*np.cos(2*np.pi*np.arange(n)/n); return np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(y,n)[::h]*w,axis=1)).T.astype(np.float32)
def med(A,k,ax):                                             # running middle value along one direction
    p=[(0,0),(0,0)]; p[ax]=(k//2,k//2); v=np.lib.stride_tricks.sliding_window_view(np.pad(A,p,'reflect'),k,axis=ax); o=np.empty_like(A)
    for i in range(0,A.shape[0],64): o[i:i+64]=np.median(v[i:i+64],axis=-1)
    return o
def hpss(D,margin=1.,k=31):                                  # splits into held sounds (voice) and hits (drums)
    H,P=med(D,k,1),med(D,k,0); e=1e-9; return D*(H**2/(H**2+(P*margin)**2+e)),D*(P**2/(P**2+(H*margin)**2+e))
def peaks(x,a,b,A_,B_,delta,wait):                           # tops that stand out from what is around them
    r=[]; last=-1e9
    for i in range(len(x)):
        if x[i]>0 and x[i]==x[max(0,i-a):i+b].max() and x[i]>=x[max(0,i-A_):i+B_].mean()+delta and i-last>wait: r.append(i); last=i
    return r
def rise(S): d=20*np.log10(np.maximum(S,1e-5)); d=np.maximum(d,d.max()-80); return np.r_[0,np.maximum(0,np.diff(d,axis=1)).mean(0)]          # how much louder each moment is than the one before
def drums(D,P,f,t): low=P[f<140].sum(0); return [float(t[i]) for i in peaks(low/max(low.max(),1e-9),6,6,20,20,.12,8)]
def voice(H,f,t): o=rise(H[(f>250)&(f<3500)]); o=(o-o.min())/max(np.ptp(o),1e-9); return [float(t[i]) for i in peaks(o,2,3,5,5,.07,2)]
def beat(y,sr,lo=70,hi=180,bpm=None):
    """tempo, first beat, bars. One steady tempo is assumed. bpm = the tempo when it is known"""
    h=256; D=stft(y,1024,h); f=np.fft.rfftfreq(1024,1/sr); fr=sr/h; L=np.log1p(20*D/max(D.max(),1e-9)); d=np.maximum(0,np.diff(L,axis=1,prepend=L[:,:1]))
    flat=lambda o:np.maximum(0,o-np.convolve(o,np.ones(int(fr))/int(fr),'same')); unit=lambda o:o/max(np.percentile(o,99),1e-9)
    kick=unit(flat(d[f<150].mean(0))); o=np.minimum(2,unit(flat(d.mean(0)))+kick); n=len(o); ac=np.fft.irfft(np.abs(np.fft.rfft(o-o.mean(),2*n))**2)[:n]; ac/=ac[0]
    at=lambda q:np.interp(q,np.arange(n),ac)
    def score(b): q=60/b*fr; return sum(w*at(k*q) for k,w in((1,1),(2,.7),(3,.3),(4,.9),(8,.6)))*np.exp(-.5*(np.log2(b/100)/.45)**2)          # this step and 2, 3, 4, 8 times it; near 100 is likelier
    R=np.arange(lo,hi,.25); sc=np.array([score(b) for b in R]); w1=R[int(np.argmax(sc))]; other=np.where((np.abs(R/w1-1)>.04)&(np.abs(R/w1-2)>.06)&(np.abs(R/w1-.5)>.03),sc,-9); w2=float(R[int(np.argmax(other))]) if other.max()>.8*sc.max() else None
    if not bpm: bpm=max(np.arange(w1-.6,w1+.6,.01),key=lambda b:comb(o,60/b*fr)[0])
    p=60/bpm*fr; s=np.convolve(kick,[.5,1,.5],'same'); _,ph=comb(s+.35*np.convolve(o,[.5,1,.5],'same'),p); T=ph+p*np.arange(int((n-1-ph)/p)+1); g=[np.interp(T[k::4],np.arange(n),s).mean() for k in range(4)]; bar=int(np.argmax(g))
    t=T/fr; top=[i for i in peaks(o/max(o.max(),1e-9),4,4,30,30,.10,6)]; top=sorted(sorted(top,key=lambda i:-o[i])[:max(8,len(t)//8)])
    return dict(bpm=round(float(bpm),2),maybe=w2,period=round(60/float(bpm),4),offset=round(float(t[0]),3),beats=[round(float(x),3) for x in t],downbeats=[round(float(x),3) for x in t[bar::4]],hits=[round(i/fr,3) for i in top])
def comb(o,p):
    n=len(o); P=np.arange(0,p,.5); K=np.arange(int((n-1)/p)); v=[np.interp(a+p*K,np.arange(n),o).mean() for a in P]; i=int(np.argmax(v)); return v[i],float(P[i])
