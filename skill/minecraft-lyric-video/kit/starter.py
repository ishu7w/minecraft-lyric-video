# SONG FILE: <song>, from-to in the song. Seven parts. This starter is a tiny film that really builds (3 worlds, 6 s): replace what is in each part, keep the order.
# Every helper with its inputs: api.md. How something was used in a real film: grep -n "name(" ~/.claude/skills/minecraft-lyric-video/kit/song-example-25.txt | cut -c1-300
for q_ in ('stage','worlds','fly','worlds8','worlds9','fx',*('worlds%d'%i for i in range(10,27)),'acts','helpers'): exec(compile(open(q_+'.py').read(),q_+'.py','exec'))
# 1. LENGTH, BEAT, CHANGES (video seconds, on drum hits; part.py prints them). F_ puts a time on a whole frame. HF = half a picture before a change
F_=lambda t:round(t*30)/30; e_=1e-3; HF=.5/FPS
CH=[0]+[F_(t) for t in (2.0,4.0)]; T1,T2=CH[1:]; FR=180                               # FR = frames at 30 fps
cyf=lambda t:0.0; C=lambda t:V3((PX,cyf(t),0)); cy=cyf                                 # where the couple is (y); ZB=height of the ground under them
start(FR,.5,0,CH,[(0,0),(99,0)],styles=[('cut','cut'),('grow','grow')]); cy=cyf; C=lambda t:V3((PX,cyf(t),0)); late_worlds()
for w_,q_ in((WD[1],.34),): w_.q=q_                                                    # how much of a mirror the floors are
# 2. SETS (own worlds go into worldsNN.py: near, middle and far layers, patterned floor, light, something that moves)
def meadow(w,leaf,flower):
    r=random.Random(5); H=ground(w,-34,35,-12,46,lambda x,y:int(max(0,(y-14)*.16+1.5*nz(x,y,.12))) if abs(x)>4 or y>14 else 0,'grass_top',deco=lambda x,y,h:r.choice(flower) if r.random()<.10 and abs(x)>2 else None)
    for x,y in((-9,9),(10,12),(-15,20),(17,24),(4,30),(-6,34)): tree(w.W,x,y,H[(x,y)],leaf,r.randint(5,8),r)
    fall(w,['#ffb0d0','#ffffff'],160,(-9,10,-3,16,0,9),size=.13); emit(w)
S_('one',lambda:meadow(WD[0],'cherry',('tall_grass','cornflower'))); S_('two',lambda:meadow(WD[1],'oak',('tall_grass','dandelion') if 'dandelion' in IDX else ('tall_grass',))); S_('three',lambda:meadow(WD[2],'cherry',('tall_grass',)))
# 3. SKY, one row for each world: horizon, top, sun colour, sun strength, sun from, haze, soft light, its colour, ambient, rim colour, rim strength
olda=set(bpy.data.actions); DAY=('#b4e4ff','#35a0f0','#ffe8ac',4.5,(-.45,-.52,.62),.0042,95,'#fff3dc','#a89a72','#ffe28c',240); DUSK=('#ffbe90','#8e84d6','#ffd8bc',1.7,(-.5,-.35,.50),.0046,100,'#fff0e2','#8a7268','#ffc8a0',230)
NIGHT=('#2a3a80','#080c2e','#c2ceff',.8,(-.40,-.45,.72),.0036,105,'#fff0de','#2c3870','#ffbe60',320)
sky([DAY,DUSK,NIGHT]); HC_=[T1]; hold_cuts([a for a in bpy.data.actions if a not in olda],HC_)      # HC_ = the hard changes (both sides look the same there)
# 4. PEOPLE: clothes, places, poses. Faces to the lens: yaw 0 looks at the camera (-y). Outfit names: end of api.md
oldp=set(bpy.data.actions); boy,girl=Person('boy'),Person('girl')
for b_,g_,a,b in (('rswg','rswg',-9,T1),('rfrm','rfrm',T1,T2),('rneo','rneo',T2,999)): boy.dress(b_,a,b,True,True); girl.dress(g_,a,b,True,True)
WIND=lambda t:.8; NOBLINK=lambda who,t:t<.5
def place(who,t): sg=-1 if who=='boy' else 1; return (PX+sg*.50,.02,0),-sg*26                      # ((x,y,z),yaw)
def Pb(t): s_=sin(t*2); return dict(STD,armR=(-16,-24,0),elbR=(-30,0,0),armL=(-10,10,0),elbL=(-20,0,0),body=(3,0,2*s_),head=(-3,0,5*s_))
def Pg(t): s_=sin(t*2.4+1); return dict(STD,armL=(-14,18,0),elbL=(-34,0,0),armR=(-14,-20,0),elbR=(-30,0,0),body=(2,0,3*s_),head=(-4,0,6*s_))
ov('boy',-1,DUR+1,.001,Pb); ov('girl',-1,DUR+1,.001,Pg)                                             # one line per scene: from T-.002 to next T-.003
animate(); sparkle(girl,[(-1,DUR+1)]); hold_cuts([a for a in bpy.data.actions if a not in oldp],HC_)
# 5. MOVING THINGS (hits land on drums)
oldm=set(bpy.data.actions)
for t_ in(1.0,3.0,5.0): burst(t_,(PX,-.3,1.0),['#ffe08a','#ffffff','#ff8ab8'],140,2.2,.035,.4,.8,2.4,int(t_*100)); stamp32(t_,PX,0,'#ffd86a',3.4,.55,.04)
hold_cuts([a for a in bpy.data.actions if a not in oldm],HC_)
# 6. CAMERA: (time, place, looks at, lens, lean, how it gets there: glide hit rush whip line cut). Places are measured from the couple; W3(x,y,z) = fixed in the world
PASS=[]                                                                                             # (from,to) when the camera may touch things
KEYS=[(-.4,(0,-2.3,1.7),(0,0,1.6),18.5,0,0),(0,(0,-2.3,1.7),(0,0,1.6),18.5,0,'line'),(.8,(-.5,-5.2,1.1),(0,1,2.2),18.5,-4,'hit'),(T1-HF,(.2,-3.4,1.5),(0,.6,1.7),18.5,2,'whip'),
 (T1,(.2,-3.4,1.5),(0,.6,1.7),18.5,2,'cut'),(2.9,(1.2,-4.6,.8),(0,1,2.1),18.5,4,'hit'),(3.8,(.4,-4.2,1.0),(0,1,2.0),18.5,1,'glide'),(4.8,(-1.0,-4.9,.9),(0,1.4,2.3),18.5,-4,'whip'),(DUR,(0,-3.6,1.3),(0,.8,1.9),18.5,0,'glide'),(DUR+.4,(0,-3.6,1.3),(0,.8,1.9),18.5,0,'line')]
fly(KEYS,shakes=((1.0,.03),(3.0,.03),(5.0,.03)))
veil(T1,'#ffe6c0',2.0,.08,.10,.97)                                                                  # one way to hide a change; others: cover, shutter, sweep, lensring, pageturn, lensob (api.md, camera.md)
hold_cuts([a for a in bpy.data.actions if a not in oldm|olda|oldp],[]); calm_rim()
# 7. WORDS. LY = the given lines (lyrics.txt), Z(line,(word,second),...) picks words. LINE(words,99,gone at,looked at from the camera of time t,right,up,distance,share of the width)
LY=[l.upper().replace(',','').split() for l in open('lyrics.txt') if l.strip()]
r_=LINE(Z(0,(0,.30)),99,T1-HF,1.2,0,.60,4.8,.80,ent='drop',front='gd:gold',back='navy_wool',em=1.3); hung(r_,.30,T1-HF,6.6)       # hangs on cords
FL(Z(0,(1,2.30)),T2-HF,3.2,-.62,.70,ent='rise',front='white',back='curt',em=1.2)                                                     # stands on the floor
LINE(Z(0,(2,4.30)),99,DUR+1,5.2,0,.62,4.8,.80,ent='pop',front='gd:ruby',back='white',em=1.3)
neontag(MARK,.16,'#ffd24a','#ff4ad0',(PX-2.3,12.0,4.3),T2,DUR+1)                                                                  # the watermark, readable for 2-3 s
snapcuts(CH[1:]); swaying(); check_words(); finish_film()
