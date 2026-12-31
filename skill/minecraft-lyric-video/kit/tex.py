# draws a 16x16-pixel texture set (own drawings) into one sheet
import numpy as np, json
from PIL import Image
R=np.random.default_rng(7); T={}
hx=lambda h:np.array([int(h[i:i+2],16) for i in (1,3,5)],float)
def noise(cols,p=None): return np.array([hx(c) for c in cols])[R.choice(len(cols),(16,16),p=p)]
def blur(a): return (a+np.roll(a,1,0)+np.roll(a,1,1))/3
def put(n,a,al=None):
    im=np.zeros((16,16,4),np.uint8); im[...,:3]=np.clip(a,0,255); im[...,3]=255 if al is None else al*255; T[n]=im
g=noise(['#6fb044','#7cbf4c','#64a33c','#88ca56','#5a9636'],[.3,.27,.2,.13,.1]); put('grass_top',g)
d=noise(['#866043','#79553a','#96704f','#6b4a32','#a07c5c'],[.34,.26,.2,.12,.08]); put('dirt',d)
s=d.copy()
for x in range(16): h=R.integers(2,6); s[:h,x]=g[:h,x]*(.96 if h<4 else .9)
put('grass_side',s)
st=blur(noise(['#7d7d7d','#8a8a8a','#707070','#949494'])); put('stone',st*1.02)
c=noise(['#8c8c8c','#7e7e7e','#9a9a9a']); 
for (x,y,w,h) in ((0,0,6,5),(6,0,6,4),(12,0,4,6),(0,5,4,5),(4,4,7,6),(11,6,5,5),(0,10,7,6),(7,10,5,6),(12,11,4,5)): c[y,x:x+w]*=1.16; c[y+h-1,x:x+w]*=.62; c[y:y+h,x+w-1]*=.68
put('cobble',c); mc=c.copy(); m=R.random((16,16))<.35; mc[m]=noise(['#5f7f3a','#6e9244'])[m]; put('mossy',mc)
def planks(a,b,cl):
    p=np.zeros((16,16,3))
    for r in range(4):
        base=hx(a)*(1+R.uniform(-.05,.05))
        for y in range(4): p[r*4+y]=base*(1+R.uniform(-.06,.06,(16,1))*np.ones(3)); 
        p[r*4+3]=hx(b); j=(3,11,6,14)[r]; p[r*4:r*4+3,j]=hx(b)*1.05
    put(cl,p)
planks('#b8945f','#8a6b3f','oak_planks'); planks('#6b4a2b','#46301b','spruce_planks'); planks('#e8b8b4','#c48c8c','cherry_planks')
def log(cols,nm,rings):
    a=np.zeros((16,16,3)); k=np.array([hx(c) for c in cols])
    for x in range(16): a[:,x]=k[R.integers(len(k))]*(1+R.uniform(-.1,.1,(16,1)))
    for _ in range(9): x,y=R.integers(16),R.integers(12); a[y:y+4,x]*=.72
    put(nm,a); t=np.zeros((16,16,3))
    for y in range(16):
        for x in range(16): r=max(abs(x-7.5),abs(y-7.5)); t[y,x]=hx(rings[int(r)%2])*(1+R.uniform(-.04,.04)) if r<6.6 else a[y,x]
    put(nm+'_top',t)
log(['#6b5232','#5a4428','#7a6040'],'oak_log',['#b8945f','#a07c4a']); log(['#3a2a1a','#46331f','#2e2114'],'spruce_log',['#8a6a40','#705430']); log(['#3a2430','#4a2e3c','#2e1c26'],'cherry_log',['#e0a8a8','#cc9090'])
def leaves(cols,nm,hole=.2): a=noise(cols); al=(R.random((16,16))>hole).astype(int); a[np.roll(al,1,0)==0]*=.8; put(nm,a,al)
leaves(['#4a8a2e','#3c7424','#5c9e3a','#2f6019'],'oak_leaves'); leaves(['#2f5a38','#274c2f','#3a6a44','#1f3f26'],'spruce_leaves',.15); leaves(['#f4a8cc','#f8c4dc','#ee90bc','#ffd8ea','#d8709e'],'cherry_leaves',.17)
sa=blur(noise(['#e0d09c','#d4c48e','#eadcac','#c8b680'])); put('sand',sa*1.04); put('path',np.where((np.arange(16)[:,None,None]%16)<0,0,noise(['#a08050','#94743f','#b09060','#866a3a'])))
br=np.zeros((16,16,3))+hx('#b8a89c')
for r in range(4):
    for k in range(-1,3): x0=k*8+(4 if r%2 else 0); q=hx(R.choice(['#9a5140','#a85c48','#8c4838'])); br[r*4:r*4+3,max(0,x0):max(0,x0+7)]=q*(1+R.uniform(-.05,.05))
put('bricks',br); sb=noise(['#7c7c7c','#747474','#858585'])
for r in range(2):
    sb[r*8]*=1.2; sb[r*8+7]*=.6
    for x in ((7,15) if r else (3,11)): sb[r*8:r*8+8,x]*=.66
put('stone_bricks',sb)
w=blur(noise(['#eaecec','#e0e2e4','#f4f6f6'])); put('white',w); put('plaster',blur(noise(['#e8dcc4','#e0d2b8','#f0e6d0']))); put('red_wool',blur(noise(['#a82a2c','#b43234','#982426']))); put('snow',blur(noise(['#f4fafc','#eaf4fa','#ffffff'])))
gl=np.zeros((16,16,3))+hx('#c8e8f4'); ga=np.zeros((16,16),int); ga[[0,-1]]=1; ga[:,[0,-1]]=1
for i in range(3,7): ga[i,9-i+2]=1; ga[i+1,9-i+3]=1
put('glass',gl,ga); wl=np.zeros((16,16,3))+hx('#ffcf70'); wl*=(1+R.uniform(-.08,.08,(16,16,1))); wl[[0,-1]]=hx('#6b4a2b'); wl[:,[0,-1]]=hx('#6b4a2b'); wl[7:9]=hx('#6b4a2b'); wl[:,7:9]=hx('#6b4a2b'); put('window_lit',wl)
gs=noise(['#e8b04a','#ffd87a','#c88a34','#fff0b0']); put('glowstone',gs)
la=np.zeros((16,16,3))+hx('#15120e'); la[3:13,3:13]=hx('#ff9a30'); la[5:11,5:11]=hx('#ffd884'); la[:,7:9]*=.9; put('lantern',la)
dr=np.zeros((16,16,3))+hx('#7a5630'); dr*=(1+R.uniform(-.06,.06,(16,16,1))); 
for a,b in ((1,7),(9,15)): dr[a,2:14]*=.6; dr[b-1,2:14]*=.6; dr[a:b,2]*=.6; dr[a:b,13]*=.6
dt=dr.copy(); dt[2:7,3:13]=hx('#b8dcec'); dt[2:7,7:9]=hx('#7a5630'); put('door_top',dt); dr[2,12]=hx('#d8d8d8'); put('door_bottom',dr)
def plant(nm,f):
    a=np.zeros((16,16,3)); al=np.zeros((16,16),int)
    def p(x,y,c): 
        if 0<=x<16 and 0<=y<16: a[y,x]=hx(c); al[y,x]=1
    f(p); put(nm,a,al)
def tall(p):
    for _ in range(15):
        x=R.integers(1,15); h=R.integers(5,14); l=R.integers(-1,2)
        for k in range(h): p(x+(l if k>h*.6 else 0),15-k,R.choice(['#6fb044','#7cbf4c','#5a9636','#8ed05c']))
def flower(c1,c2):
    def f(p):
        for k in range(8): p(7,15-k,'#4a8a2e'); 
        p(6,12,'#4a8a2e'); p(8,11,'#5c9e3a'); p(5,11,'#4a8a2e'); p(9,10,'#5c9e3a')
        for x in range(5,10):
            for y in range(4,8):
                if not((x in(5,9)) and y in(4,7)): p(x,y,c1)
        p(7,5,c2); p(7,6,c2); p(6,4,c2)
    return f
plant('tall_grass',tall); plant('poppy',flower('#d82a22','#7a1410')); plant('tulip',flower('#f4a0c4','#fff0f6')); plant('dandelion',flower('#ffd83a','#f0a818')); plant('cornflower',flower('#5a86ec','#2f58c0'))

# ---- extra blocks for this film ----
def smooth(cols,k=1): return blur(noise(cols))*k
put('quartz',smooth(['#f2eee8','#ebe6de','#f8f5f0'])); q=smooth(['#f2eee8','#ebe6de','#f8f5f0']); q[:,[2,3,7,8,12,13]]*=.88; put('pillar',q)
go=noise(['#f8d048','#ffe070','#eab830','#ffea98'],[.4,.3,.2,.1]); go[0]*=1.12; go[:,0]*=1.12; go[15]*=.74; go[:,15]*=.74; put('gold',go)
ic=blur(noise(['#8fc4f4','#a4d2fa','#7ab4ec'])); 
for k in (3,4,9,10): 
    for x in range(16): ic[(x+k*3)%16,x]*=1.12 if k%2 else .92
put('ice',ic); put('packed_snow',smooth(['#eef6fc','#e2eef8','#fbfeff']))
for n,cs in {'pink_wool':['#f08ab4','#e87aa8','#f49cc0'],'dark_wool':['#1c1822','#231e2a','#17131c'],'navy_wool':['#1e2850','#243060','#182044'],'blue_wool':['#3a6ad0','#4478dc','#325ec0'],'yellow_wool':['#f4c030','#ffcc44','#e8b024'],'green_wool':['#4a8a34','#56983e','#40792c'],'orange_wool':['#f08028','#f88e38','#e4721c'],'purple_wool':['#8040b0','#8e4cc0','#7236a0'],'teal_wool':['#1c8c90','#249a9e','#167c80'],'terracotta':['#a86044','#b46a4c','#9c563c'],'mist':['#cfd8ec','#c4cfe6','#dbe3f4']}.items(): put(n,smooth(cs))
aw=np.zeros((16,16,3)); 
for x in range(16): aw[:,x]=hx('#c83238') if (x//4)%2 else hx('#f4efe6')
put('awning',aw*(1+R.uniform(-.04,.04,(16,16,1)))); a2=np.zeros((16,16,3))
for x in range(16): a2[:,x]=hx('#1c8c90') if (x//4)%2 else hx('#f4efe6')
put('awning2',a2*(1+R.uniform(-.04,.04,(16,16,1)))); a3=np.zeros((16,16,3))
for x in range(16): a3[:,x]=hx('#f0a828') if (x//4)%2 else hx('#7a2048')
put('awning3',a3*(1+R.uniform(-.04,.04,(16,16,1))))
me=smooth(['#5a9a34','#68a83e','#4e8a2c']); me[:,[1,5,9,13]]*=.72; put('melon',me); pu=smooth(['#e8861c','#f4962c','#d87814']); pu[:,[0,4,8,12]]*=.78; put('pumpkin',pu)
ba=np.zeros((16,16,3))+hx('#8a6236'); ba*=(1+R.uniform(-.08,.08,(16,16,1))); ba[:,::4]*=.7; ba[[3,12]]=hx('#4c4c50'); put('barrel',ba)
ml=noise(['#ffcf6a','#ffe19a','#ffbf4c','#fff2c8']); ml[[0,15]]*=.7; ml[:,[0,15]]*=.7; put('lampbox',ml); pl=noise(['#ff7aa8','#ff96ba','#ff6496']); pl[[0,15]]*=.7; pl[:,[0,15]]*=.7; put('lampbox_pink',pl)
bl=noise(['#8ad8ff','#b0e6ff','#6cc8fa','#dcf6ff']); bl[[0,15]]*=.75; bl[:,[0,15]]*=.75; put('starblock',bl)
hayb=noise(['#d8b040','#c8a034','#e8c454']); hayb[:,[3,12]]=hx('#a03c28'); put('hay',hayb)
cw=smooth(['#ffffff','#f6f8fc','#eef2fa']); put('cloudblock',cw)
def lily(p):
    for x in range(1,15):
        for y in range(1,15):
            if (x-7.5)**2+(y-7.5)**2<44 and not(x>7 and abs(y-7.5)<(x-7)*.45): p(x,y,['#2f8a34','#3a9a3e','#277a2c'][(x*3+y)%3])
plant('lily',lily)
def rail(p):
    for x in range(16):
        for y in (3,4,9,10): p(x,y,'#4a3420' if y%2 else '#5c4228')
    for y in range(16):
        for x in (6,7,8,9): p(x,y,'#3c2a18' if x in(6,9) else '#6b4c2e')
plant('rail',rail)

# ---- wheat, mustard, lavender, autumn and palm leaves, wet street, mud wall, leaf litter ----
def stalks(cols,tip,n=13,lo=9,hi=15,th=5):
    def f(p):
        for _ in range(n):
            x=R.integers(1,15); h=R.integers(lo,hi); l=R.integers(-1,2)
            for k in range(h): p(x+(l if k>h*.65 else 0),15-k,R.choice(tip) if k>h-th else R.choice(cols))
    return f
plant('wheat',stalks(['#d8a83c','#c8962e','#e4b850'],['#f4cc62','#ffdc80','#e8b848'])); plant('mustard',stalks(['#5a9636','#6fb044','#4a8a2e'],['#ffd824','#ffe45a','#f4c410'],12,9,15,5)); plant('lavender',stalks(['#5f9a50','#4f8a44'],['#a484ec','#b89cf8','#8c68d8'],11,8,14,6)); plant('daisy',flower('#ffffff','#ffc830'))
leaves(['#e8702a','#d8501e','#f08a34','#c23c1c','#f4a648'],'maple_leaves',.15); leaves(['#f4bc34','#e8a424','#ffd05a','#d88c1c','#f0c850'],'gold_leaves',.15); leaves(['#4cb040','#5cc44c','#3c9a34','#78d45c'],'palm_leaves',.08)
ws=T['stone_bricks'][...,:3].astype(float)*hx('#5c6684')/118; put('wetstone',ws); put('mud',blur(noise(['#c89a68','#bc8e5c','#d4a876','#b48452']))); put('litter',noise(['#c8702c','#a8542a','#e09038','#8a6a34','#7c8a3c','#d8a03c'],[.22,.18,.18,.18,.14,.10])); put('canvas',blur(noise(['#f4e4c4','#ecd8b2','#fbeed4'])))
gs2=noise(['#8fbf4a','#a0cc58','#7fb040']); put('meadow',gs2)

# ---- third set: home, end of time, ruins, city, castle, planets ----
def boards(c,d,n=4):
    p=np.zeros((16,16,3))+hx(c); p*=(1+R.uniform(-.025,.025,(16,16,1)))
    for y in range(n-1,16,n): p[y]=hx(d)
    return p
put('siding',boards('#f2efe6','#c9c4b8')); put('shingle',boards('#56687e','#3b4a5c')); put('metal',boards('#8e969e','#6c747c',8)); put('asphalt',blur(noise(['#3c3e46','#44464e','#35373e']))); rl=blur(noise(['#3c3e46','#44464e','#35373e'])); rl[:,6:10]=hx('#f0d070'); put('roadline',rl); put('pave',smooth(['#9a9aa0','#a6a6ac','#8e8e94']))
def windows(wall,glass,lit,p=.35,seed=0):
    a=np.zeros((16,16,3))+hx(wall); a*=(1+R.uniform(-.05,.05,(16,16,1)))
    for r in (1,9):
        for c in (1,9): a[r:r+6,c:c+6]=hx(lit) if R.random()<p else hx(glass); a[r:r+6,c+5]*=.8
    return a
put('tower1',windows('#5a6070','#22304a','#ffd88a',.15)); put('tower1lit',windows('#5a6070','#ffcf7a','#ffe6a8',.5)); put('tower2',windows('#8a6a58','#2a2c3a','#ffd88a',.15)); put('tower2lit',windows('#8a6a58','#ffc870','#ffe6a8',.5)); put('tower3',windows('#a8a294','#3a4a60','#ffd88a',.1))
gt=np.zeros((16,16,3))+hx('#3a78a8'); gt*=(1+R.uniform(-.08,.08,(16,16,1))); gt[[0,8]]=hx('#c8d4dc'); gt[:,[0,8]]*=1.25; put('glasswall',gt)
ob=blur(noise(['#241a3c','#2c2048','#1c1430','#342658'])); put('obsid',ob); og=ob.copy(); og[[0,15]]=hx('#d8a840'); og[:,[0,15]]=hx('#d8a840'); put('goldtile',og)
yg=noise(['#1f6a48','#2c8a5c','#18543a']); 
for x in (2,6,7,11,14): yg[:,x]=hx('#7affb0')*(.8+.2*R.random((16,1)))
put('ygg',yg); leaves(['#5affa0','#9affc4','#2ed47c','#d0ffe4'],'time_leaves',.2); put('heartglow',noise(['#ffb824','#ff9e14','#ffcc48','#f08a10']))
put('ocean',smooth(['#2468c8','#2c74d4','#1e5cb8'])); put('land',smooth(['#4c9a3c','#5aa848','#408a32'])); put('ocean2',smooth(['#6a1c3c','#782244','#5c1834'])); put('land2',smooth(['#d8703c','#e48248','#c86030']))
mg=noise(['#ff7a1c','#ffb03a','#e84a10','#ffe07a','#8a2408'],[.3,.25,.2,.15,.1]); put('magma',mg); put('lavacore',noise(['#e8500c','#ff7a14','#a82c06','#ffa830','#3a0c06'],[.32,.24,.2,.1,.14])); put('dkcarpet',noise(['#0f3a28','#124430','#0c3022']))
se=boards('#8a3aa0','#5e2470',8); se[:,[0,15]]*=.7; put('sentinel',se); sd=boards('#4a3a6c','#322650',8); put('sentdark',sd); put('eyeglow',noise(['#fff09a','#ffe04a','#ffffff'])); put('redlamp',noise(['#ff4a3a','#ff6a50','#ff2a20'])); put('greenlamp',noise(['#5aff9a','#9affc0','#2ee87a']))
ds=T['stone_bricks'][...,:3].astype(float)*hx('#4a5e58')/118; put('doomstone',ds); put('taxi',smooth(['#f8c018','#ffcc28','#f0b410'])); put('chrome',smooth(['#c8d0d8','#dce4ea','#b4bcc4'])); put('leather',smooth(['#3a2418','#442c1e','#301c12']))

# ---- second look: bevelled gradient letters, calm facades, polished floors ----
def mix(a,b,u): return hx(a)+(hx(b)-hx(a))*u
def bevel(col,k=.16):
    a=np.zeros((16,16,3))+col; a[:2]*=1+k; a[:,:2]*=1+k*.6; a[-2:]*=1-k*1.3; a[:,-2:]*=1-k; return a
for nm,(lo,hi) in {'gold':('#f0861c','#ffe88a'),'fire':('#d8281c','#ffc04a'),'ruby':('#c01438','#ff8a9a'),'ice':('#4a9cf0','#f4fbff'),'rose':('#ff7aa0','#fff4f0'),'mint':('#18b070','#d8ffe8'),'violet':('#8a5cf0','#fbf0ff')}.items():
    for q in range(7): put('gd_%s%d'%(nm,q),bevel(mix(lo,hi,q/6)))
put('ygg',blur(noise(['#6a4834','#5c3e2e','#775440','#523628']))); put('yggvein',bevel(hx('#ffc24a'),.1)); leaves(['#ffc650','#ffdc84','#f2ac3a','#ffeab4'],'time_leaves',.12)
put('marble',bevel(hx('#d9d6ea'),.05)+R.uniform(-4,4,(16,16,1))); put('marbleb',bevel(hx('#8f97c8'),.06)+R.uniform(-4,4,(16,16,1))); put('hrt',bevel(hx('#ff3a56'),.12)); put('hrtd',bevel(hx('#b8143a'),.12)); put('hrth',bevel(hx('#ffe4ea'),.04))
put('meadow',blur(noise(['#58a657','#63b260','#4f9a50','#6dbb66'])))
def win(frame,g0,g1,lit=False):
    a=np.zeros((16,16,3))+hx(frame)
    for y in range(2,15): a[y,2:14]=mix(g1,g0,(y-2)/12)
    a[2:15,7:9]=hx(frame)*.86; a[8,2:14]=hx(frame)*.86; a[14:]=hx(frame)*1.12
    if not lit:
        for k in range(4): a[5+k,5-k+1]=a[5+k,5-k+1]*1.35
    return a
for q,(p,l) in {'A':('#5d6a92','#6f7dA8'),'B':('#a0604c','#b87860'),'C':('#cdb994','#e0d0ae'),'D':('#4f8ea6','#7ab8c8'),'R':('#7a3040','#94404c')}.items():
    put('pier'+q,blur(noise([p,l.lower(),p]))); put('win'+q,win(p,'#1e2a4c','#4a68a0' if q!='R' else '#7a3a5c')); put('winlit'+q,win(p,'#ffb050','#ffe6a4',True))
wr=blur(noise(['#30344a','#363a52','#2b2f44'])); put('wetroad',wr); wl=wr.copy(); wl[:,5:11]=hx('#ffd060'); put('wetline',wl)
ds=T['stone_bricks'][...,:3].astype(float)*hx('#66748e')/118; put('doomstone',ds); put('slatefloor',bevel(hx('#3a465c'),.10)); put('gwin',bevel(hx('#6affa4'),.18)); put('dkcarpet',blur(noise(['#145038','#195a40','#104630'])))

# ---- set for Just The Two Of Us ----
for q,c in enumerate(('#ff5a6a','#ff9a3c','#ffdc4a','#5fd86a','#4ac0f4','#5a7af0','#b070f0')): put('rb%d'%q,bevel(hx(c),.05))
def facet(a,b,c):
    p=np.zeros((16,16,3))
    for y in range(16):
        for x in range(16): p[y,x]=hx(a) if x+y<13 else hx(b) if x+y<21 else hx(c)
    p[:1]*=1.1; p[:,:1]*=1.1; return p
put('cryb',facet('#d8f6ff','#8fd4ff','#5fa8f4')); put('cryv',facet('#f0dcff','#c49cff','#946cf0')); put('cryt',facet('#d0fff4','#74e8d8','#3cb4c4')); put('shine',np.zeros((16,16,3))+hx('#f8ffff'))
put('vinyl',np.zeros((16,16,3))+hx('#17171f')); put('vinylb',np.zeros((16,16,3))+hx('#2a2a38')); put('label',smooth(['#e03a3c','#e64446','#d83234'])); put('labelg',smooth(['#ffc84a','#ffd05c','#f6bc3c']))
put('dial',smooth(['#fff2d0','#fff5da','#fcecc4'])); put('carred',smooth(['#d8242c','#de2c34','#d01e28'])); put('ivory',smooth(['#fff4e4','#fbeeda','#fff8ec'])); put('mirror',bevel(hx('#c8d4f0'),.35)); put('mirrorb',bevel(hx('#f8fbff'),.2))
put('pasgrass',blur(noise(['#86e2ae','#94eaba','#78d8a2','#a4f0c6']))); put('pascloud',smooth(['#ffe6f4','#ffdff0','#ffeef8'])); put('plaza',bevel(hx('#e8d8bc'),.06)); put('plazab',bevel(hx('#c89a78'),.07)); put('plazac',bevel(hx('#f8eed8'),.05)); put('crystone',blur(noise(['#5a6496','#646ea2','#525c8c']))); put('crymoss',blur(noise(['#3f8f94','#4a9da0','#378488','#58aaa8']))); put('sunny',blur(noise(['#74c04a','#80cc54','#6ab442','#8cd65e'])))
sf=np.zeros((16,16,3)); al=np.zeros((16,16)); 
for y in range(16):
    for x in range(16):
        d=math.hypot(x-7.5,y-4.5) if (math:=__import__('math')) else 0
        if d<4.6: sf[y,x]=hx('#5a3418' if d<2 else '#ffc820' if (x+y)%2 else '#ffb010'); al[y,x]=1
        elif y>8 and x in(7,8): sf[y,x]=hx('#3f8f34'); al[y,x]=1
        elif y in(11,12) and 4<=x<=11: sf[y,x]=hx('#58a844'); al[y,x]=1
put('sunflower',sf,al)

# ---- set for Chaar Kadam ----
for k,c in {'dune':('#f4b26a','#f8bc78','#eea65e'),'duneb':('#fcd498','#ffdca6','#f6ca8a'),'mesa1':('#c8502c','#d25a34','#be4826'),'mesa2':('#ee8a4a','#f49656','#e67e40'),'mesa3':('#fbd08a','#ffd898','#f4c67e'),'dustroad':('#c98a5c','#d29466','#be8052'),
 'shgrass':('#2f9a58','#38a662','#288c4e'),'dkbark':('#3a2c58','#443466','#30244a'),'dkgrass':('#26486a','#2c5276','#203e5e'),'dkpath':('#5a4a8a','#645496','#50427c'),'shadow':('#120e22','#161228','#0e0a1c'),
 'mari':('#ffa01e','#ffb03a','#ff9010'),'marid':('#f0581c','#fa6a2a','#e24a12'),'moonb':('#fff0cc','#fff5d8','#fae6bc'),'moond':('#e6cfa4','#ecd8b0','#dcc498'),'sadcl':('#6f86ba','#788fc2','#667db0'),'sadcd':('#4e6296','#576ca0','#465a8c'),
 'joycl':('#fff2fa','#fffafd','#ffe8f4'),'blgrass':('#2f7c86','#378892','#286e78'),'curt':('#c61c32','#d0243a','#ba162a'),'curtd':('#8e1024','#98162a','#840c1e'),'pigp':('#ff9ab4','#ffa6be','#f88ea8'),'pigd':('#ee6a8c','#f47898','#e45e80'),
 'wool':('#fbf6ec','#ffffff','#f0e8da'),'sheepf':('#e2bc98','#e8c6a4','#d8b08a'),'cowb':('#6a3c24','#74462c','#60341c'),'mossst':('#6a7fb0','#7488ba','#6074a4')}.items(): put(k,smooth(list(c)))
for k,c in {'blpave':'#4a6690','blpaveb':'#5c7aa6','sunf':'#ffcf30','sunh':'#ffe87a','sunc':'#ff8a34','mushc':'#58f4e4','mushp':'#c884ff','tear':'#5cc8ff','stagew':'#b87038','stagewb':'#c88048','cactus':'#3f9c58','cactusb':'#58b86c','steps':'#8a7ce0'}.items(): put(k,bevel(hx(c),.07))
leaves(['#7fd848','#9ae860','#68c43a','#b4f47c'],'lime_leaves',.12); leaves(['#2c2a5c','#38346e','#24224e','#484088'],'dark_leaves',.14)

# ---- carved and painted blocks for detailed sets ----
def pat(bg,rows,cm,var=3):
    p=np.zeros((16,16,3))+hx(bg)
    for y,row in enumerate(rows):
        for x,ch in enumerate(row):
            if ch in cm: p[y,x]=hx(cm[ch])
    return p+R.uniform(-var,var,(16,16,1))
def tilev(q): return [r+r[::-1] for r in q]+[r+r[::-1] for r in q[::-1]]      # an 8x8 corner mirrored to a full tile
CARV=tilev(['........','.aaaaaaa','.a......','.a..bb..','.a.bccb.','.a.bcab.','.a..bb.a','.a....ab'])
LAT=tilev(['aaaaaaaa','a..aa..a','a...a.aa','aa....aa','aaa....a','a.a....a','a..aa...','aaaa....'])
TIL=tilev(['aaaaaaaa','a..b...b','a.bbb.bc','abbcbbcc','..bbbccd','...bccdd','.bbccdde','.bccddee'])
FLO=tilev(['........','..a.....','.aba....','..a..c..','....ccc.','..cccddc','...cddde','....cdee'])
for nm,bg,cm in (('sandst','#e8b470',{}),('pinkst','#e08a78',{}),('ruinst','#5c607e',{}),('mhl','#f4eef8',{})):
    p=pat(bg,[],{},4); p[7]*=.86; p[15]*=.80; p[:7,7]*=.88; p[8:15,2]*=.88; p[0]*=1.06; p[8]*=1.06; put(nm,p)
for nm,bg,cm in (('sandcarv','#dca05c',{'a':'#f8d49a','b':'#b87838','c':'#ffe4b0'}),('pinkcarv','#d07060',{'a':'#ffd0b8','b':'#a84848','c':'#fff0e0'}),('ruincarv','#4c4f6c',{'a':'#868cb4','b':'#2c2a48','c':'#6ae0e0'}),('mhcarv','#e6def4',{'a':'#ffffff','b':'#b8a4e0','c':'#ffd86a'}),('giltcarv','#d8942c',{'a':'#ffe08a','b':'#9a5a14','c':'#fff4c0'})): put(nm,pat(bg,CARV,cm))
for nm,fr,ho in (('sandjali','#f0c484','#6a3a1c'),('sandjalil','#e8b06a','#ffb03c'),('mhjali','#ffffff','#8a78c8'),('mhjalil','#f4eaff','#ffc860'),('ruinjali','#4a4488','#0e0a24'),('ruinjalil','#3a3474','#50f0e0'),('giltjali','#ffd870','#5a1c2c')): put(nm,pat(ho,LAT,{'a':fr}))
for nm,c in (('tilblue',('#f8f4e8','#2a6ad0','#5ab4e8','#ffd24a','#e8483c')),('tilrose',('#fff0e8','#d8486a','#ff9ab0','#ffd86a','#2a9a8a')),('tilsand',('#c87848','#f0c080','#e09a58','#2a9a94','#ffe0a0')),('tilnight',('#33365c','#7a6ac0','#46507e','#7ae0e0','#ffb870'))): put(nm,pat(c[2],TIL,dict(zip('abcde',(c[0],c[1],c[2],c[3],c[4])))))
put('inlay',pat('#fbf6ff',FLO,{'a':'#e83a6a','b':'#ffd24a','c':'#2a9a6a','d':'#ff7aa8','e':'#ffd24a'}))
for nm,c in (('wteal','#2f9c98'),('wmust','#e8ac3a'),('wrose','#d8607a'),('wblue','#4a78cc'),('wcream','#f0dcb4'),('wviol','#8462c0')):
    p=blur(noise([c,c,shade_(c,1.06) if 'shade_' in globals() else c])); p[15]*=.85; p[:,0]*=.93; p[3:5,9:12]*=1.12; p[10:13,2:4]*=.88; put(nm,p)
for nm,c in (('shutg','#1e7a5a'),('shutb','#2a4a9a'),('shutr','#a83a30')):
    p=np.zeros((16,16,3))+hx(c)
    for y in range(1,15,2): p[y,2:14]*=.70; p[y+1 if y<14 else y,2:14]*=1.18
    p[:,7:9]*=1.25; put(nm,p)
p=np.zeros((16,16,3))+hx('#ffbf5a'); p[:,7:9]=hx('#8a4a20'); p[7:9]=hx('#8a4a20'); p[0]=p[15]=hx('#6a3414'); p[:,0]=p[:,15]=hx('#6a3414'); p[2:6,2:6]=hx('#ffe9a8'); p[10:14,10:14]=hx('#ff9a3c'); put('warmwin',p)
p=np.zeros((16,16,3))+hx('#38568a'); p[:,7:9]=hx('#c89858'); p[7:9]=hx('#c89858'); p[0]=p[15]=hx('#a87840'); p[:,0]=p[:,15]=hx('#a87840'); p[2:5,3:5]=hx('#8ab8e8'); put('daywin',p)
p=np.zeros((16,16,3))+hx('#1a7a90'); p[:,0]=p[:,15]=hx('#e8b04a'); p[:,7:9]=hx('#0e5a6c'); 
for y in (3,8,13):
    for x in (3,4,11,12): p[y,x]=hx('#ffd870'); p[y-1,x]=hx('#48b0c0')
put('bluedoor',p); put('gilt',bevel(hx('#ffc23a'),.14)); put('tealdome',bevel(hx('#1f9a9a'),.09)); put('rosedome',bevel(hx('#e8688a'),.09)); put('whitedome',bevel(hx('#fff6ff'),.07)); put('darkdome',bevel(hx('#4a3c8c'),.10)); put('lapis',bevel(hx('#2a48b8'),.09))
p=noise(['#4a5a86','#546698','#425078']); 
for (y0,y1,x0,x1) in ((0,5,0,6),(0,5,7,15),(6,10,0,3),(6,10,4,11),(6,10,12,15),(11,15,0,7),(11,15,8,15)): p[y0:y1,x0:x1]=blur(noise(['#5c70a8','#6880ba','#546698']))[y0:y1,x0:x1]; p[y0,x0:x1]*=1.18
put('cobwet',p)
for k,c in {'blos1':('#ff9ec4','#ffaacc','#ff92bc'),'blos2':('#ffc4dc','#ffd0e4','#ffb8d4'),'blos3':('#f06a9e','#f87aaa','#e65c92'),'blos4':('#fff0f6','#ffffff','#ffe6f0'),'wist1':('#a884f0','#b492f8','#9c78e8'),'wist2':('#d0b8ff','#dcc8ff','#c6acfa'),'hedge':('#2f9a50','#38a85a','#288c48'),'lawn':('#5cc85a','#68d264','#52bc52'),'lawnb':('#48b45a','#52be62','#40a850'),'puffa':('#fff6fb','#ffffff','#ffeef6'),'puffb':('#ffd8ea','#ffe0ee','#ffd0e4'),'puffc':('#d8b8f4','#e0c2f8','#ceaef0'),'nuffa':('#c8c0ff','#d2caff','#beb6fa'),'nuffb':('#9a8ae6','#a494ee','#9080de'),'nuffc':('#6a58c0','#7462ca','#604eb6'),
 'whale':('#28389a','#3042a8','#22308c'),'whaleb':('#8ad0f4','#98daf8','#7ec6ee'),'whalew':('#e0f6ff','#f0fcff','#d4f0ff'),'camel':('#d8a05a','#e0aa66','#ce9650'),'cameld':('#b47c3c','#be8646','#aa7234'),'peab':('#1a5ad0','#2468dc','#1450c0'),'peag':('#1aa07a','#24ae86','#14926e'),'horn':('#ffc040','#ffca54','#f8b430'),'hornr':('#e0305a','#ea3e66','#d4264e'),'mahog':('#7a2e1c','#863824','#6e2616'),'drum':('#c8283c','#d23246','#bc2034'),'skin_':('#fff4e0','#fffaec','#fcecd4')}.items(): put(k,smooth(list(c)))


# ---- set for Rabba ----
for nm,bg,cm in (('icest','#a8e4ee',{}),('nightst','#2c3a78',{}),('burgst','#8a2038',{}),('whst','#fbfaf4',{}),('timst','#f2dcb0',{})):
    p=pat(bg,[],{},4); p[7]*=.88; p[15]*=.84; p[:7,7]*=.91; p[8:15,2]*=.91; p[0]*=1.05; p[8]*=1.05; put(nm,p)
for nm,bg,cm in (('icecarv','#c4f0f6',{'a':'#ffffff','b':'#58b8d0','c':'#ff9a8a'}),('nightcarv','#34448c',{'a':'#e8a890','b':'#1a2454','c':'#7ff0e0'}),('burgcarv','#a02a40',{'a':'#ffd070','b':'#5a1024','c':'#ffe8a8'}),('whcarv','#ffffff',{'a':'#3a8ad8','b':'#c8e4fa','c':'#ff7a6a'}),('rosecarv','#dc9484',{'a':'#ffd8c4','b':'#a85a54','c':'#fff0e4'}),('brasscarv','#c88a34',{'a':'#ffd884','b':'#80501a','c':'#fff0c0'})): put(nm,pat(bg,CARV,cm))
for nm,fr,ho in (('icejali','#ffffff','#6ac8dc'),('icejalil','#ffffff','#ffb8a0'),('nightjali','#e8a890','#1a2454'),('nightjalil','#e8a890','#7ff0e0'),('burgjali','#ffcf70','#4a0c1c'),('burgjalil','#ffcf70','#ff9a3c'),('whjali','#ffffff','#5aa8e8'),('whjalil','#ffffff','#ffe08a')): put(nm,pat(ho,LAT,{'a':fr}))
for nm,c in (('tilice',('#ffffff','#48b0cc','#b8ecf4','#ff8a7a','#e8fcff')),('tilburg',('#ffd070','#6a1428','#982840','#ff9a4a','#fff0c0')),('tilstar',('#e8a890','#1c2860','#34448c','#7ff0e0','#ffe0a0')),('tilsea',('#ffffff','#2a7ad0','#e8f4fc','#ffd24a','#ff7a6a')),('tilcor',('#ffffff','#f0705c','#ffd8c8','#ffe08a','#3a8ad8'))): put(nm,pat(c[2],TIL,dict(zip('abcde',c))))
for k,c in {'waxa':('#fff2d0','#fff6dc','#fbeac0'),'waxb':('#ffd88a','#ffe09c','#f8cc78'),'waxr':('#b8304a','#c43a54','#aa2842'),'waxhot':('#ff9a2c','#ffb040','#f88418'),'waxglow':('#ffe08a','#ffeaa8','#ffd46c'),'wick':('#4a2c20','#54342a','#402418'),'beam':('#6a3c24','#744630','#5e341e'),'snowr':('#f4f8ff','#ffffff','#e8f0fc'),'rock':('#5a6c94','#64769e','#50628a'),'rockb':('#7486b0','#7e90ba','#687aa4'),
 'peng':('#24304e','#2a3856','#1e2844'),'pengw':('#fbfbff','#ffffff','#f2f4fc'),'beak':('#ff9a2c','#ffa63c','#f48c20'),'rosegold':('#f0a890','#f8b49c','#e69c84'),'teald':('#12707c','#187c88','#0e6470'),'tealg':('#38d8cc','#48e4d8','#2ccabe'),'eyew':('#eafcfa','#f4ffff','#dcf4f2'),'coralb':('#ff7a6a','#ff8878','#f46c5c'),'lemonb':('#ffdc5a','#ffe46c','#f8d048'),'skyb':('#5ab4f4','#6cc0fa','#4ca6ea'),'sailw':('#fffaf0','#ffffff','#f6eee0'),'bougp':('#ff5a9c','#ff6eac','#f04a8c'),'bougl':('#ff96c4','#ffa8d0','#f884b6'),'olive':('#5aa87c','#66b488','#4e9a70'),'seaa':('#2a9ad8','#34a6e2','#228ecc'),'seab':('#48b8e8','#56c4f0','#3cacdc'),'bask':('#c08a4a','#ca9656','#b47e40'),'baskd':('#94622e','#9e6c38','#8a5826'),'pineb':('#2e7a78','#368684','#266e6c'),'pinew':('#d8f4f8','#e8fcff','#c8e8f0')}.items(): put(k,smooth(list(c)))
put('cryc',facet('#ffd8d0','#ff9484','#f4604e')); put('crym',facet('#e4fff4','#8af0cc','#48ccac')); put('lakeice',facet('#4a7ac8','#4272be','#3a68b2')); put('icefl',bevel(hx('#d4f6fa'),.06)); put('iceflb',bevel(hx('#8ed8e6'),.06)); put('burgfl',bevel(hx('#7a1c34'),.08)); put('burgflb',bevel(hx('#e8b04c'),.08)); put('nightfl',bevel(hx('#243068'),.08)); put('whpave',bevel(hx('#f4eee0'),.05)); put('whpaveb',bevel(hx('#c8dcec'),.05)); put('bluedome',bevel(hx('#2a7ad8'),.08)); put('cordome',bevel(hx('#f0705c'),.08)); put('brass',bevel(hx('#e8b048'),.12)); put('timwin',T['warmwin'][...,:3].astype(float))
p=np.zeros((16,16,3))+hx('#f4e2bc'); p[0:2]=p[14:16]=hx('#6a3c24'); p[:,0:2]=p[:,14:16]=hx('#6a3c24')
for i in range(2,14): p[i,i]=p[i,min(15,i+1)]=hx('#7a4a2e')
put('timx',p)

# ---- set for Farak Taare ----
DAM=tilev(['..aa..b.','.a..a...','a.bb.a..','a.bb.a.b','.a..a...','..aa..b.','b.....aa','..b..a..'])
p=np.zeros((16,16,3))+hx('#fff0cc'); p[3::3,2:13]=hx('#d8c49c'); p[12,8:13]=hx('#fff0cc'); p[0]=p[15]=hx('#f0dcae'); put('paper',p)
p=np.zeros((16,16,3))+hx('#f2d8a4'); p[2::3,3:14]=hx('#b89468'); p[0:2,0:3]=hx('#c89a5c'); p[15]=hx('#d8b880'); put('paperb',p)
put('inkb',noise(['#2a2348','#302850','#241e40'])); put('inkr',noise(['#d8203c','#e42c46','#c81a34'])); put('inkg',noise(['#ffb81c','#ffc638','#f8aa10']))
planks('#8a5230','#5a321c','waln'); planks('#6a3c26','#40221a','walnd')
for nm,bg,m in (('walnc','#9a5c34',{'a':'#e0a050','b':'#5a301c','c':'#ffd890'}),('damask','#2c6a70',{'a':'#3f8488','b':'#d8b070'}),('damaskd','#22525c',{'a':'#2f6870','b':'#a88858'}),('court','#4a3a6c',{}),('courtb','#c87a4a',{}),('quay','#b89c90',{}),('quayb','#94808c',{})):
    q=pat(bg,CARV if nm=='walnc' and 'CARV' in globals() else DAM if nm.startswith('dam') else [],m,4)
    if nm.startswith(('court','quay')): q[7]*=.84; q[15]*=.78; q[:7,7]*=.86; q[8:15,3]*=.86; q[0]*=1.07; q[8]*=1.07
    put(nm,q)
p=pat('#8fb4ae',DAM,{'a':'#a4c8c0','b':'#c8d8c0'},4); p[0]=p[15]=hx('#d8e4d4'); put('pale',p)
def parq(a,b,nm):
    p=np.zeros((16,16,3))
    for y in range(16):
        for x in range(16): k=((x//8+y//8)%2); i=(y if k else x)%8; p[y,x]=hx(a if (i//2)%2 else b)*(1+R.uniform(-.05,.05))*(.72 if i in(7,) else 1)
    put(nm,p)
parq('#7a4a2c','#8c5836','parq'); parq('#c08850','#d09a5e','parqb')
p=np.zeros((16,16,3))
for r in range(4):
    for x in range(16): j=(x+(r%2)*4)%8; p[r*4:r*4+4,x]=hx('#c05a3c')*(1+R.uniform(-.08,.08)) if j else hx('#e8c8a0')*.8
    p[r*4+3]=hx('#e8c8a0')*.8
put('brickh',p); put('crackb',noise(['#ffd070','#ffe08a','#ffc050']))
for nm,c,k in (('hcream','#fff0d4',.05),('hpink','#ffb8a4',.05),('hmint','#a8e0c8',.05),('hsky','#a8d0f4',.05),('hlem','#ffe08a',.05)):
    p=blur(noise([c,c,c]))*(1+R.uniform(-k,k,(16,16,1))); p[15]*=.9; put(nm,p)
def scal(c,nm):
    p=np.zeros((16,16,3))+hx(c)
    for r in range(4):
        for x in range(16):
            j=(x+(r%2)*2)%4; p[r*4+3,x]*=.62; p[r*4+2,x]*=.70 if j in(0,3) else 1.0; p[r*4,x]*=1.16
    put(nm,p)
scal('#f0644a','roofc'); scal('#2f8a98','rooft'); scal('#7a5ac8','roofv'); scal('#f0a030','roofo'); planks('#5a3428','#38201a','sleep'); put('railm',bevel(hx('#c8d0dc'),.12)); put('trainr',bevel(hx('#b8243c'),.08)); put('trainb',bevel(hx('#24406e'),.08))
for nm,c in (('dor1','#e0483c'),('dor2','#2a9a9a'),('dor3','#f0b430'),('dor4','#7a5ac8'),('dor5','#4a90e0')):
    p=np.zeros((16,16,3))+hx(c); p[:,0]*=.7; p[:,15]*=.7; p[2:7,3:13]*=.80; p[3:6,4:12]*=1.30; p[9:14,3:13]*=.80; p[10:13,4:12]*=1.30; put(nm,p)
for k,c in {'lfa':('#1f7a78','#268886','#196c6c'),'lfb':('#2f9a84','#38a890','#288c78'),'lfc':('#ff9a4c','#ffaa60','#f48a3c'),'cnA':('#ffd8c4','#ffe0d0','#ffcfb8'),'cnB':('#e8a8b8','#f0b4c2','#dc9cae'),'cnC':('#a07ab0','#aa84ba','#9670a6'),'cdA':('#8a9ad8','#94a4e0','#8090ce'),'cdB':('#5a68b0','#6472ba','#505ea6'),'cdC':('#38448a','#404c94','#303c80')}.items(): put(k,noise(list(c)))

# ---- set for O Meri Laila ----
put('iron',bevel(hx('#2c2834'),.22)); put('ironc',pat('#2a2632',CARV,{'a':'#5a4a5c','b':'#16121c','c':'#ff5a3a'})); put('ember',noise(['#ff6a2c','#ff8a3c','#f04a1c','#ffb04a'])); put('ashb',noise(['#3a2c38','#443442','#302430']))
put('coin',bevel(hx('#f8b832'),.12)); put('coind',bevel(hx('#c87c1c'),.12)); put('coinl',bevel(hx('#ffe08a'),.10))
for k,c in {'lota':('#ff5a9c','#ff68a6','#f64c90'),'lotb':('#ff94c0','#ffa0c8','#f888b6'),'lotc':('#ffd4e6','#ffdeec','#ffcade'),'podg':('#d8d048','#e4dc5a','#c8c03c'),'podd':('#8a9a2c','#96a636','#7e8e24'),'lpad':('#1f8a5c','#289666','#187e52'),'autA':('#e8582c','#f06a38','#dc4a22'),'autB':('#ffa03a','#ffae4a','#f4922c'),'autC':('#c83a24','#d2442c','#ba301c'),'autD':('#ffc84a','#ffd45c','#f6bc3c'),'stlaw':('#8a9a48','#96a652','#7e8e40'),'stlawb':('#a8a04a','#b4ac56','#9c943e'),'roadc':('#e8c890','#f0d29c','#dcbc84'),'roadd':('#c89a64','#d2a46e','#be905a'),'kurt':('#2fb4a4','#38beae','#28a898'),'kurtd':('#1c8c80','#22968a','#168276'),'thr':('#e02438','#ea3044','#d41a2e'),'thrg':('#ffb42c','#ffc040','#f4a81c'),'snowm':('#dfe8ff','#eaf0ff','#d2ddf8'),'rockn':('#3c4678','#465082','#343e6e'),'rockm':('#54609a','#5e6aa4','#4a5690')}.items(): put(k,smooth(list(c)))
put('kurte',pat('#fff0c8',FLO,{'a':'#e02438','b':'#ff9a2c','c':'#1c8c80','d':'#e02438','e':'#ffc83a'})); put('mhflr',pat('#efe8fa',FLO,{'a':'#b8a4e0','b':'#ffd24a','c':'#58b0a8','d':'#e86a8c','e':'#ffd24a'}))
put('tilcoy',pat('#f0b060',TIL,{'a':'#d8683c','b':'#fff0d0','c':'#e88a4a','d':'#2a9a94','e':'#fff0d0'})); put('hbcarv',pat('#8a4a26',CARV,{'a':'#d08a48','b':'#4a2412','c':'#ffd070'})); put('hbwood',blur(noise(['#7a4022','#6a361c','#8a4a28'])))

# ---- set for Line Without a Hook ----
planks('#a8744a','#5c3820','deck'); planks('#5a3a30','#2c1a18','hulk'); planks('#9a2e30','#5a1620','hulr'); planks('#d0a070','#8a5c38','ratA')
def cloth_(c,nm,k=.05):
    p=np.zeros((16,16,3))+hx(c)
    for y in range(16):
        for x in range(16): p[y,x]*=(1+k*((x+y)%2)-k*.5)*(.94 if x%8==0 else 1)
    put(nm,p)
cloth_('#f0e4c8','sailc'); cloth_('#cdbb9a','sailb'); cloth_('#d83a40','sailx')
put('boneb',bevel(hx('#f4eedc'),.12)); put('boned',bevel(hx('#c8bea4'),.14))
for k,c in {'rokA':('#4a5674','#54607e','#404b68'),'rokB':('#323c58','#3a4562','#2a334c'),'rokC':('#5e7a6a','#688674','#526c5c'),'wavA':('#0f2f66','#133670','#0c295a'),'wavB':('#1a4f94','#1f58a0','#164688'),'wavC':('#2a7cc0','#3086ca','#246fb0'),'wavD':('#4fb4dc','#5abee4','#46a8d2'),'wavE':('#a4e4f0','#b0ebf5','#96dae8'),'foam':('#f4fcff','#ffffff','#e2f4fb'),'clfA':('#d8a884','#e0b28e','#cc9c78'),'clfB':('#b88468','#c08e72','#ac785c'),'clfC':('#8e6458','#986c60','#825a50'),'medA':('#74c850','#80d25c','#68bc46'),'medB':('#a0dc5c','#ace468','#94d050'),'corA':('#ff6a7a','#ff7888','#f45c6c'),'corB':('#ffa04a','#ffac58','#f4923c'),'corC':('#b06af0','#bc78f8','#a45ce4'),'kelpb':('#1f8a6a','#269676','#187c5e'),'runA':('#6aa8b0','#74b4bc','#5e9aa4'),'runB':('#457e8c','#4c8896','#3c7280')}.items(): put(k,smooth(list(c)))
for nm,c in (('stnA','#7c8090'),('stnB','#5c6072')): p=blur(noise([c,c,c]))*(1+R.uniform(-.05,.05,(16,16,1))); p[0]*=1.18; p[:,0]*=1.1; p[15]*=.7; p[:,15]*=.78; put(nm,p)
put('clkd',pat('#16285c',TIL,{'a':'#22397a','b':'#e8c060','c':'#1c3068','d':'#7ad0e0','e':'#e8c060'})); put('clkn',bevel(hx('#f6e8c0'),.08))
put('capm',pat('#e8d0a0',FLO,{'a':'#c89a5c','b':'#5a9ab0','c':'#a87a48','d':'#d84a40','e':'#5a9ab0'}))
p=np.zeros((16,16,3))+hx('#3a2018')
for x in range(1,15): p[2:14,x]=hx(['#c83c40','#2a8a8a','#e8b040','#5a4aa0','#d87a3c','#3a6ab0','#e8dcc0'][(x*5+x//3)%7])*(1 if x%2 else .8)
p[4:5,1:15]*=1.3; put('capb',p); put('capr',pat('#a8283c',CARV,{'a':'#d8a048','b':'#6a1428','c':'#f0d090'}))
p=blur(noise(['#f4f0e6','#ece6da','#faf6ee'])); p[15]*=.8; put('lhwh',p); p=blur(noise(['#d83a40','#cc3038','#e2464c'])); p[15]*=.8; put('lhrd',p)

# ---- set for Noormahal ----
def frame_(p,c,k=1): p[0]=p[15]=hx(c)*k; p[:,0]=p[:,15]=hx(c)*k; return p
p=pat('#c8583c',[],{},4); p[7]*=.84; p[15]*=.78; p[:7,7]*=.86; p[8:15,3]*=.86; p[0]*=1.08; p[8]*=1.08; put('nrst',p)
put('nrcarv',pat('#b84a34',CARV,{'a':'#f0a878','b':'#7c2820','c':'#ffe0b8'})); put('nrflo',pat('#c05038',FLO,{'a':'#f0a070','b':'#ffdca8','c':'#8c3024','d':'#f4b488','e':'#ffe8c8'}))
put('nrjali',pat('#5a1c1c',LAT,{'a':'#e08a60'})); put('nrjalil',pat('#ffc050',LAT,{'a':'#c85a3c'}))
put('nrinl',pat('#f4e6d4',TIL,{'a':'#c85038','b':'#fffaf0','c':'#e8a83c','d':'#b03c30','e':'#fff0d0'}))
KAN=tilev(['a......a','aa....aa','.aa..aa.','bbaaaabb','bbbaabbb','.bbccbb.','..bccb..','...cc...'])
for nm,bg,cm in (('phulk','#a8142c',{'a':'#ffb42c','b':'#ff5a9c','c':'#ffe89a'}),('phulg','#e07a1c',{'a':'#c81830','b':'#ffd84a','c':'#fff4d0'}),('phulp','#c81e64',{'a':'#ffd23c','b':'#ff9a2c','c':'#ffffff'})): put(nm,pat(bg,KAN,cm,2))
p=blur(noise(['#d8a070','#cf9565','#e0aa7c'])); put('mudw',p.copy()); p[15]*=.85; put('mudf',blur(noise(['#b88058','#ae764e','#c28a62','#a46c46'])))
put('mudp',pat('#cf9565',FLO,{'a':'#fff6e4','b':'#e8483c','c':'#fff6e4','d':'#1f8a8a','e':'#fff6e4'})); put('mudq',pat('#d08a5a',CARV,{'a':'#fff4e0','b':'#a85a3a','c':'#e8483c'}))
for nm,c,ln in (('mudt','#3a9a94','#fff4e0'),('mudr','#d8584a','#fff0dc'),('mudy','#ecb04a','#fff6e0')):
    p=blur(noise([c,c,c]))*(1+R.uniform(-.05,.05,(16,16,1))); p[15]=hx(ln); p[14]*=.8; put(nm,p)
p=blur(noise(['#c89a4a','#b88a3e','#d8ac5c'])); 
for x in range(0,16,3): p[:,x]*=.78
p[15]*=.6; put('thatch',p)
for nm,c in (('stpA','#6a78a8'),('stpB','#54628f'),('stpT','#8c9ac4')): p=pat(c,[],{},4); p[15]*=.72; p[0]*=1.16; p[:,0]*=1.05; p[:,15]*=.85; put(nm,p)
put('stpC',pat('#5c6a9a',CARV,{'a':'#a4b4e4','b':'#343e68','c':'#ffd88a'}))
put('sehra',noise(['#ffffff','#fff0f0','#ffe0e8'])); put('horw',blur(noise(['#fbf6f0','#f2ece4','#ffffff']))); put('horg',blur(noise(['#d8c8c0','#cbbab4','#e4d6ce']))); put('horh',blur(noise(['#f0dcc0','#e4ccac','#fae8d0'])))
put('tumba',pat('#c87a34',[],{},5)); put('tumbs',blur(noise(['#ffe8b8','#fadfa8','#fff2cc']))); put('dhoti',blur(noise(['#fbf4e4','#f2ead6','#fffaf0'])))
put('curg',pat('#b8182c',CARV,{'a':'#e8b040','b':'#8a0c1c','c':'#ffe08a'}))

for nm,c in (('phA','#c01830'),('phB','#ff8a1e'),('phC','#ff4f92'),('phD','#ffd640'),('phE','#fff2d8')):
    p=blur(noise([c,c,c]))*(1+R.uniform(-.05,.05,(16,16,1))); p[::4]*=.92; p[0]*=1.1; p[15]*=.86; p[:,15]*=.9; put(nm,p)


# ---- set for I Think They Call This Love ----
for nm,c in {'gsA':'#8f98aa','gsB':'#7a8396','gsC':'#666f82','gsD':'#a9b1c2','gsE':'#525a6c','skA':'#f7cdb0','skB':'#f3c3a3','skC':'#fbdcc4','skD':'#e3a98a','skP':'#ff9c9a','lipA':'#d83858','lipB':'#f05a74','lipC':'#ff93a2','iriA':'#4234b0','iriB':'#7464f0','iriC':'#aea2ff','pupl':'#1a1238','eywh':'#e6f3ff','crdw':'#fffaf0','crde':'#e8d8bc','brdr':'#c42c46','brdw':'#fff0dc',
 'ppw':'#fff8ea','ppk':'#d8b48a','ppp':'#ffaac4','ppr':'#e8344e','ppb':'#8ccff0','ppt':'#38b0a8','ppy':'#ffd45c','ppg':'#86c86a','ppn':'#3c4a86','ppo':'#ff9a56','ppv':'#b898ec'}.items():
    p=blur(noise([c,c,c]))*(1+R.uniform(-.022,.022,(16,16,1)))
    if nm[:2]=='gs': p[15]*=.80; p[:,15]*=.88; p[0]*=1.08
    if nm[:2]=='pp': p[0]*=1.05; p[15]*=.93
    put(nm,p)
for nm,c in (('haA','#7a3a22'),('haB','#94502c'),('haC','#5c2a18'),('haD','#b8682f')):
    p=noise([c,c])*(1+R.uniform(-.16,.16,(16,16,1))); p[:,::3]*=.86; put(nm,p)
put('gscarv',pat('#7a8396',CARV,{'a':'#b4bccc','b':'#545c70','c':'#c8d0e0'})); leaves(['#8a93a6','#9aa3b6','#78819a','#aab3c4'],'grey_leaves',.12)
for nm,c,d in (('qlA','#e8586a','#ffd0c8'),('qlB','#4a7ad0','#c8e0ff'),('qlC','#ffc84a','#fff4c8'),('qlD','#58b09a','#d0f6e8'),('qlE','#fff0dc','#e88a98'),('qlF','#9a78d8','#e8d8ff')):
    p=pat(c,FLO,{'a':d,'b':d,'c':c,'d':d,'e':d},2); p[0,::3]=p[15,1::3]=hx('#fffaf0'); p[::3,0]=p[1::3,15]=hx('#fffaf0'); put(nm,p)
for nm,c in (('dinr','#cc2036'),('dinw','#fff4e4'),('dinb','#18a0a0')): put(nm,bevel(hx(c),.05))
p=np.zeros((16,16,3))+hx('#b8c4d4')
for y in range(16): p[y]*=(1.22,1.05,.86,.72)[y%4]
put('crmA',p); p=np.zeros((16,16,3))+hx('#d02438'); p[:,::5]*=.72; p[:,1::5]*=1.16; p[0]*=1.2; p[15]*=.7; put('vinr',p)
put('crdr',pat('#c8243c',KAN,{'a':'#fff0e0','b':'#ff8a90','c':'#ffd86a'},2)); put('crdb',pat('#2c4aa8',KAN,{'a':'#fff0e0','b':'#8ab0ff','c':'#ffd86a'},2))
BKC=['#b03038','#2a7a7a','#d8a038','#54489a','#c8683a','#3468a8','#e4d4b0','#4a7a3a','#7a2a58','#1e4a5a']
for k,nm in enumerate(('bshA','bshB','bshC','bshD')):
    p=np.zeros((16,16,3))+hx('#2a1610'); x=0; j=k*3
    while x<16:
        w_=int(R.integers(2,4)); h0=int(R.integers(0,4)); c=hx(BKC[j%10]); p[h0:,x:x+w_]=c; p[h0:,x]=c*1.22; p[h0:,min(15,x+w_-1)]=c*.74; p[h0+2:h0+3,x:x+w_]=hx('#ffd880'); p[12:13,x:x+w_]=hx('#ffd880')*.9; x+=w_; j+=1
    put(nm,p)
put('desk',blur(noise(['#6a3a24','#623420','#743f28'])))

# ---- American Wedding: limousine, courthouse marble, flag blue
for nm,c,a_ in (('limoW','#fbf8ff',.03),('limoK','#0e1020',.03),('cthA','#fff3e2',.05),('cthB','#e8d6c4',.06),('cthC','#d2bcae',.06)): put(nm,bevel(hx(c),a_))
_q=np.array(bevel(hx('#2b3f9e'),.03)).copy(); _w=255 if _q.max()>2 else 1.0
for y_,r_ in enumerate(("0000110000","0000110000","1111111111","0111111110","0011111100","0111111110","0110000110")):
    for x_,v_ in enumerate(r_):
        if v_=='1': _q[4+y_,3+x_,:3]=_w
put('starb',_q)
# ---- Reflections: thorn wood, grey rainy street, mirror glass, painted theatre sky
put('thA',blur(noise(['#241a34','#2c2140','#1c142a']))); put('thB',blur(noise(['#3a2c52','#46365f','#302444']))); put('thG',noise(['#2c1030','#200a24','#3a1236','#ff2c44','#ff5230'])); put('thK',blur(noise(['#16202c','#1c2836','#121a24'])))
put('gswin',win('#6c7488','#9aa8c0','#c4d0e4',True)); put('gswet',blur(noise(['#3c4454','#434c5e','#363d4c'])))
put('glsA',facet('#f4fbff','#c4e0f8','#94bcec')); put('glsB',facet('#ffeedd','#f8c8d8','#c8a4e8'))
put('pskA',bevel(hx('#7ab4f0'),.04)); put('pskB',bevel(hx('#fff6ea'),.05)); put('strA',smooth(['#ffd24a','#ffdc66','#fbc63a'])); put('strB',bevel(hx('#fff0b0'),.06)); put('strC',bevel(hx('#ffab2c'),.08))
put('fthA',pat('#fff8ee',CARV,{'a':'#ffffff','b':'#ffe8c8','c':'#fffdf8'})); put('fthB',blur(noise(['#ffd890','#ffe4ac','#f8c870']))); put('fthC',noise(['#4a2c24','#38201c','#5c382c'])); put('fthD',noise(['#ff7a1c','#ffb03a','#e84a10']))
# ---- High On You: painted truck colours, scooter, chess hall, vault
LOT=tilev(['...aa...','..abba..','.abccba.','abccccba','.abccba.','..abba..','...aa...','d......d'])
for nm,bg,cm in (('tkA','#0f9a98',{'a':'#ffd24a','b':'#ff4f8a','c':'#fff4d8','d':'#ffd24a'}),('tkB','#f0357c',{'a':'#ffd84a','b':'#fff0dc','c':'#ff9a2c','d':'#8af0e0'}),('tkC','#ffb81c',{'a':'#e8283c','b':'#fff4d0','c':'#0f9a98','d':'#e8283c'}),('tkD','#5a34b0',{'a':'#ffb02c','b':'#ff5a9c','c':'#fff0c0','d':'#38d0c0'})): put(nm,pat(bg,LOT,cm,2))
for nm,c in (('scoA','#4fd0bc'),('scoB','#fff1d8'),('scoC','#ff4f8a'),('scoD','#2aa898')): put(nm,smooth([c,c])*(1+R.uniform(-.015,.015,(16,16,1))))
def marb(a,b,v):
    p=blur(noise([a,a,b])); x=3
    for y in range(16): p[y,int(x)%16]=hx(v); p[y,(int(x)+7)%16]=p[y,(int(x)+7)%16]*.5+hx(v)*.5; x+=R.uniform(-1,1.7)
    p[0]*=1.08; p[15]*=.9; return p
put('cheg',marb('#0c5a44','#0a5040','#2c9a74')); put('chei',marb('#fbf4e4','#f6ecd8','#e0cfae')); put('chbd',pat('#7a1024',FLO,{'a':'#ffd86a','b':'#fff0d8','c':'#e8b040','d':'#ff8a5a','e':'#ffd86a'})); put('mala',marb('#0f6a52','#157a5e','#4cc09a'))
for nm,bg,a_,b_ in (('qnA','#e0a020','#fff0a8','#b8242c'),('qnB','#b81030','#ffd45a','#ff7a8a'),('qnC','#2238a8','#ffe08a','#7ab0ff'),('qnD','#7a1c9a','#ffd45a','#ff9ae8'),('qnE','#0a8a6a','#ffe48a','#8af0d0')): put(nm,pat(bg,KAN,{'a':a_,'b':b_,'c':'#ffffff'},2))
put('hallw',pat('#1d7a62',CARV,{'a':'#2f9a7c','b':'#e8c058','c':'#ffe8a0'})); put('halld',pat('#0d4a3c',CARV,{'a':'#17604e','b':'#c89a3c','c':'#ffe08a'}))
p=bevel(hx('#8d9ab2'),.10); p[7:9]*=.82; put('stel',p); p=bevel(hx('#6c7890'),.12); p[5:11,5:11]=hx('#c8d2e4'); p[6:10,6:10]=hx('#e8eefa'); put('stbo',p); put('sted',bevel(hx('#3c465c'),.10)); put('safg',pat('#d8a030',CARV,{'a':'#ffd86a','b':'#a87418','c':'#fff4c0'}))
put('vltf',marb('#1c2236','#20283e','#3c4a6e')); put('vltg',marb('#e8d2a0','#dcc48c','#fff0cc')); put('vltw',pat('#2c3654',CARV,{'a':'#364266','b':'#58688c','c':'#ffcf60'}))
put('gmud',blur(noise(['#58a848','#4c9a40','#64b454','#3f8a38']))); put('gmon',blur(noise(['#3a9a4c','#2f8a44','#48aa58','#2a7a3c']))); put('gaut',noise(['#c8702c','#e09038','#a8501c','#d8a040','#b8602a'])); put('rdsp',pat('#f0c8a8',FLO,{'a':'#ffe8d0','b':'#e88a98','c':'#7ac0a0','d':'#fff4e4','e':'#e88a98'})); put('rdmo',blur(noise(['#8a7a84','#80707c','#94848c'])))
put('rdau',pat('#d8a068',FLO,{'a':'#f0c890','b':'#c8582c','c':'#a87038','d':'#ffe0a8','e':'#c8582c'})); put('rdwi',blur(noise(['#e4eefc','#d4e2f6','#f0f6ff'])))
# ---- Ambarsariya: make-up city, shine factory, stitched land, drunk street, kohl shop
for nm,bg,a_,b_,c_,e_ in (('sdA','#1c3cb4','#ffd86a','#8ad0ff','#ffb02c','#ff5a8a'),('sdB','#0c948a','#ffe08a','#8af0dc','#ffb84a','#ff7a5a'),('sdC','#c41c74','#ffd86a','#ff9ac8','#ffc24a','#7ae0ff'),('sdD','#128a4c','#ffe08a','#9af0b0','#ffc24a','#ff6a9a'),('sdE','#f0741a','#fff0b0','#ffd06a','#d81c50','#fff4e0'),('sdF','#6430b4','#ffd86a','#c89aff','#ff9ad8','#8af0ff')): put(nm,pat(bg,FLO,{'a':a_,'b':b_,'c':c_,'d':'#ffffff','e':e_},2))
put('sdG',pat('#c4d0e8',CARV,{'a':'#eef4ff','b':'#8c9cc4','c':'#ffffff'},2))
for nm,c in (('lpsA','#d8123c'),('lpsB','#ff5f58'),('lpsC','#b81a6a'),('lpsD','#ff927a'),('npA','#ff5f9c'),('npB','#8a58f0'),('npC','#1cb8c4'),('npD','#ffb02c')): put(nm,bevel(hx(c),.05)*(1+R.uniform(-.015,.015,(16,16,1))))
q=blur(noise(['#17121f','#1e182a','#110d18'])); m=R.random((16,16))<.05; q[m]=hx('#a890e8'); put('kohA',q); q=blur(noise(['#2a2238','#342a46','#221a2e'])); m=R.random((16,16))<.06; q[m]=hx('#d0c0ff'); put('kohB',q)
put('mrsA',facet('#fff6ff','#ecd0f4','#c8a8e8')); put('mrsB',facet('#ffeef2','#ffc8d6','#f49cb8'))
put('sgfA',pat('#fff0dc',KAN,{'a':'#ff8aa8','b':'#ffc24a','c':'#5ad0c4'},2)); put('sgfB',pat('#f06a94',FLO,{'a':'#ffb8cc','b':'#ffe0a0','c':'#ffd070','d':'#fff4d8','e':'#c02860'},2))
def brist(cs):
    p=np.zeros((16,16,3))
    for x in range(16): p[:,x]=hx(cs[R.integers(len(cs))])*(1+R.uniform(-.05,.05,(16,1)))
    return p
put('bsA',brist(['#fff0dc','#f4dcc4','#ffe8d0'])); put('bsB',brist(['#ff8ab4','#ff6aa0','#ffa4c4'])); put('bsC',brist(['#e0246c','#c81a5c','#f03c80'])); put('bsD',brist(['#ffa02c','#ff8a1c','#ffb84a']))
put('fcA',pat('#0e4c58',CARV,{'a':'#156878','b':'#c88c30','c':'#ffd870'},2)); q=np.array(bevel(hx('#12606c'),.12)).copy(); 
for y_ in (3,12):
    for x_ in (3,12): q[y_-1:y_+1,x_-1:x_+1]=hx('#ffc850')
put('fcB',q); put('fcC',bevel(hx('#d0381c'),.10)); q=np.array(bevel(hx('#2c2438'),.05)).copy(); q[::4]=hx('#483c5a'); put('fcD',q); put('fcE',pat('#143c48',KAN,{'a':'#1c5060','b':'#205c6c','c':'#e0a83c'},2)); q=np.array(bevel(hx('#ffbe30'),.12)).copy()
for k_ in range(5): q[4+k_,9-k_]=hx('#fff6c8'); q[5+k_,9-k_]=hx('#ffe890')
put('gldP',q); put('gldQ',bevel(hx('#e8961c'),.12))
for nm,c in (('phF','#24a05c'),('phG','#5c1a74'),('phH','#1c70c8'),('phI','#8c1034'),('phJ','#0f9a94')):
    p=blur(noise([c,c,c]))*(1+R.uniform(-.05,.05,(16,16,1))); p[::4]*=.90; p[0]*=1.1; p[15]*=.86; p[:,15]*=.9; put(nm,p)
put('nsA',pat('#4c1468',KAN,{'a':'#c83cb0','b':'#ffb84a','c':'#fff0c8'},2)); put('nsB',pat('#8c1a5c',FLO,{'a':'#ff7ad0','b':'#ffc86a','c':'#e8408a','d':'#fff0c8','e':'#ffb84a'},2)); put('nsC',bevel(hx('#34104c'),.08)); put('nsW',pat('#7a2a8c',CARV,{'a':'#a040b0','b':'#ff9ad8','c':'#ffd86a'},2)); put('nsX',pat('#b83a6a',CARV,{'a':'#d8588a','b':'#ffd86a','c':'#fff0c8'},2))
planks('#8a4a26','#5a2c16','shA'); put('shB',pat('#0c5648',KAN,{'a':'#e8b84a','b':'#ff8a5a','c':'#fff0c8'},2)); q=np.array(bevel(hx('#a45a2c'),.12)).copy(); q[7:10,6:10]=hx('#ffd86a'); put('shC',q); put('shD',pat('#fff0d8',KAN,{'a':'#e8503c','b':'#ffb84a','c':'#18988c'},2))
q=blur(noise(['#8a92b4','#7c84a8','#9aa2c2'])); put('mnD',q); put('bmb',log_like() if False else brist(['#d8b050','#c89a3c','#e8c468','#b88a30']))
# ---- M: Turkish worlds (bazaar lamps, blue beads, clay and tiles, Bosphorus, tulips, tea, Cappadocia, cistern, star floor)
MOZ=tilev(['a.bb.cc.','.abb.c.d','bb..b.dd','bb.b.bb.','..b.a.bb','cc.b.a.b','c.db.b.a','.ddbb.ba'])
for nm,g_,a_,b_,c_,d_ in (('mzA','#5a0c14','#ffe08a','#ff3a3a','#ff9a3c','#fff4d0'),('mzB','#0a1c5c','#ffffff','#2a7cff','#5ae0ff','#ffd86a'),('mzC','#0c3a1c','#fff0a0','#38c860','#b8f05a','#ffffff'),('mzD','#38105c','#ffe0f4','#b85aff','#ff6ac8','#ffd86a'),('mzE','#6a2408','#fff4c0','#ffa01c','#ffd64a','#ff5a2c'),('mzF','#06403c','#ffffff','#1cc8b8','#8affea','#ffb84a')): put(nm,pat(g_,MOZ,{'a':a_,'b':b_,'c':c_,'d':d_},2))
put('bzA',bevel(hx('#8a5a24'),.14)); put('bzB',pat('#5a3414',CARV,{'a':'#b87c34','b':'#e8b45c','c':'#ffe0a0'},2))
put('bzvA',pat('#f4d490',FLO,{'a':'#f8e0a8','b':'#d0482c','c':'#2c6aa8','d':'#ffe8b0','e':'#b83424'},2)); put('bzvB',pat('#a83224',KAN,{'a':'#f0c050','b':'#2a5c98','c':'#fff0c8'},2)); put('bzfl',bevel(hx('#a8896c'),.10)); put('bzfm',bevel(hx('#8a6a54'),.10)); put('bzst',blur(noise(['#dcb888','#d4ae7c','#e4c294'])))
KLM=tilev(['aa....bb','a....bbc','....bbcc','...bbccd','..bbccdd','.bbccdda','bbccdda.','bccdda..'])
for nm,g_,a_,b_,c_,d_ in (('klA','#a81c24','#ffcf5a','#1c3c78','#fff0d0','#e8702c'),('klB','#14447c','#ff8a4a','#fff0d8','#d02c3c','#ffc84a'),('klC','#0e6a5c','#ffe0a0','#e85038','#fff4dc','#f0a030')): put(nm,pat(g_,KLM,{'a':a_,'b':b_,'c':c_,'d':d_},2))
for nm,c in (('nzA','#1034c0'),('nzB','#f8fbff'),('nzC','#58c0f4'),('nzD','#0a1030')): put(nm,bevel(hx(c),.05))
def peb(cs):
    p=blur(noise([cs[0]]))*.72
    for (x,y) in ((0,0),(5,1),(10,0),(2,5),(8,5),(13,5),(0,10),(5,10),(11,10)): p[y:y+4,x:min(16,x+4)]=hx(cs[1+(x+y)%2])*(.95+.1*R.random())
    return p
put('pbA',peb(('#d8d4c8','#fffdf6','#f0ece0'))); put('pbB',peb(('#22406c','#3c6aa8','#5288c8')))
for nm,c in (('clyA','#b8683c'),('clyB','#a45830'),('clyC','#cc7c4c')): put(nm,blur(noise([c,c,c]))*(1+R.uniform(-.02,.02,(16,16,1))))
q=blur(noise(['#b8683c','#b06236'])); q[::4]*=1.14; q[2::4]*=.86; put('clyR',q); put('clyW',blur(noise(['#c89468','#c08c60','#d09c70','#b8845a']))); put('clyV',pat('#b07c54',CARV,{'a':'#c08c60','b':'#8a5a38','c':'#dcb080'},3)); put('clyF',peb(('#7a4a30','#9c6444','#8c583a')))
TUL=[r+r[::-1] for r in ['b......t','.b....tt','..b..trr','.....trr','..b..rrr','.bb..rrr','bbg...rr','bg.....g','..g.bb.g','...gb.bg','.r..gg.g','rrr..ggg','ryr....g','rrr.bb.g','.r.bttb.','b...bb.b']]
IZC={'b':'#1c4fc4','t':'#2ab8d0','r':'#e83a2c','g':'#1f9a70','y':'#ffd24a'}
put('izA',pat('#fbfdff',TUL,IZC,2)); put('izB',pat('#1438a8',KAN,{'a':'#ffffff','b':'#3ac0d8','c':'#ff5a4a'},2)); put('izC',bevel(hx('#1cb4c0'),.08)); put('izD',pat('#f4faff',CARV,{'a':'#1c4fc4','b':'#e83a2c','c':'#2ab8d0'},2)); put('izE',pat('#fbfdff',FLO,{'a':'#2ab8d0','b':'#1c4fc4','c':'#e83a2c','d':'#fbfdff','e':'#1f9a70'},2)); put('izF',pat('#0f8f9c',KAN,{'a':'#ffffff','b':'#ffd86a','c':'#1438a8'},2)); put('izG',bevel(hx('#f6faff'),.04)); put('izK',bevel(hx('#1a44b8'),.06))
q=blur(noise(['#5a5470','#524c68','#625c78'])); q[::8]*=1.12; put('mosA',q); q=q.copy(); q[3:14,5:11]=hx('#ffc45a'); q[3,5]=q[3,10]=q[0,0]; q[3:14,7:9]*=1.08; put('mosB',q); put('ldA',blur(noise(['#6c80b0','#647aa8','#7488b8']))); put('yalA',boards_('#c84a54') if 'boards_' in globals() else bevel(hx('#c84a54'),.05))
def vg(a,b): return np.array([[mix(a,b,y/15)*(1.05 if x%5==2 else .97) for x in range(16)] for y in range(16)])
for nm,a_,b_ in (('tlR','#ff6a54','#d0142c'),('tlY','#fff28a','#ffb81c'),('tlP','#ffc4de','#f4589a'),('tlW','#ffffff','#f8e8d0'),('tlV','#c08af8','#6a24a8'),('tlO','#ffc05a','#f4681c')): put(nm,vg(a_,b_))
put('tlS',vg('#4cb84a','#2a8a3c')); q=np.array(blur(noise(['#fffaf0','#fff2e0']))); q[0:2,0:2]=q[0:2,14:]=q[14:,0:2]=q[14:,14:]=hx('#f0dcc0'); q[6:10,6:10]=hx('#ffc21c'); put('tlT',q); q=np.array(blur(noise(['#ffe25a','#ffd63c']))); q[6:10,6:10]=hx('#ff8a1c'); put('tlU',q)
put('teaA',blur(noise(['#b01c08','#a81a08','#b82009']))); put('teaB',blur(noise(['#d8380c','#cc300a','#e44414']))); q=np.array(bevel(hx('#fffdf8'),.05)); m=R.random((16,16))<.06; q[m]=hx('#dcecff'); put('sugr',q)
for nm,c in (('lokA','#ff9ab8'),('lokB','#a8d870'),('lokC','#ffb45a')): q=np.array(bevel(hx(c),.06)); m=R.random((16,16))<.22; q[m]=q[m]*.35+hx('#ffffff')*.65; put(nm,q)
q=np.zeros((16,16,3)); 
for y_ in range(16): q[y_]=hx('#e89a34' if (y_//2)%2 else '#ffcf6a')
q[0:3]=hx('#8ac04a'); q[1,::3]=hx('#5a9a34'); put('bakA',q); put('bakB',noise(['#8ac04a','#78b03c','#a4d060','#d8a040']))
put('trsA',pat('#b8c4d8',CARV,{'a':'#dce4f0','b':'#8894ac','c':'#ffffff'},2)); put('scrA',pat('#fbf6ee',KAN,{'a':'#d81c34','b':'#d81c34','c':'#ffd05a'},2)); put('stpo',vg('#f4f8ff','#8a98b4')); put('lemA',blur(noise(['#ffe44a','#fff06a','#ffd82c']))); put('lemB',bevel(hx('#ffc81c'),.06)); put('lemC',bevel(hx('#fffbe0'),.03)); put('lace',pat('#fff8ec',CARV,{'a':'#ffffff','b':'#f0c8c0','c':'#e8a8a0'},2))
q=blur(noise(['#f0c4a0','#ecbc98','#f4ccaa'])); q[3::7]*=.92; put('tufA',q); q=blur(noise(['#e8a47c','#e09a72','#f0ae86'])); q[5::6]*=.90; put('tufB',q); put('tufC',blur(noise(['#8a5a4c','#7c5044','#985f50']))); q=np.array(blur(noise(['#f8dcc0','#f4d4b4']))); put('tufD',q)
put('cisA',blur(noise(['#6a7c78','#60726e','#748682']))*(1+R.uniform(-.03,.03,(16,1,1)))); put('cisB',pat('#7a8a80',CARV,{'a':'#90a094','b':'#4c5c58','c':'#c8c8a8'},3)); q=np.array(blur(noise(['#a05c3c','#985434','#ac6846']))); q[::4]=hx('#6c4030'); q[0:4,7]=q[8:12,7]=q[4:8,0]=q[12:16,0]=q[4:8,14]=hx('#6c4030'); put('cisC',q); put('cisD',blur(noise(['#3c5c50','#34524a','#46685a'])))
put('semA',marb('#16245c','#1a2a68','#4a68c0')); put('semB',marb('#fff6e4','#fbeed6','#e4c890')); put('semC',bevel(hx('#ffcc4c'),.08)); put('semD',marb('#0e8a8c','#0c7c80','#5ad8d0')); put('semW',pat('#24347c',CARV,{'a':'#34489c','b':'#e8b45c','c':'#8ae8f0'},2))
# ---- We Don't Talk Anymore: neon, night towers, velvet, dial glass, train
for nm,c in (('neoP','#ff3fa8'),('neoC','#2ff0ff'),('neoY','#ffd23c'),('neoV','#a45cff'),('neoG','#4affa0'),('neoW','#ffffff'),('neoR','#ff4a3c')): put(nm,np.zeros((16,16,3))+hx(c))
def nite(base,cols,p,gx=4,gy=4,ww=2,wh=2):
    q=np.zeros((16,16,3))+hx(base); q[::gy]*=.8
    for y_ in range(1,16,gy):
        for x_ in range(1,16,gx):
            if R.random()<p: q[y_:y_+wh,x_:x_+ww]=hx(cols[R.integers(len(cols))])*(.75+.35*R.random())
            else: q[y_:y_+wh,x_:x_+ww]=hx(base)*1.5
    return q
put('twA',nite('#141a3c',['#ffd890','#ffb860','#fff0c8'],.55)); put('twB',nite('#1c1438',['#ff9ad8','#ffd0f0','#ffc070'],.45,4,4,2,3)); put('twC',nite('#0e2038',['#8ae8ff','#d0f8ff','#ffe0a0'],.5,5,4,3,2)); put('twD',nite('#181430',['#ffd890','#c8a0ff'],.28)); put('twE',nite('#101830',['#fff0c8'],.0))
put('vlvA',blur(noise(['#1c6f80','#19687a','#217888','#165c6c']))); q=np.array(blur(noise(['#1c6f80','#19687a','#217888']))); q[7:9,7:9]=hx('#0f4450'); q[6,7:9]*=1.25; put('vlvB',q); put('vlvC',blur(noise(['#e8a03c','#dc9434','#f0ac48']))); put('vlvD',blur(noise(['#d8506a','#cc4660','#e05c76'])))
put('dlgA',marb('#1c3c9c','#2448b0','#6a9cff')); put('dlgB',marb('#3058c4','#3a68d8','#9ac8ff')); put('dlgC',pat('#16307c',CARV,{'a':'#2a50b4','b':'#ffcf6a','c':'#8ac0ff'},2))
put('trnA',bevel(hx('#7c1830'),.10)); put('trnB',blur(noise(['#8a1c36','#821a32','#92203c']))); q=np.array(bevel(hx('#7c1830'),.06)).copy(); q[6:10]=hx('#f0b84a'); q[7:9]=hx('#ffd87a'); put('trnG',q); put('trnW',noise(['#ffd890','#ffd080','#ffe0a4']))
put('mdA',noise(['#7cc850','#8cd45c','#70bc48','#9ae06a'])); q=np.array(noise(['#7cc850','#8cd45c','#70bc48'])); 
for x_,y_,c in ((3,4,'#ff8ab8'),(11,3,'#ffffff'),(7,10,'#ffd84a'),(13,12,'#ff8ab8'),(2,13,'#ffffff')): q[y_-1:y_+2,x_]=hx(c); q[y_,x_-1:x_+2]=hx(c); q[y_,x_]=hx('#ffe070')
put('mdB',q); put('brkN',np.array(blur(noise(['#5c3a4c','#523446','#664254'])))); q=T['brkN'][...,:3].astype(float); q[::4]*=.62; q[0:4,7]*=.62; q[8:12,7]*=.62; q[4:8,0]*=.62; q[12:16,0]*=.62; put('brkN',q)
# ---- Something About You: candy, bar, lodge, hearth, runway
def diag(a,b,n=5,w=3,c=None):
    q=np.zeros((16,16,3))
    for y_ in range(16):
        for x_ in range(16): k=(x_+y_)%8; q[y_,x_]=hx(a if k<4 else b)*(.97+.06*R.random())
    return q
put('cdSr',diag('#ff4a6a','#fff6f0')); put('cdSm',diag('#4ad8b4','#fdfff8')); put('cdSb',diag('#6ab8ff','#fff8ff')); put('cdSy',diag('#ffc83c','#fffaf0'))
q=np.array(noise(['#e0a050','#d89846','#e8ac5c'])); q[::4]=hx('#b87430'); q[:,::4]=hx('#b87430'); q[1::4,1::4]=hx('#f4c478'); put('wafA',q)
put('icnP',blur(noise(['#ff9ac4','#ff94be','#ffa4ca']))); put('icnM',blur(noise(['#a4f0d4','#9ae8cc','#b0f6dc']))); put('icnC',blur(noise(['#fff4e0','#ffeed4','#fffaec']))); put('icnV',blur(noise(['#c8a4ff','#c09af8','#d0b0ff']))); put('icnB',blur(noise(['#9ad4ff','#90ccfa','#a8dcff'])))
q=np.array(blur(noise(['#6a3418','#5e2c14','#743c1e']))); q[2:4,3:9]=hx('#a86a40'); put('chcA',q)
q=np.array(blur(noise(['#ff9ac4','#ff94be','#ffa4ca'])))
for c in ('#ffffff','#ffe04a','#5ad8ff','#ff4a6a','#7aea8a','#a45cff'):
    for _ in range(3): x_,y_=R.integers(0,14),R.integers(0,15); q[y_,x_:x_+2]=hx(c)
put('spkA',q); q=np.array(blur(noise(['#ffd88a','#fcd080','#ffe09a']))); q[6:9]=hx('#fff6e8'); q[9:10]=hx('#ff7aa0'); put('cakA',q); q=np.array(blur(noise(['#7a4024','#70381e','#84482a']))); q[6:9]=hx('#ffe8d0'); put('cakB',q)
q=np.array(blur(noise(['#2a1a24','#261822','#302028']))); q[2:14,2:14]*=1.35; q[4:12,4:12]=blur(noise(['#4a2430','#44202c','#502836']))[4:12,4:12]; q[3,3:13]=q[12,3:13]=hx('#c89040'); q[3:13,3]=q[3:13,12]=hx('#c89040'); put('barW',q)
put('barB',np.array([[mix('#d86a2a','#b0265c',y/15) for x in range(16)] for y in range(16)])); put('barC',np.array([[mix('#1a86c8','#2a28a4',y/15) for x in range(16)] for y in range(16)])); put('barS',bevel(hx('#ffe8b0'),.05))
q=np.array(noise(['#a86434','#9c5a2c','#b46e3c'])); q[::5]*=.55; q[4::5]*=.78; q[2::5]*=1.14; put('logA',q); q=np.array(noise(['#8a4c26','#80441f','#94542c'])); q[:,::4]*=.6; put('logB',q)
q=np.array(noise(['#8a8494','#7e7888','#968ea0']))
for y_,x0 in ((0,0),(5,4),(10,1)): q[y_]*=.55; q[y_:y_+5,(x0+3)%16]*=.6; q[y_:y_+5,(x0+10)%16]*=.6; q[y_+1,:]*=1.12
put('hrtA',q); q=q*np.array([1.0,.86,.78]); q=np.clip(q*1.08,0,255); put('hrtB',q); put('hrtC',pat('#a89cac',CARV,{'a':'#c4b8c8','b':'#5c5468','c':'#ffcf8a'},2))
q=np.zeros((16,16,3))+hx('#d8304a'); 
for y_ in range(16):
    for x_ in range(16): q[y_,x_]=hx('#fff4e8' if (y_//4)%2 else '#e0344e')*(.88+.14*((x_+y_)%2))
put('knR',q); q=np.array(noise(['#1c2c54','#182648','#223460'])); q[7:9]=hx('#ffffff'); q[3:5,::4]=hx('#ff5a6a'); q[11:13,2::4]=hx('#ff5a6a'); put('knB',q)
put('flo0',bevel(hx('#241838'),.10)); put('rwA',blur(noise(['#1c1a30','#1a182c','#201e36']))); put('rwB',bevel(hx('#3a2c5c'),.08)); q=np.zeros((16,16,3))+hx('#1a1430'); q[::2]=hx('#5a2c9c'); q[1::4]=hx('#2c1c5c'); put('rwS',q)
put('cldP',blur(noise(['#ffb0d6','#ffa4ce','#ffc0de']))); put('cldB',blur(noise(['#9cc0ff','#8cb4fc','#aeccff']))); put('cldV',blur(noise(['#c09cff','#b48cfa','#ccaeff']))); put('cldN',blur(noise(['#2c2c78','#28286c','#343488']))); put('cldM',blur(noise(['#4a3a9c','#443494','#5444a8']))); put('cldK',blur(noise(['#1c4a8c','#1a4480','#22549a'])))
# tribute to a captain: mown grass, clay strip, seats, cloth, bat wood, ball
put('pitA',blur(noise(['#3f9a3a','#3a9036','#46a440']))); put('pitB',blur(noise(['#2f7e30','#2b762c','#358836']))); put('crsA',blur(noise(['#d0b07c','#c8a874','#d8ba88']))); put('erdA',blur(noise(['#b8623a','#ac5a34','#c26c42'])))
put('setY',bevel(hx('#e8b414'),.14)); put('setG',bevel(hx('#5c6476'),.14)); put('conA',blur(noise(['#6c7080','#666a7a','#747888']))); put('conB',bevel(hx('#3c4152'),.10))
put('yelC',blur(noise(['#ffc810','#f8c00a','#ffd02a']))); put('nvyC',blur(noise(['#14285a','#122452','#182e64']))); put('bat0',blur(noise(['#e4c08a','#dcb680','#ecca98']))); put('bat1',blur(noise(['#c89a5e','#c09256','#d0a468']))); put('balR',blur(noise(['#c0202a','#b41c26','#cc2832'])))
import math
# ---- Nazar Na Lag Jaaye: the other Minecraft worlds (Nether, End, lush cave, desert temple). Own drawings, 16x16
def spots_(q,cols,n,w=2,h=1):
    for _ in range(n): x_,y_=R.integers(0,16),R.integers(0,16); c=hx(cols[R.integers(len(cols))]); [q.__setitem__(((y_+j)%16,(x_+i)%16),c) for i in range(R.integers(1,w+1)) for j in range(R.integers(1,h+1))]
    return q
def veins(q,cols,n=3,down=True):
    for _ in range(n):
        x_=R.integers(0,16)
        for y_ in range(16):
            if R.random()<.35: x_=(x_+R.choice([-1,1]))%16
            if R.random()<.82: q[(y_,x_) if down else (x_,y_)]=hx(cols[R.integers(len(cols))])
    return q
put('nrk',spots_(np.array(blur(noise(['#6e2a2a','#7c3232','#5c2020','#883c3a']))),['#4a1616','#964a46','#541a1a'],34,3,1))
ny=np.array(noise(['#a81c24','#c0282e','#8c141c','#d43c3c'])); put('nyl_top',spots_(ny,['#e85a50','#7a1018'],16,2,1)); q=T['nrk'][...,:3].astype(float).copy()
for x in range(16): h=R.integers(2,7); q[:h,x]=ny[:h,x]*.94
put('nyl_side',q)
ba=np.zeros((16,16,3))
for x in range(16): ba[:,x]=hx(['#5a2038','#6a2844','#481830'][R.integers(3)])*(1+R.uniform(-.08,.08,(16,1)))
def stem(q,cols): return veins(q.copy(),cols,3)
def rtop(a,b,rim):
    t=np.zeros((16,16,3))
    for y in range(16):
        for x in range(16): r=max(abs(x-7.5),abs(y-7.5)); t[y,x]=hx((a,b)[int(r)%2])*(1+R.uniform(-.04,.04)) if r<6.6 else hx(rim)
    return t
put('crim_log',stem(ba,['#c8203c','#f04050','#a01430'])); put('crim_log_top',rtop('#8a3050','#7a2844','#5a2038')); put('cwart',spots_(np.array(noise(['#8a0c14','#a01420','#740810','#b01c26'])),['#d83038','#5c040a'],26,2,2)); put('wwart',spots_(np.array(noise(['#148a84','#189c94','#107470','#20aca0'])),['#40d0bc','#0c5c5c'],26,2,2))
put('shrm',spots_(np.array(noise(['#ffb040','#ffc860','#f89030','#ffe090'])),['#fff4c0','#e87820'],24,2,2))
bs=np.zeros((16,16,3))
for x in range(16): bs[:,x]=hx(['#3e3c44','#4c4a52','#5c5a62','#34323a'][x%4 if x%8<5 else 1])*(1+R.uniform(-.06,.06,(16,1)))
put('bslt',bs); put('bslt_top',rtop('#5c5a62','#46444c','#3a3840')); put('blks',spots_(np.array(blur(noise(['#2a2630','#322e38','#221e28','#3a3642']))),['#4a4652','#18141c'],22,3,1))
q=np.array(blur(noise(['#2e2a36','#34303c','#2a2632']))); q[7:9]*=.55; q[15]*=.5; q[0]*=1.35; q[8]*=1.2; q[:,15]*=.6; q[:8,7]*=.6; put('pblk',q)
q=np.array(blur(noise(['#2a2630','#322e38','#221e28']))); put('gblk',spots_(q,['#f8c840','#ffe078','#d89a20'],16,2,1))
q=np.array(noise(['#3a1a22','#422028','#32161c'])); q[3::4]=hx('#1c0a10'); [q.__setitem__((slice(r*4,r*4+3),(3+(r%2)*4)%16),hx('#1c0a10')) for r in range(4)]; [q.__setitem__((slice(r*4,r*4+3),(11+(r%2)*4)%16),hx('#1c0a10')) for r in range(4)]; put('nbrk',q)
put('soul',spots_(np.array(blur(noise(['#5a4436','#4e3a2e','#66503f']))),['#34261e','#2a1e18'],14,3,2))
q=np.array(noise(['#ff7a14','#ff9a24','#f05c08','#ffb838'])); 
for y in range(16):
    for x in range(16): k=math.sin(x*.785+math.sin(y*.785)*1.6)+math.sin(y*.785+math.cos(x*.785)*1.4); q[y,x]=hx('#ffe27a' if k>1.1 else '#ffae2c' if k>.3 else '#fb7a12' if k>-.7 else '#d84a06')*(.96+.08*R.random())
put('lava',q)
put('cobs',veins(spots_(np.array(blur(noise(['#1a1028','#241638','#120a1e']))),['#3a2460'],14,2,1),['#a040ff','#c878ff','#7a28d8'],3))
put('kobs',spots_(np.array(blur(noise(['#15101f','#1d162b','#0f0b17','#261d38']))),['#3a2c56','#0a0710','#2e2246'],20,3,2))
q=np.zeros((16,16,3))
for y in range(16):
    for x in range(16): a=math.sin(x*.785+math.sin(y*.785)*2.0)+math.cos(y*.785+math.sin(x*.785)*2.0); q[y,x]=hx('#d08aff' if a>1.2 else '#a044f0' if a>.3 else '#7a22d0' if a>-.6 else '#5412a4')*(.94+.12*R.random())
put('portal',q)
put('ends',spots_(np.array(blur(noise(['#dfe0a6','#e8e8b4','#d2d296','#f0f0c2']))),['#c0c084','#f8f8d4'],26,3,1)); q=np.array(blur(noise(['#e2e3ac','#eaebb8','#d8d99e']))); q[7]*=.74; q[15]*=.74; q[:8,7]*=.76; q[8:,15]*=.76; q[8]*=1.06; q[0]*=1.06; put('endb',q)
q=np.array(noise(['#a878a8','#b284b2','#9c6c9c'])); q[::4]*=.8; q[:,::4]*=.84; q[1::4,1::4]*=1.12; put('purp',q); q=np.array(noise(['#b284b2','#ba8eba','#aa7aaa'])); q[:,::4]*=.78; q[:,1::4]*=1.12; put('purpP',q)
put('chor',spots_(np.array(noise(['#5c3a62','#684470','#503056'])),['#8a5e92','#3e2444'],22,2,2)); q=np.array(noise(['#b898b8','#c8a8c8','#a888a8'])); q[2:14,2:14]=noise(['#e8d0e8','#f4e4f4','#dcc0dc'])[2:14,2:14]; q[5:11,5:11]=hx('#c04ad0'); put('chorf',q)
q=np.array(T['ends'][...,:3],float); q[:3]=hx('#2f6a58'); q[3]=hx('#1c4238'); q[0]=hx('#4a9880'); q[1,::3]=hx('#7ad0b0'); put('efrm_side',q); q=np.array(noise(['#2f6a58','#367662','#285c4c'])); q[[0,-1]]=hx('#d8d89c'); q[:,[0,-1]]=hx('#d8d89c'); q[3:13,3:13]=hx('#1c4238'); put('efrm_top',q)
q=np.zeros((16,16,3))+hx('#1c5c4c'); 
for y in range(16):
    for x in range(16): r=math.hypot(x-7.5,y-7.5); q[y,x]=hx('#0a2a22' if r<2.2 or abs(x-7.5)<1 and r<5 else '#c8ffd8' if r<4 else '#48e0a0' if r<6 else '#1c8064')
put('eeye',q); put('erod',np.array(noise(['#fff4e8','#ffeedc','#ffffff'])))
def star_(n):
    q=np.zeros((16,16,3))+hx('#04040c')
    for _ in range(n): q[R.integers(16),R.integers(16)]=hx(['#8ad8d0','#ffffff','#5a8ae0','#c89af0','#3a7a90'][R.integers(5)])*R.uniform(.5,1.1)
    return q
put('endp',star_(26)); put('endq',star_(12))
put('moss',spots_(np.array(noise(['#5c7c2c','#6a8a34','#4e6c24','#78983c'])),['#8cac48','#425c1c'],24,2,2)); put('dslt',spots_(np.array(blur(noise(['#4c4c52','#56565c','#424248']))),['#38383e','#64646c'],26,4,1)); put('clayb',blur(noise(['#a0a6b4','#a8aebc','#989eac'])))
q=np.zeros((16,16,3))
for x in range(16): q[:,x]=hx(['#8a6a56','#7c5c4a','#987662','#6c4e3e'][R.integers(4)])*(1+R.uniform(-.06,.06,(16,1)))
put('dript',q); put('amth',spots_(np.array(noise(['#8a5ac8','#9c6cdc','#7848b4'])),['#d8b0ff','#c090f8','#5c3494'],30,2,2))
q=np.array(noise(['#5c9e34','#68ac3c','#52902c'])); q[7:9]=hx('#8cd058'); q[:,7:9]=hx('#8cd058'); [(q.__setitem__((i,i),hx('#7cc04c')),q.__setitem__((i,15-i),hx('#7cc04c'))) for i in range(16)]; q[[0,-1]]=hx('#417a22'); q[:,[0,-1]]=hx('#417a22'); put('dleaf',q); put('dstem',np.array(noise(['#4c8a2c','#569634','#427a24'])))
leaves(['#5c8a34','#6c9c3e','#4c762a','#7cac48'],'azal_leaves',.16); q=T['azal_leaves'].copy(); 
for _ in range(9): x_,y_=R.integers(0,15),R.integers(0,15); q[y_:y_+2,x_:x_+2,:3]=hx('#e86ac8').astype(np.uint8); q[y_:y_+2,x_:x_+2,3]=255
T['azaf_leaves']=q
put('sblm',spots_(np.array(noise(['#e060a8','#f078bc','#cc4c94'])),['#ffb0dc','#a83478'],22,2,2)); put('gbry',spots_(np.array(noise(['#ffb030','#ffc850','#f89420'])),['#fff0b0'],10,2,2))
def vine(p):
    for k in range(16): p(7+(1 if (k//3)%2 else 0),k,R.choice(['#5c9e34','#4a8428'])); 
    for k in range(1,15,3): sx=R.choice([-1,1]); [p(7+sx*j,k+R.integers(0,2),R.choice(['#6cb040','#5c9e34'])) for j in (1,2,3)]
plant('cvin',vine)
def vineb(p):
    vine(p)
    for (x_,y_) in ((4,5),(9,10)): [p(x_+i,y_+j,'#ffb838' if (i+j)%2 else '#ffd870') for i in(0,1,2) for j in(0,1,2)]
plant('cvib',vineb)
sq=np.array(blur(noise(['#dccb90','#e4d49c','#d2c084']))); q=sq.copy(); q[:3]*=1.06; q[3]*=.80; q[9]*=.88; q[13:]*=.94; q[15]*=.80; put('dsst',q); q=sq.copy(); q[[0,-1]]*=.82; q[:,[0,-1]]*=.86; put('dssT',q)
q=sq.copy(); q[:2]*=.86; q[14:]*=.86; q[3:12,2:14]*=.90
for x_,y_ in ((4,5),(5,5),(10,5),(11,5),(7,7),(8,7),(5,9),(6,10),(7,10),(8,10),(9,10),(10,9)): q[y_,x_]=hx('#8a7440')
put('dssC',q); put('dtrA',bevel(hx('#c8683a'),.10)); put('dtrB',bevel(hx('#1f7f9c'),.12)); put('dtrW',bevel(hx('#e8dcc0'),.08)); put('camA',blur(noise(['#c89858','#d0a262','#bc8c4c']))); put('camB',blur(noise(['#e8d2a0','#dcc490','#f0dcac'])))
put('ghA',blur(noise(['#f4f4f6','#ececf0','#ffffff']))); put('ghB',blur(noise(['#8c8a94','#7c7a84']))); put('fbl',spots_(np.array(noise(['#ff8a1c','#ffb030','#f06010'])),['#fff0a0','#8a2a08'],30,2,2))
q=np.array(noise(['#8c8494','#98909f','#7e7686'])); q[::5]*=.8; put('elyA',q); q=np.array(noise(['#5a30a0','#6c3cba','#4a2488'])); q[::5]*=.7; put('elyV',q); put('elyG',np.array(noise(['#c070ff','#d898ff','#a858f0']))); q=np.array(noise(['#f2f4fa','#e6eaf4','#fafcff'])); q[::5]*=.86; put('elyW',q)
q=np.zeros((16,16,3))
for x in range(16): q[:,x]=hx(['#9a7448','#8a663c','#a88054'][(x//4)%3])*(1+R.uniform(-.05,.05,(16,1)))
q[:,3::4]*=.7; put('shdW',q); put('shdI',bevel(hx('#c4c8d0'),.12)); put('netA',np.array(noise(['#3a3238','#443a42','#30282e']))); put('netG',np.array(noise(['#c8a050','#d8b064','#b08c40'])))
put('ocnA',np.array(blur(noise(['#1c7cb8','#2488c4','#186ea8'])))); put('ocnS',np.array(blur(noise(['#48c0d0','#54ccd8','#3cb0c4'])))); put('leafP',np.array(noise(['#f4a8cc','#ffc4e0','#e88cb8'])))

# ---- set for Perfume ----
q=np.array(blur(noise(['#1f5a48','#235f4c','#1b5343']))); q+=R.uniform(-3,3,(16,16,1)); q[4,3:9]*=1.10; q[11,6:14]*=1.09; put('chkb',q); q=np.array(blur(noise(['#a8683a','#b0703e','#9c6034']))); q[0]*=1.12; q[15]*=.78; put('chkf',q)
q=spots_(np.array(noise(['#0a1a22','#0c2028','#08161c'])),['#123a44','#0f2c36'],30,2,1)
for _ in range(9): q[R.integers(1,15),R.integers(1,15)]=hx(['#2ad8d8','#1aa0a8','#7afff0'][R.integers(3)])
put('sclk',q); q=q.copy(); x_,y_=0,8
for x_ in range(16): y_=int(np.clip(y_+R.integers(-1,2),2,13)); q[y_,x_]=hx('#3af0e8'); q[(y_+1)%16,x_]=hx('#128890')
for y_ in range(0,16): q[y_,(5+y_//4)%16]=hx('#22c8c8')
put('sclv',q); q=np.array(blur(noise(['#3c3c44','#44444c','#36363e']))); q[7]*=.62; q[15]*=.55; q[:7,7]*=.62; q[8:15,3]*=.62; q[8:15,11]*=.62; q[0]*=1.22; q[8]*=1.22; put('dsbr',q)
q=np.array(blur(noise(['#34343c','#3a3a42','#2e2e36']))); q[2:14,2]=q[2:14,13]=q[2,2:14]=q[13,2:14]=hx('#5c5c68'); q[5:11,5]=q[5:11,10]=q[5,5:11]=q[10,5:11]=hx('#1a1a22'); q[7:9,7:9]=hx('#2ad0d0'); put('dscz',q)
q=np.array(blur(noise(['#a4c4f4','#b0cef8','#98b8ee']))); q[[2,9],2:10]*=1.08; q[5,6:15]*=.94; put('pice',q); q=np.array(blur(noise(['#6ea4f0','#7cb0f6','#6096e6']))); q[3,1:9]*=1.10; q[10,5:14]*=1.12; put('bice',q)
q=np.zeros((16,16,3))
for x in range(16): q[:,x]=hx(['#6a5228','#5a4420','#785e32','#4c3a1a'][(x*7)%4])*(1+R.uniform(-.07,.07,(16,1)))
q[4,2:7]*=.7; q[11,8:14]*=.7; put('jlog',q); leaves(['#2f7a1e','#3a8c26','#266a18','#46a030'],'jng_leaves',.14)
q=np.zeros((16,16,3))+hx('#2a3440'); q[3:13,3:13]=hx('#58e8f0'); q[5:11,5:11]=hx('#c8ffff'); q[0]=q[15]=hx('#1c242c'); put('soulL',q)
q=np.array(noise(['#5c2ca8','#6a36ba','#4e2494'])); q[3:7,3:7]=hx('#d8a0ff'); q[9:13,9:13]=hx('#ff9ae8'); q[4:6,4:6]=q[10:12,10:12]=hx('#ffffff'); put('ench',q)
# --- Headliner: wheat field from above, mycelium, lit marquee, black and white marble, theatre stone and tile, throne leather, dark wallpaper, sea lantern, green level block, stage floor, six paintings
q=np.zeros((16,16,3))
for x in range(16): q[:,x]=hx(['#e8b83c','#d8a42c','#f2cc58','#c08c22'][x%4])*(1+R.uniform(-.09,.09,(16,1)))
for _ in range(20): q[R.integers(16),R.integers(16)]=hx('#fbe28c')
put('whtt',q)
q=np.array(blur(noise(['#75667a','#6a5c70','#82738a','#5e5064']))); 
for _ in range(16): q[R.integers(16),R.integers(16)]=hx(['#a898b4','#8c7c98'][R.integers(2)])
put('mycl',q); d2=T['dirt'][...,:3].astype(float).copy()
for x in range(16): h=R.integers(2,5); d2[:h,x]=q[:h,x]
put('mycs',d2)
q=np.array(blur(noise(['#fff3d6','#fff7e2','#ffefca']))); q[0]=q[8]=hx('#f0dcb0'); put('mrqe',q)
q=np.array(blur(noise(['#16161e','#1b1b24','#121219']))); y_=5
for x_ in range(16): y_=int(np.clip(y_+R.integers(-1,2),1,14)); q[y_,x_]=hx('#8a6c34' if x_%3 else '#c89c4c')
q[0]=q[:,0]=hx('#2a2a36'); put('nrbk',q); q=np.array(blur(noise(['#efe9dd','#f5f0e6','#e8e1d2']))); y_=10
for x_ in range(16): y_=int(np.clip(y_+R.integers(-1,2),1,14)); q[y_,x_]=hx('#c9bfae')
q[0]=q[:,0]=hx('#fffaf0'); q[15]=q[:,15]=hx('#cfc6b4'); put('nrwh',q)
q=np.zeros((16,16,3))
for x in range(16): q[:,x]=hx(['#e6cc98','#d8bb82','#f2dcae','#c4a468'][(x//2)%4])*(1+R.uniform(-.03,.03,(16,1)))
q[0:2]=hx('#fbe9c0'); q[14:]=hx('#a8884c'); put('thea',q); q=np.array(blur(noise(['#164a56','#1a5461','#12404b']))); q[0]=q[15]=q[:,0]=q[:,15]=hx('#c89c46')
for k in range(5): q[8-k,8-k:8+k]=q[8+k-1,8-k:8+k]=hx('#e8bc5c' if k==4 else '#1f6470')
put('theb',q)
q=np.array(blur(noise(['#a8162c','#b41a32','#981226'])))
for a in range(16):
    for b in range(16):
        if (a+b)%8==0 or (a-b)%8==0: q[a,b]*=.62
for a,b in((0,0),(0,8),(8,0),(8,8),(4,4),(4,12),(12,4),(12,12)): q[a,b]=hx('#ffd05a')
put('thru',q)
q=np.array(blur(noise(['#12342c','#143a31','#0f2d26'])))
for a in range(16):
    for b in range(16):
        if (abs(a-8)+abs(b-8)) in(6,) or (abs(a-8)<2 and abs(b-8)<2) or ((a+8)%16<2 and (b+8)%16<2): q[a,b]=hx('#8c7436')
put('wpap',q)
q=np.array(noise(['#cfe8e0','#e4f6f0','#b8d8d0'])); q[0]=q[15]=q[:,0]=q[:,15]=hx('#8cb8b0'); q[5:11,5:11]=hx('#ffffff'); q[3,3:7]=q[12,9:13]=hx('#f4fffb'); put('seal',q)
q=np.array(noise(['#7cf02c','#96ff3c','#64d81c'])); q[2:6,2:6]=hx('#e2ff9c'); q[0]=q[:,0]=hx('#c4ff70'); q[15]=q[:,15]=hx('#3c9c10'); put('xpgr',q)
q=np.array(blur(noise(['#1a1824','#201d2c','#15131d']))); q[0]=q[:,0]=hx('#3a3452'); put('stgf',q)
def sky16(a,b): return np.array([hx(a)*(1-y/15)+hx(b)*(y/15) for y in range(16)])[:,None,:]*np.ones((1,16,1))
def rc(q,x0,x1,y0,y1,c): q[y0:y1+1,x0:x1+1]=hx(c)
q=sky16('#5a3a8a','#ffb060'); rc(q,0,15,12,15,'#3a6a2a'); rc(q,4,11,8,12,'#c88a5a'); [rc(q,3+k,12-k,7-k,7-k,'#8a3a2a') for k in range(4)]; rc(q,7,8,10,12,'#4a2a1a'); rc(q,5,5,9,10,'#ffe88a'); rc(q,10,10,9,10,'#ffe88a'); rc(q,12,13,2,3,'#ffe0a0'); put('pt0',q)
q=sky16('#7ac0f0','#d8f0ff'); rc(q,0,15,13,15,'#6aa83a'); [rc(q,10+abs(2-k)-0,14-abs(2-k),1+k,1+k,'#f0483a') for k in range(5)]; [rc(q,11-k,11-k,6+k//1,6+k//1,'#ffffff') for k in range(5)]; rc(q,4,5,10,12,'#2a5ac0'); rc(q,4,5,8,9,'#c89070'); rc(q,4,5,7,7,'#3a2418'); rc(q,6,6,10,10,'#c89070'); put('pt1',q)
q=sky16('#2a1a34','#5a2440'); H_=["0110011000","1111111100","1111111100","0111111000","0011110000","0001100000"]
for a,row in enumerate(H_):
    for b,v in enumerate(row):
        if v=='1': q[4+a,3+b+(1 if b>=4 else 0)]=hx('#e8283c' if b!=2 else '#ff8a94')
for a,b in((4,7),(5,6),(6,7),(7,6),(8,7),(9,7)): q[a,b]=hx('#160c1c')
put('pt2',q)
q=sky16('#1c2c5a','#e87a5a'); rc(q,0,15,11,15,'#3a3040'); [rc(q,7-k//2,8+k//2,11+k,11+k,'#8a7a70') for k in range(5)]; rc(q,7,8,5,10,'#d8c0a0'); rc(q,6,9,4,4,'#5a4a5a'); rc(q,2,3,6,11,'#241a2c'); rc(q,1,4,4,7,'#2c4a3a'); rc(q,12,12,3,3,'#ffffff'); put('pt3',q)
q=sky16('#c8883a','#8a4a24'); rc(q,6,10,9,14,'#e0a050'); rc(q,5,11,10,13,'#e0a050'); rc(q,7,9,11,12,'#5a2a14'); rc(q,8,8,2,9,'#5a3018'); rc(q,7,9,1,2,'#3a1c0c'); rc(q,3,3,4,6,'#fff0c0'); rc(q,4,4,4,4,'#fff0c0'); rc(q,13,13,6,8,'#fff0c0'); put('pt4',q)
q=sky16('#3a4a5a','#5a6a70'); [q.__setitem__((slice(y0,y0+2),x0),hx('#9ab8d0')) for x0,y0 in((1,1),(4,4),(7,0),(11,3),(14,1),(2,8),(13,8),(15,5),(9,6))]; rc(q,0,15,13,15,'#2a3a34'); rc(q,7,8,9,12,'#1c2434'); rc(q,7,8,7,8,'#b88868'); rc(q,7,8,6,6,'#2a1a14'); put('pt5',q)
# --- Bulleya: prison brick, pale garden, glazed Punjab tiles, thin old brick, ochre plaster, dance yard floor, star floor, sandstone road, shrine marble, green glazed dome
def grid32(base,line,bs,f=.05):
    a=np.zeros((16,16,3))+hx(base); a*=(1+R.uniform(-f,f,(16,16,1)))
    return a
def thinbrick(cols,mort):
    a=np.zeros((16,16,3))+hx(mort)
    for r_ in range(5):
        for k in range(-1,3):
            x0=k*8+(4 if r_%2 else 0); a[r_*3+1:r_*3+3,max(0,x0):max(0,x0+7)]=hx(R.choice(cols))*(1+R.uniform(-.06,.06))
    return a
def bigbrick(cols,mort,crack=None):
    a=np.zeros((16,16,3))+hx(mort)
    for r_ in range(2):
        for k in range(-1,3):
            x0=k*8+(4 if r_%2 else 0); q_=hx(R.choice(cols)); s0,s1=max(0,x0),max(0,x0+7)
            if s1>s0: a[r_*8:r_*8+7,s0:s1]=q_*(1+R.uniform(-.07,.07,(7,s1-s0,1))[:, :a[r_*8:r_*8+7,s0:s1].shape[1]]); a[r_*8,s0:s1]*=1.18; a[r_*8+6,s0:s1]*=.80
    if crack:
        y_=3
        for x_ in range(2,14): y_=int(np.clip(y_+R.integers(-1,3),1,14)); a[y_,x_]=hx(crack)
    return a
put('jbrk',bigbrick(['#48566e','#414e66','#526079'],'#232b3a')); put('jbrc',bigbrick(['#46546a','#3f4c60','#4f6b62'],'#222a36','#161c26'))
leaves(['#c9cec8','#b8bfb8','#dadfd8','#a5ada6'],'pale_leaves',.17); q=np.zeros((16,16,3))
for x in range(16): q[:,x]=hx(['#8d8783','#7a7470','#9a948f','#6c6663'][(x*7//3)%4])*(1+R.uniform(-.07,.07,(16,1)))
put('plog',q); put('pgrs',blur(noise(['#a9b0a9','#9aa29b','#bcc3bb','#8d958f']))); q=np.array(blur(noise(['#b9c0b9','#a8b0a9','#cdd3cc'])))
for x in range(0,16,3): q[:,x]*=.84
put('pmos',q)
def eyeb(p):
    for y in range(6,16): p(7,y,'#8d9790'); p(8,y,'#a5aea6') if y>9 else None
    for x,y in((5,5),(6,3),(7,2),(8,2),(9,3),(10,5),(9,7),(6,7),(7,8),(8,8),(5,4),(10,4),(5,6),(10,6)): p(x,y,'#d5dad4')
    for x in(6,7,8,9):
        for y in(4,5,6): p(x,y,'#ff9a2a' if (x in(7,8) and y==5) else '#ffb85a')
plant('eyeb',eyeb)
def tile32(bg,lines,flower,mid,kind):
    a=np.zeros((16,16,3))+hx(bg); a*=(1+R.uniform(-.04,.04,(16,16,1)))
    for y in range(16):
        for x in range(16):
            u,v=x-7.5,y-7.5; d=abs(u)+abs(v); m=max(abs(u),abs(v))
            if kind==0:                                   # white flower on cobalt
                if d<2.2: a[y,x]=hx(mid)
                elif abs(u)<1 and abs(v)<6 or abs(v)<1 and abs(u)<6 or (abs(abs(u)-abs(v))<.6 and m<4.6): a[y,x]=hx(flower)
                elif d>12.6: a[y,x]=hx(lines)
            elif kind==1:                                 # star in turquoise
                if (m<4.1 or d<6.2) and not(m<2.6 and d<4): a[y,x]=hx(flower)
                if d<2.1: a[y,x]=hx(mid)
                if abs(d-9.5)<.8: a[y,x]=hx(lines)
            elif kind==2:                                 # blue vine on white
                if abs(v-3.6*np.sin(x*.8))<1.0: a[y,x]=hx(lines)
                elif (x%8,y) in((2,3),(3,3),(2,2),(3,2),(6,12),(7,12),(6,11),(7,11)): a[y,x]=hx(flower)
            else:                                         # border of points
                k=abs((x%8)-3.5)
                a[y,x]=hx(flower) if y>4+k*2 and y<14 else a[y,x]
                if y in(0,1,15): a[y,x]=hx(lines)
                if y in(9,10) and k<1: a[y,x]=hx(mid)
    if kind!=3: a[0]*=.86; a[:,0]*=.86
    return a
put('ksA',tile32('#1d3fa8','#38c4d8','#f4f8ff','#ffcf4a',0)); put('ksB',tile32('#12a0a8','#0c5a94','#e8fbff','#ffd460',1)); put('ksC',tile32('#eef4f6','#2458c0','#1aa8b0','#ffcf4a',2)); put('ksD',tile32('#f2c23a','#1d3fa8','#16989e','#ffffff',3))
put('lkhA',thinbrick(['#c4744a','#b86640','#d08656','#a95a38'],'#8c5a3c')); put('lkhB',thinbrick(['#9c4c34','#8c402c','#a85a3e'],'#5e3022'))
put('ochr',blur(noise(['#eab25c','#e2a64c','#f0be6e','#d99a42']))); q=np.array(blur(noise(['#f6dca4','#f0d296','#fae6b8']))); q[0:2]*=.86; q[13:15]=hx('#c8843a'); q[15]*=.8; put('ochB',q)
q=np.array(blur(noise(['#a81c24','#b4242c','#98161e']))); q[0]=q[:,0]=hx('#d89a3a'); q[7:9,7:9]=hx('#ffcf60'); put('dhfA',q)
q=np.array(blur(noise(['#1c1016','#24141c','#160c12']))); q[0]=q[:,0]=hx('#7a4a22')
for x,y in((4,4),(11,4),(4,11),(11,11),(7,7),(8,8),(7,8),(8,7)): q[y,x]=hx('#d89a3a')
put('dhfB',q); q=np.array(blur(noise(['#e0a23c','#eab04a','#d0902c'])))
for y in range(16):
    for x in range(16):
        d=abs(x-7.5)+abs(y-7.5)
        if 4.5<d<6.5: q[y,x]=hx('#8c1c20')
        if d<2: q[y,x]=hx('#fff0b8')
put('dhfC',q)
q=np.array(blur(noise(['#0c1024','#10142c','#090c1c']))); q[0]=q[:,0]=hx('#2c3464'); q[3,11]=q[11,4]=hx('#c8d4ff'); q[7,7]=hx('#7a88c8'); put('stfA',q)
q=np.array(blur(noise(['#d8b060','#e4c078','#c89c48']))); q[0]*=.7; q[15]*=.7; q[6:10]=hx('#1a2048'); q[7:9,2:14:4]=hx('#ffe6a0'); put('stfB',q)
q=np.array(blur(noise(['#f0c890','#e8bc80','#f6d4a2','#e2b274']))); q[0]*=.80; q[:,0]*=.80; q[1]*=1.06; put('rdsA',q)
q=np.array(blur(noise(['#e6b676','#dcaa68','#eec488']))); q[2:4]=hx('#a8602c'); q[12:14]=hx('#a8602c')
for x in range(16):
    k=abs((x%8)-3.5); q[5+int(k):11-int(k),x]=hx('#c8743a')
put('rdsB',q)
q=np.zeros((16,16,3))+hx('#0e8a6a')
for y in range(16):
    for x in range(16): k=abs((x%8)-3.5)+((y+ (0 if (x//8)%2 else 4))%8); q[y,x]=hx('#0a6a54') if k>8.4 else hx('#25b890') if k<3 else hx('#129a78')
q*=(1+R.uniform(-.05,.05,(16,16,1))); put('grdm',q)
q=np.array(blur(noise(['#f6f2ea','#fbf8f2','#efe9de']))); q[0]*=.90; q[:,0]*=.93; put('wshr',q); q=np.array(q); q[1:3]=hx('#e8b84a'); q[13:15]=hx('#e8b84a')
for x in range(16):
    k=abs((x%8)-3.5); q[4+int(k):12-int(k),x]=hx('#18907a') if k<3 else q[4+int(k):12-int(k),x]
put('wshc',q)
# ---- For A Reason: golden rain tree, museum, tractor, mirror palace, notebook, note blocks, splashed walls, record, terrace
leaves(['#ffd21e','#ffe04a','#f7bd12','#fff08a'],'amal_leaves',.20); leaves(['#a9c936','#ffd83a','#8fb52c','#ffe468'],'amalg_leaves',.18)
def J_(q,k=.04): return np.clip(q*(1+R.uniform(-k,k,(16,16,1))),0,255)
q=np.zeros((16,16,3))
for y in range(16):
    for x in range(16): a,b=abs(x-7.5),abs(y-7.5); d=a+b; q[y,x]=hx('#2aa27c') if 4.2<d<5.8 or (a<1 and b<2.6) else hx('#d8b050') if d>14 else hx('#17815f') if d<3.4 else hx('#0d5f47')
put('emwA',J_(q)); q=np.array(blur(noise(['#0a4636','#0c4d3b','#093f31']))); q[0:2]=hx('#d8b050'); q[2]=hx('#063024'); q[13:15,3:13]*=.8; q[4:13,3]=hx('#0f5c46'); q[4,3:13]=hx('#0f5c46'); q[4:13,12]=hx('#063024'); q[12,3:13]=hx('#063024'); put('emwB',J_(q))
q=np.array(blur(noise(['#f0eadc','#f7f2e6','#e8e0d0']))); [q.__setitem__((i,(i*3+4)%16),hx('#cfc2a8')) for i in range(16)]; q[0]*=.86; q[:,0]*=.9; put('mflA',q)
q=np.array(blur(noise(['#0f6a50','#14785b','#0c5c45']))); [q.__setitem__((i,(i*2+9)%16),hx('#6fd0ac')) for i in range(16)]; q[0]*=.7; q[:,0]*=.8; put('mflB',q)
q=np.array([[mix('#2f86e6','#1553b4',min(1,y/13)) for x in range(16)] for y in range(16)]); q[1:3]=hx('#a9d6ff'); q[14:]=hx('#0c3a86'); put('trcB',J_(q,.02))
q=np.array([[mix('#fffaf0','#e6dcc8',y/15) for x in range(16)] for y in range(16)]); q[1:3]=hx('#ffffff'); q[6:9]=hx('#e2402c'); put('trcW',J_(q,.02))
q=np.array([[hx('#20242c') if x%3 else hx('#aeb8c6') for x in range(16)] for y in range(16)]); q[0:2]=hx('#d8e0ea'); q[14:]=hx('#8a94a2'); put('trcG',J_(q,.03))
q=np.array(noise(['#1c1d22','#22242a','#17181c'])); [q.__setitem__((y,x),hx('#34373f')) for y in range(16) for x in range(16) if (x+y//2)%6<2]; put('tyre',q); q=np.array([[mix('#ffb42a','#e06a14',y/15) for x in range(16)] for y in range(16)]); q[0:2]=hx('#ffe08a'); put('rimO',J_(q,.03))
def msh(nm,a,b,c,g):
    q=np.zeros((16,16,3))
    for y in range(16):
        for x in range(16):
            u,v=(x+y)%8,(x-y)%8; q[y,x]=hx(g) if u==0 or v==0 else mix(a,b,((x//4*5+y//4*3+(u>4)+(v>4)*2)%7)/6) if (x//4+y//4)%3 else mix(b,c,((u*3+v)%5)/4)
    put(nm,q)
msh('mshA','#eef3fb','#a9b9d6','#ffffff','#d8a84c'); msh('mshB','#ffe6ee','#c99ab6','#ffffff','#e6bc66'); msh('mshL','#ffe9b8','#ffcf7a','#ffffff','#fff2cc')
q=np.zeros((16,16,3))
for y in range(16):
    for x in range(16): a,b=abs(x-7.5),abs(y-7.5); q[y,x]=hx('#d8a84c') if max(a,b)>7 else hx('#f6d8e2') if a+b<4 else hx('#c4889e') if a+b<6 else hx('#efe6ea')
put('mshC',J_(q,.02))
def ppl(nm,line=None,mar=None,frame=False,hatch=False,bg='#fbf3df'):
    q=np.array(blur(noise([bg,'#fff9ea','#f6ecd4'])))
    if line: q[12:14]=hx(line)
    if mar: q[:,7:9]=hx(mar)
    if hatch: [q.__setitem__((y,x),hx('#7a86a8')) for y in range(16) for x in range(16) if (x+y)%5==0]
    if frame: q[0]=q[15]=hx('#1d2440'); q[:,0]=q[:,15]=hx('#1d2440'); q[1,2:9]=hx('#6b769a')
    put(nm,q)
ppl('pplP'); ppl('pplA','#8fb8ea'); ppl('pplM','#8fb8ea','#ee6a6a'); ppl('inkE',frame=True); ppl('inkH',frame=True,hatch=True)
q=np.array(noise(['#1b2344','#212a50','#161d3a'])); q[0]=hx('#33407a'); put('inkD',q); q=np.array(blur(noise(['#7f9fe0','#93b1ec','#6d8dd2']))); q[0]=q[15]=hx('#1d2440'); q[:,0]=q[:,15]=hx('#1d2440'); put('inkB',q)
q=np.array(noise(['#fbf3df','#fff9ea','#e9e0ca'])); al=(R.random((16,16))>.16).astype(int); [q.__setitem__((y,x),hx('#1d2440')) for y in range(16) for x in range(16) if (x*x+y*5)%7==0 or (x*3+y*y)%11==0]; put('ink_leaves',q,al)
NOT_=['0000000000000000','0000000000000000','0000001111111000','0000001111111000','0000001000001000','0000001000001000','0000001000001000','0000001000001000','0000111000111000','0001111001111000','0001111001111000','0000110000110000','0000000000000000']
def nb(nm,bg,fr,ink,k=.05):
    q=np.array(blur(noise([bg,bg,fr]))); q[0]=q[15]=hx(fr); q[:,0]=q[:,15]=hx(fr); q[1:3,1:15]*=1.06
    for y,row in enumerate(NOT_):
        for x,v in enumerate(row):
            if v=='1': q[y+1,x]=hx(ink)
    put(nm,np.clip(q,0,255))
nb('nblk','#7a4a2c','#3e2414','#ffd86a'); nb('nblC','#28c8f0','#0e7fb0','#ffffff'); nb('nblV','#b05cff','#6a26c0','#ffffff'); nb('nblP','#ff5aa8','#b82472','#ffffff')
def spl(nm,cs,n=5):
    q=np.array(blur(noise(['#fffdf6','#f6f1e6','#ffffff'])))
    for i in range(n):
        c=hx(cs[i%len(cs)]); x0,y0,r_=R.integers(1,15),R.integers(1,15),R.uniform(1.6,3.9)
        for y in range(16):
            for x in range(16):
                if (x-x0)**2+(y-y0)**2<r_*r_ or (abs(x-x0)<1 and 0<y-y0<r_*2): q[y,x]=c
    put(nm,J_(q,.03))
spl('spl1',['#ff2f8a','#ffc21a','#28b8e8']); spl('spl2',['#8a3af0','#2fd07a','#ff7a1a']); spl('spl3',['#ff2f8a','#8a3af0','#28b8e8','#ffc21a'],8)
q=np.array([[hx('#15101f') if y%4 else hx('#5b3fa0') for x in range(16)] for y in range(16)]); q[5]=hx('#2a1c48'); put('grvV',J_(q,.05)); q=np.array([[hx('#0f1626') if y%4 else hx('#2a86b0') for x in range(16)] for y in range(16)]); q[9]=hx('#16304a'); put('grvC',J_(q,.05))
q=np.zeros((16,16,3))
for y in range(16):
    for x in range(16): a,b=abs(x-7.5),abs(y-7.5); q[y,x]=hx('#a83a2a') if (a+b<7 and a+b>4.6) or (a<1.2 and b<3) or (b<1.2 and a<3) else hx('#e7d6bd') if max(a,b)<7 else hx('#c9a987')
put('trlm',J_(q,.04))
# Ik Tera (2026-12-31)
def tulips34(c1,c2,c3):
    def f(p):
        for cx,h in((3,9),(8,13),(12,8)):
            for k in range(h-4): p(cx,15-k,'#3f8a34' if k%2 else '#4f9e40')
            p(cx-1,14,'#5cb04a'); p(cx-1,13,'#5cb04a'); p(cx+1,13,'#4a9638'); p(cx+1,12,'#4a9638'); y=15-h
            for x in(-1,0,1):
                for q in range(1,5): p(cx+x,y+q,c2 if x==1 else c1)
            p(cx-2,y+2,c1); p(cx-2,y+3,c1); p(cx+2,y+2,c2); p(cx+2,y+3,c2); p(cx-1,y,c3); p(cx+1,y,c1); p(cx-1,y+2,c3)
    return f
for k_,c_ in(('tulR',('#e02038','#b81028','#ff6a6a')),('tulP',('#ff6aa8','#e0488a','#ffb4d4')),('tulW',('#fff8f0','#e6d8dc','#ffffff')),('tulY',('#ffc81e','#f0a010','#ffe890')),('tulV',('#9a4ae0','#7a30c0','#c89aff')),('tulO',('#ff8a2a','#e06a12','#ffc07a'))): plant(k_,tulips34(*c_))
a_=noise(['#c8281e','#b82018','#d83a2a','#a81a14']); 
for x_,y_,w_ in((1,1,4),(9,0,3),(5,7,4),(12,7,4),(1,11,3),(9,12,4)): a_[y_:y_+w_-1,x_:x_+w_]=noise(['#fff4e4','#f0dcc8','#ffffff'])[y_:y_+w_-1,x_:x_+w_]
put('rshrc',a_)                                                                   # giant red mushroom of the dark forest: cap and stem
b_=noise(['#e8dcc4','#d8c8ac','#f4ead6']); b_[:,[2,3,7,11,12]]*=.90; put('rshrs',b_)
N=16; RW=128; assert len(T)<=RW*16,'the sheet is full: make RW bigger'          # rows of 16 blocks; eng.py reads the height by itself
sheet=np.zeros((RW*16,256,4),np.uint8); idx={}
for i,(k,v) in enumerate(T.items()): sheet[(i//16)*16:(i//16)*16+16,(i%16)*16:(i%16)*16+16]=v; idx[k]=i
# fill colours under see-through pixels so edges stay clean
Image.fromarray(sheet).save('atlas.png'); json.dump(idx,open('atlas.json','w')); Image.fromarray(sheet).resize((1024,RW*64),0).save('atlas_big.png'); print(len(T),'textures of',RW*16)
NS=np.zeros((RW*16,256,4),np.uint8)
for i,(k,v) in enumerate(T.items()):
    h=(v[...,:3].astype(float)@np.array([.3,.59,.11]))/255; h=(h-h.mean())/max(.05,h.std()*2.2); g_x=(np.roll(h,-1,1)-np.roll(h,1,1))*.5; g_y=(np.roll(h,-1,0)-np.roll(h,1,0))*.5; n_=np.stack([-g_x*.55,g_y*.55,np.ones((16,16))],-1); n_/=np.linalg.norm(n_,axis=-1,keepdims=True); NS[(i//16)*16:(i//16)*16+16,(i%16)*16:(i%16)*16+16]=np.concatenate([(n_*.5+.5)*255,np.clip(150+70*h,40,255)[...,None]],-1)
Image.fromarray(NS).save('atlas_n.png')
