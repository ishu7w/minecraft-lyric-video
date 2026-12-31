# flick.py : one render process that lost something (mirror, light) shows as its pictures being different from their neighbours while the others are fine. Lists such runs.
import subprocess,numpy as np,os,collections
r=subprocess.run(['ffmpeg','-v','error','-framerate','60','-i','full/%04d.png','-vf','scale=54:96','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout
A=np.frombuffer(r,np.uint8).reshape(-1,96,54,3).astype(float); B=A.reshape(-1,6,16,3,18,3).mean((2,4,5)); n=len(B); D=np.zeros(n)
for j in range(1,n-1): a=np.abs(B[j]-(B[j-1]+B[j+1])/2); m=np.abs(B[j-1]-B[j+1]); D[j]=(a-m*.6).max()   # differs from both, while they agree
def who(j):
    try: return open(f'full/{j:04d}.fp').read().split()[1]
    except (OSError,IndexError): return j%3
W=[who(j) for j in range(n)]; G=collections.defaultdict(list); [G[w].append(j) for j,w in enumerate(W)]; out=0
for w,J in G.items():
    runs=[]
    for j in [j for j in J if D[j]>2]:
        if runs and j-runs[-1][-1]<=6: runs[-1].append(j)
        else: runs.append([j])
    for q in runs:
        if len(q)<3: continue
        o=[j for j in range(q[0],q[-1]+1) if W[j]!=w]; f=sum(D[j]>2 for j in o)/max(1,len(o))
        if f<.34: out+=1; print('FLICKER process',w,len(q),'pictures %.2f-%.2f s'%(q[0]/60,q[-1]/60))
print('flick:',out,'stretches where only one process differs')
