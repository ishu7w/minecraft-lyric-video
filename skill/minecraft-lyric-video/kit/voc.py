# voc.py a b : picture of the voice band with .1 s marks, to place words by eye
import wave,numpy as np,sys
from PIL import Image,ImageDraw
w=wave.open('audio/song16.wav'); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16)/32768; sr=16000
Z=int(sys.argv[4]) if len(sys.argv)>4 else 330
a,b=float(sys.argv[1]),float(sys.argv[2]); n=1024; h=80; s=x[int(a*sr):int(b*sr)+n]
S=np.array([np.abs(np.fft.rfft(s[i:i+n]*np.hanning(n)))[:230] for i in range(0,len(s)-n,h)]).T
S=20*np.log10(S+1e-4); S=np.clip((S-S.max()+55)/55,0,1); im=Image.fromarray((255*S[::-1]).astype('uint8')).resize((int((b-a)*Z),420)); W,H=im.size
c=Image.new('RGB',(W,H+22),'black'); c.paste(im.convert('RGB'),(0,0)); d=ImageDraw.Draw(c)
for k in range(int((b-a)*10)+1):
    X=int(k*Z/10); d.line((X,0,X,H if k%5==0 else 8),fill=(255,190,0) if k%5==0 else (255,255,255)); 
    if k%5==0: d.text((X+3,H+4),'%.1f'%(a+k*.1),fill='white')
c.save(sys.argv[3])
