import subprocess,sys,numpy as np,json
f,clip,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); w,h=108,192
r=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True); print('decode errors:',r.stderr.decode()[:300] or 'none')
a=np.frombuffer(r.stdout,np.uint8).reshape(-1,h,w,3).astype(np.int16); print('frames',len(a),'expected',n)
m=a.mean((1,2,3)); s=a.std((1,2)).mean(1); d=np.abs(np.diff(a,axis=0)).mean((1,2,3))
print('black frames',[int(i) for i in np.where(m<8)[0]]); print('nearly plain frames',[int(i) for i in np.where(s<12)[0]]); print('frozen frames',[int(i) for i in np.where(d<.05)[0]])
j=np.where((d[1:-1]>30)&(d[:-2]<12)&(d[2:]<12))[0]+2; print('sudden changes at',[round(float(i)/60,2) for i in j])
def au(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
x,y=au(f),au(clip); 
for nm,q in (('start',8000),('end',len(y)-8000*4)):
    L=8000*3; c=[np.corrcoef(x[q+o:q+o+L],y[q:q+L])[0,1] for o in range(-400,401)]; print('audio offset',nm,(int(np.argmax(c))-400)/8,'ms, match',round(max(c),3))
