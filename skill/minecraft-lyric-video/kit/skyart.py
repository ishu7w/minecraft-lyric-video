# draws the pixel galaxy and nebula pictures (own drawings) used by skypic()
import numpy as np
from PIL import Image
R=np.random.default_rng(11)
def fbm(n,o,seed,p=.55):
    r=np.random.default_rng(seed); a=np.zeros((n,n)); w=1
    for k in range(o):
        c=3*2**k; g=r.random((c+1,c+1)); im=np.asarray(Image.fromarray(g.astype('f')).resize((n,n),Image.BICUBIC)); a+=w*im; w*=p
    a-=a.min(); return a/a.max()
def ramp(v,st):
    v=np.clip(v,0,1); o=np.zeros(v.shape+(3,)); ks=[s[0] for s in st]; cs=np.array([[int(s[1][i:i+2],16) for i in (1,3,5)] for s in st],float)
    for c in range(3): o[...,c]=np.interp(v,ks,cs[:,c])
    return o
n=300; y,x=np.mgrid[0:n,0:n]; u=(x-n/2)/(n/2); v=(y-n/2)/(n/2)/.62; a=np.radians(24); u,v=u*np.cos(a)-v*np.sin(a)*.62,(u*np.sin(a)/.62+v*np.cos(a)); r=np.hypot(u,v)+1e-6; th=np.arctan2(v,u)
f=fbm(n,6,3); g=fbm(n,7,5,.7); arm=.5+.5*np.cos(2*th-6.2*np.log(r+.06)+2.2*(f-.5)); b=(arm**1.6*.95+.12)*np.exp(-2.1*r)*(1.25)*(.45+1.1*g)+1.15*np.exp(-(r/.13)**1.5)
b*=np.clip((1-r)/.25,0,1); b=np.round(np.clip(b,0,1)*22)/22
col=ramp(b,[(0,'#120a3a'),(.12,'#3a2a9a'),(.28,'#5a6af0'),(.42,'#a878f4'),(.58,'#ff9ac8'),(.75,'#ffd49a'),(1,'#fffbe8')])
st=(R.random((n,n))>.985)&(r<.95)&(b>.06); col[st]=np.array([255,250,240])*.95
al=np.clip(b*2.6,0,1); al[st]=1; Image.fromarray(np.dstack([col,al*255]).astype(np.uint8)).save('galaxy.png')
def nebula(nm,seed,st):
    n=420; q=fbm(n,7,seed,.6); w=fbm(n,5,seed+1); y,x=np.mgrid[0:n,0:n]; r=np.hypot((x-n/2)/(n/2),(y-n/2)/(n/2)); d=np.clip((q*.75+w*.5-.52)*1.9,0,1)*np.clip((1-r)/.4,0,1); d=np.round(d*18)/18
    c=ramp(d,st); s=(R.random((n,n))>.9955)&(r<.97); c[s]=ramp(R.random((n,n)),[(0,'#ffe8c8'),(.5,'#ffffff'),(1,'#c8dcff')])[s]; al=np.clip(d*1.35,0,1); al[s]=1
    Image.fromarray(np.dstack([c,al*255]).astype(np.uint8)).save(nm)
nebula('neb_green.png',21,[(0,'#0a0a30'),(.25,'#1c2470'),(.5,'#1f7a88'),(.75,'#6adcae'),(1,'#f0ffe0')])
nebula('neb_violet.png',35,[(0,'#0a0828'),(.25,'#3a1c7a'),(.5,'#8a34a8'),(.75,'#f0709a'),(1,'#ffe0b0')])
print('sky pictures ok')
