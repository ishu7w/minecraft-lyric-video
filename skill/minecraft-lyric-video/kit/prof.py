# prof.py : loudness of the voice band, hiss (s, ch, snare) and kick every .05 s of audio/clip.wav (0-9), to place syllables
import numpy as np; from sound import *
y,sr=load('audio/clip.wav'); D=stft(y,1024,220); H,Q=hpss(D,2.); f=np.fft.rfftfreq(1024,1/sr)
v=np.abs(H)[(f>300)&(f<3000)].sum(0); hi=np.abs(D)[(f>4500)&(f<9000)].sum(0); lo=np.abs(Q)[f<120].sum(0); R={}
for n,a in(('voice',v),('hiss ',hi),('kick ',lo)):
    a=a/np.percentile(a,99); R[n]=[a[i*5:(i+1)*5].mean() for i in range(len(a)//5)]
for k in range(0,len(R['voice']),40):
    print('      '+''.join(('%-10.1f'%((k+q)*.05)) for q in range(0,40,10)))
    for n in R: print(n,''.join('%d'%min(9,int(9.9*x)) for x in R[n][k:k+40]))
