# blink.py film.mp4 : finds single pictures (or pairs) that differ from both neighbours while the neighbours match: something brushed past the lens
import sys,subprocess,numpy as np
W,H=54,96; r=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','scale=%d:%d'%(W,H),'-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout
A=np.frombuffer(r,np.uint8).reshape(-1,H,W,3).astype(float); d=lambda a,b:np.abs(A[a]-A[b]).mean(); out=[]
for g in(1,2):
    for i in range(1,len(A)-g):
        n=d(i-1,i+g); m=min(d(i-1,i),d(i,i+g))
        if m>7 and m>1.5*n: out.append((round(i/60,3),i,g,round(m,1),round(n,1)))
print(len(A),'pictures'); [print('BLINK',*o) for o in out]
