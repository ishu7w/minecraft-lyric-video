# skins: face, hair and the outfits (x left-right, y front=0, z up)
def sh(c,k): c=c.lstrip('#'); return '#%02x%02x%02x'%tuple(max(0,min(255,int(int(c[i:i+2],16)*k))) for i in (0,2,4))
SB,SG='#d8a27c','#f3cdb2'
def face(rows,pal,skin):
    def f(x,y,z):
        if y==0: return pal[rows[7-z][x]]
        return skin if z<6 else pal['H']
    return f
HB,HG='#33221a','#7a3a22'
LID={'boy':SB,'girl':SG}
FACE={'boy':face(['HHHHHHHH','HHHHHHHH','HSSSSSSH','SBBSSBBS','SWESSEWS','SWeSSeWS','DSSMMSSD','DDSSSSDD'],{'H':HB,'S':SB,'B':'#4a3022','W':'#ffffff','E':'#2c5a44','e':'#5fae84','M':'#a4523f','D':'#cc946e'},SB),
 'girl':face(['HHHHHHHH','HHHHHHHH','HSSSSSSH','SSSSSSSS','SWESSEWS','SWeSSeWS','SPSSSSPS','DSSSSSSD'],{'H':HG,'S':SG,'L':'#5a2c1c','W':'#ffffff','E':'#4a3a9c','e':'#8a7ce8','R':'#d4506a','P':'#f4a6a0','D':'#ecc0a4'},SG)}
def hb(x,y,z):       # boy: textured swept hair
    c=('#33221a','#46301f','#2a1b14','#553a26')[(x*3+y*5+z*2)%4]
    if z>=6: return c
    if y==0: return c if (z==5 and x in(0,1,2,3,6,7)) or (z==4 and x in(0,7)) else None
    if y>=5: return c if z>=1+(x%2) else None
    return c if z>=3+(y<3) else None
def hg(x,y,z):       # girl: long side-swept hair
    c=('#7a3a22','#8e4829','#693019','#a0552f')[(x*2+y*3+z)%4]
    if z>=6: return c
    if y==0: return c if (z==5 and x!=3) or x in(0,7) else None
    return c if y>=2 or z>=1 else c
FACE['boy_hair']=hb; FACE['girl_hair']=hg
none=lambda x,y,z:None
def longhair(l=7,c0=('#7a3a22','#8e4829','#693019','#a0552f')):
    V={(x,y,z):c0[(x+z*3)%4] for x in (0,7) for y in (-4,-3) for z in range(-5,1)}
    for z in range(-l,1):
        for x in range(0,8):
            if z<-l+2 and x in(0,7): continue
            for y in (0,1): V[(x,y,z)]=c0[(x*2+z*3+y)%4]
    return ('hair',V,(4,0,0),(0,0,0))       # hangs on its own joint, so it can blow in the wind
def cloth(c,fold=.10): return lambda x,y,z: sh(c,1+fold*(((x*3+z)%5)-2)/2-.012*(11-z))
def knit(c): return lambda x,y,z: sh(c,1.05 if (x+z)%2 else .92)
OUTFITS={'boy':{},'girl':{}}
def hands(sleeve,skin,cuff=None): return lambda x,y,z: skin if z<2 else (cuff if cuff and z==2 else sleeve(x,y,z))
def shoes(leg,shoe,sole='#e8e4dc',h=2): return lambda x,y,z: sole if z==0 else shoe if z<=h else leg(x,y,z)
# ---- boy: casual (denim jacket, cream hoodie) ----
D_=cloth('#4a6a96'); HO=knit('#ece4d4'); J_=cloth('#3a3f4c')
OUTFITS['boy']['casual']=dict(body=lambda x,y,z:'#c8bca8' if y==0 and x in(3,4) and z in(8,9,10) and (x+z)%2 else HO(x,y,z),
 bodyO=lambda x,y,z:None if y==0 and x in(3,4) or (y==0 and x in(2,5) and z>9) else ('#35507a' if z==0 or (y==0 and x in(2,5)) else '#e0b060' if y==0 and x in(1,6) and z in(4,8) else '#3f5c88' if y==0 and z in(7,) else D_(x,y,z)),
 arm=hands(HO,SB),armO=lambda x,y,z:None if z<3 else '#35507a' if z==3 else D_(x,y,z),leg=shoes(J_,'#f4f4f4'),legO=lambda x,y,z:'#d84a3a' if z==2 and x==3 else sh('#3a3f4c',1.12) if z==3 else None,
 extra=lambda:[('body',{(x,y,z):sh('#ece4d4',.96+.05*((x+z)%2)) for x in range(8) for y in range(3) for z in range(2) if not(1<=x<=6 and y==0)},(4,0,0),(0,.6,10.7))])
# ---- boy: classic (long wool coat, turtleneck, scarf) ----
C_=cloth('#3c4048'); TN=knit('#e6dcc8'); TR=cloth('#2a2f3e')
OUTFITS['boy']['classic']=dict(body=TN,bodyO=lambda x,y,z:None if y==0 and x in(3,4) and z<10 else ('#53585f' if y==0 and x in(2,5) and z>4 else '#1c1e24' if y==0 and x==5 and z in(2,) else C_(x,y,z)),
 arm=hands(C_,SB,'#2c2f36'),armO=lambda x,y,z:None if z<3 else '#2c2f36' if z==4 else C_(x,y,z),leg=shoes(TR,'#4a2e1e','#2a1a12',3),legO=lambda x,y,z:(None if y==0 and x==0 else C_(x,y,z+2)) if z>=5 else None,
 extra=lambda:[('body',{(x,y,z):('#9a2f34' if (x+z*2)%5 else '#c8a45a') for x in range(-1,9) for y in range(-1,5) for z in range(2) if x in(-1,8) or y in(-1,4)},(4,2,0),(0,0,10.6)),('body',{(x,0,z):('#9a2f34' if (z+x)%4 else '#c8a45a') for x in(0,1) for z in range(6)},(0,0,0),(1.2,-3.6,5.2))])
# ---- boy: fancy (black tuxedo) ----
X_=cloth('#191a22',.08); SHT=cloth('#f4f4f6',.03)
OUTFITS['boy']['fancy']=dict(body=lambda x,y,z:'#1b1c24' if y==0 and x in(3,4) and z in(3,) else '#d8dae2' if y==0 and x==3 and z in(5,7,9) else '#5a1626' if z<3 else SHT(x,y,z),
 bodyO=lambda x,y,z:None if y==0 and ((x in(3,4) and z>2) or (x in(2,5) and z>7)) else ('#3a3c4c' if y==0 and x in(1,6,2,5) and z>4 else '#f4f4f6' if y==0 and x==6 and z==8 else '#d8b050' if y==0 and x==4 and z==1 else X_(x,y,z)),
 arm=hands(X_,SB,'#f4f4f6'),armO=lambda x,y,z:None if z<3 else '#d8b050' if z==3 and x==3 and y==1 else X_(x,y,z),leg=shoes(X_,'#0e0e12','#0a0a0c',2),legO=lambda x,y,z:'#30323e' if x==3 and y in(1,2) and z>3 else None,
 extra=lambda:[('body',{**{(x,0,z):'#8a1c34' for x in(0,1,3,4) for z in range(3) if not(x in(1,3) and z in(0,2))},(2,0,1):'#5a1020',(2,-1,1):'#a82a44'},(2.5,0,0),(0,-3.2,9.2)),('body',{(0,0,0):'#d0304a',(1,0,0):'#d0304a',(0,0,1):'#e85068',(1,0,1):'#b0203a',(0,0,-1):'#3a7a44'},(0,0,0),(-3.4,-3.3,7.6))])
def skirt(z0,z1,fl,c,front=0):    # flares outwards towards the hem
    V={}
    for z in range(z0,z1,-1):
        k=int((z0-z)*fl); ring(V,z,-1-k,8+k,-1-k,4+k,c)
    return V
def ring(V,z,x0,x1,y0,y1,c):
    for x in range(x0,x1+1):
        for y in range(y0,y1+1):
            if (x in(x0,x1) or y in(y0,y1)) and not(x in(x0,x1) and y in(y0,y1) and x1-x0>10): V[(x,y,z)]=c(x,y,z) if callable(c) else c
# ---- girl: casual (knit sweater, plaid skirt) ----
SW=knit('#f2e8da'); PL=lambda x,y,z:'#f0e0c8' if x%4==0 and z%3==0 else '#7a2a34' if x%4==0 or z%3==0 else '#b0434c'; TI=cloth('#2c2630',.05)
OUTFITS['girl']['casual']=dict(body=lambda x,y,z:SW(x,y,z) if z>1 else '#b0434c',bodyO=lambda x,y,z:None if z<3 else ('#e0a0a8' if z==7 and (x+y)%2 else '#d8c8b0' if z==3 else SW(x,y,z)),arm=hands(SW,SG),armO=lambda x,y,z:None if z<3 else '#d8c8b0' if z==3 else '#e0a0a8' if z==7 and (x+y)%2 else SW(x,y,z),
 leg=shoes(TI,'#f4f0ec'),legO=lambda x,y,z:'#f2e8da' if 2<z<5 else None,extra=lambda:[longhair(7),('body',skirt(2,-4,.34,PL),(4,2,0),(0,0,0)),('head',{**{(x,0,z):'#c8384a' for x in(0,1,3,4) for z in range(3) if not(x in(1,3) and z in(0,2))},(2,0,1):'#8a1c2c'},(2.5,0,0),(2.2,-5.4,6.6))])
# ---- girl: classic (camel trench coat, beret) ----
TC=cloth('#c49a68'); 
OUTFITS['girl']['classic']=dict(body=lambda x,y,z:'#f6f0e6' if y==0 and x in(3,4) and z>8 else TC(x,y,z),bodyO=lambda x,y,z:None if y==0 and x in(3,4) and z>8 else ('#5a3820' if z==2 else '#e0c060' if False else '#a87c4c' if y==0 and (x in(2,5) and z>6) else '#3a2414' if y==0 and x in(2,5) and z in(4,6) else TC(x,y,z)),arm=hands(TC,SG,'#a87c4c'),armO=lambda x,y,z:None if z<3 else '#a87c4c' if z==4 else TC(x,y,z),
 leg=shoes(TI,'#3a2018','#20120c',4),legO=none,extra=lambda:[longhair(7),('body',skirt(2,-6,.25,lambda x,y,z:sh('#c49a68',(1.05 if x%3 else .88)-.01*(2-z)) if z>-5 else '#a87c4c'),(4,2,0),(0,0,0)),('body',{(0,0,0):'#e8c860',(1,0,0):'#e8c860',(0,0,1):'#e8c860',(1,0,1):'#e8c860'},(1,0,0),(0,-3.6,1.5)),
  ('head',{**{(x,y,0):'#8e1f30' for x in range(-1,9) for y in range(0,9)},**{(x,y,1):('#b02a3e' if (x+y)%3 else '#9e2438') for x in range(-2,9) for y in range(-1,9) if not(x in(-2,8) and y in(-1,8))},**{(x,y,2):'#b8324a' for x in range(0,7) for y in range(1,7)},(3,4,3):'#8e1f30'},(4,4,0),(-.4,.2,8))])
# ---- girl: fancy (evening gown, gold trim) ----
GN=cloth('#8a1530',.14); UP=lambda x,y,z:hg(x,y,z) if (z>=5 or y>=2) and not(y==0 and z<5) else None
def gown(x,y,z): return '#e2b858' if z==-11 else '#c89a40' if z==-9 and (x+y)%3==0 else sh('#8a1530',(1.16 if (x+y)%4==0 else .94 if (x+y)%4==2 else 1.03)-.008*(3-z))
OUTFITS['girl']['fancy']=dict(body=lambda x,y,z:SG if z>9 or (z==9 and y==0 and x in(3,4)) else GN(x,y,z),bodyO=lambda x,y,z:'#e2b858' if z in(3,) else '#e2b858' if z==9 and not(y==0 and x in(3,4)) else '#a81f40' if 3<z<9 and y==0 and (x+z)%4==0 else GN(x,y,z) if z<9 else None,arm=lambda x,y,z:SG if z>6 or z<0 else '#f4ecec',armO=lambda x,y,z:'#e2b858' if z==7 else '#fff6f4' if z<7 else ('#a81f40' if z in(9,10,11) else None),
 leg=shoes(lambda x,y,z:SG,'#e2b858','#c89a40',1),legO=none,hair=UP,extra=lambda:[('body',skirt(2,-12,.38,gown),(4,2,0),(0,0,0)),('head',{(x,y,z):('#7a3a22','#8e4829','#693019','#a0552f')[(x+y*2+z)%4] for x in range(4) for y in range(3) for z in range(4)},(2,0,0),(0,3.4,3.4)),('head',{(0,0,0):'#f6d8e0',(1,0,0):'#e88aa4',(0,0,1):'#e88aa4',(1,0,1):'#f6d8e0',(0,-1,0):'#ffe08a'},(0,0,0),(3.4,-3.4,5.4)),
  ('body',{(x,0,0 if 2<=x<=4 else 1):'#ffe08a' for x in range(0,7)}|{(3,0,-1):'#e83a5a'},(3.5,0,0),(0,-2.6,10.4))])

# ---- summer: white linen and a sky blue dress with a straw hat ----
LN=cloth('#f6f3ec',.05); CH=cloth('#c8b088'); BD=cloth('#6fb4ea',.08)
OUTFITS['boy']['summer']=dict(body=lambda x,y,z:SB if y==0 and x in(3,4) and z>8 else '#5a3a24' if z==0 else LN(x,y,z),bodyO=lambda x,y,z:None if y==0 and x in(3,4) and z>7 else '#d8d2c4' if y==0 and x==4 and z in(3,5) else '#dfe8f0' if y==0 and x in(5,6) and z in(7,8) else LN(x,y,z) if z>0 else None,arm=lambda x,y,z:SB if z<6 else LN(x,y,z),armO=lambda x,y,z:None if z<6 else '#e6e0d2' if z==6 else LN(x,y,z),leg=shoes(CH,'#7a4a2c','#e8dcc8',1),legO=lambda x,y,z:'#b89c74' if z==3 else None)
OUTFITS['girl']['summer']=dict(body=lambda x,y,z:SG if z>10 else BD(x,y,z),bodyO=lambda x,y,z:'#ffffff' if z==3 else None if z>10 else '#ffffff' if y==0 and x in(3,4) and z==9 else '#fff6d8' if (x*3+z*2+y)%11==0 else BD(x,y,z),arm=lambda x,y,z:SG,armO=lambda x,y,z:BD(x,y,z) if z>8 else '#ffffff' if z==8 else '#ffd86a' if z==2 and y==1 else None,leg=shoes(lambda x,y,z:SG,'#f4e4d0','#c89a60',1),legO=none,
 extra=lambda:[longhair(8),('body',skirt(2,-6,.36,lambda x,y,z:'#ffffff' if z==-5 else '#fff2a8' if (x*5+z*3+y*2)%17==0 else sh('#6fb4ea',1.08 if (x+y)%3 else .93)),(4,2,0),(0,0,0)),('head',{**{(x,y,0):('#e8cc88' if (x+y)%2 else '#dcbc74') for x in range(-3,11) for y in range(-3,11) if not(x in(-3,10) and y in(-3,10))},**{(x,y,1):'#e8607a' for x in range(0,8) for y in range(0,8)},**{(x,y,z):('#ecd494' if (x+y+z)%2 else '#dcbc74') for x in range(0,8) for y in range(0,8) for z in(2,3)}},(4,4,0),(0,.5,7.4))])
# ---- Indian festive wear, two colour sets ----
def kurta(c,trim,vest,vtrim,pant,stole=None):
    K=cloth(c,.07); VS=cloth(vest,.08)
    return dict(body=K,bodyO=lambda x,y,z:(trim if y==0 and x==4 and z%3==1 else VS(x,y,z)) if z>1 else (vtrim if z==1 else K(x,y,z)),arm=hands(K,SB,trim),armO=lambda x,y,z:trim if z==3 else K(x,y,z) if z>3 else None,leg=shoes(cloth(pant,.05),'#8a4a22','#e2b858',1),legO=lambda x,y,z:trim if z==5 else K(x,y,z) if z>5 else None,
     extra=lambda:[('body',{(x,y,z):vest if z else vtrim for x in range(8) for y in range(4) for z in(0,1) if (x in(0,1,6,7) or y in(0,3)) and not(y==0 and x in(3,4))},(4,2,0),(0,-.1,10.6))]+([('body',{(x,y,z):(vtrim if z in(-6,-5,9) or x==0 else stole if (z+y)%4 else sh(stole,1.15)) for x in(0,1) for y in(-1,4) for z in range(-6,12)}|{(x,y,12):stole for x in(0,1) for y in range(-1,5)},(1,2,0),(-2.9,0,.4))] if stole else []))
OUTFITS['boy']['kurta']=kurta('#1c7c86','#e8b84a','#8a2440','#f0c860','#f4ecdc'); OUTFITS['boy']['sherwani']=kurta('#f6eedc','#d8a83a','#f2e6cc','#e0b448','#f4ecdc','#b01c34')
def lehenga(c,gold,top,dup,z1,fl):
    CC=cloth(top,.1)
    def sk(x,y,z): return gold if z in(z1+1,z1+3) else sh(dup,1.0) if z==z1+2 and (x+y)%2 else gold if (x*3+y*3+z*5)%19==0 else sh(c,1.12 if (x+y)%4==0 else .92 if (x+y)%4==2 else 1.0)
    def dp(x,y,z): return gold if z in(-7,-6) or x==0 else sh(dup,1.08 if (z+y)%3 else .95)
    JW={(0,0,0):gold,(0,0,-1):dup}
    return dict(body=lambda x,y,z:SG if z>10 else CC(x,y,z),bodyO=lambda x,y,z:gold if z in(3,10) else None if z>10 else gold if (x*2+z*3+y)%9==0 else CC(x,y,z),arm=lambda x,y,z:SG,armO=lambda x,y,z:CC(x,y,z) if z>7 else gold if z in(7,) else ('#e83a5a' if z==4 else gold) if z in(3,4,5) else None,leg=shoes(lambda x,y,z:sh(c,.8),gold,gold,1),legO=none,
     extra=lambda:[longhair(9),('body',skirt(2,z1,fl,sk),(4,2,0),(0,0,0)),('body',{(x,y,z):dp(x,y,z) for x in(0,1,2) for y in(-1,4) for z in range(-7 if y==4 else 3,12)}|{(x,y,12):dup for x in(0,1,2) for y in range(-1,5)},(1.5,2,0),(2.6,0,.4)),('head',{(0,0,0):'#d01c3c'},(.5,.5,.5),(0,-4,4.6)),('head',{(0,0,0):gold,(0,0,1):gold,(0,0,-1):'#d01c3c'},(.5,.5,0),(0,-4.7,5.8)),('head',JW,(.5,.5,0),(4.4,-1.2,1.6)),('head',JW,(.5,.5,0),(-4.4,-1.2,1.6)),('body',{(x,0,0 if 1<=x<=4 else 1):gold for x in range(6)},(3,0,0),(0,-2.7,10.2))])
OUTFITS['girl']['kurta']=lehenga('#e8902c','#ffd86a','#d8541c','#e0407c',-9,.30); OUTFITS['girl']['sherwani']=lehenga('#b8142c','#f4c84e','#a01028','#e84a5c',-12,.42)
# ---- made-to-order clothes: pass colours, get an outfit ----
def ribbon(c,d,x=2.2,y=-5.4,z=6.6): return ('head',{**{(a,0,b):c for a in(0,1,3,4) for b in range(3) if not(a in(1,3) and b in(0,2))},(2,0,1):d},(2.5,0,0),(x,y,z))
def bloom(c,d,x=3.4,y=-5.3,z=5.4): return ('head',{(0,0,0):c,(1,0,1):c,(1,0,0):d,(0,0,1):d,(2,0,0):c,(1,0,2):c},(1,0,0),(x-.6,y,z-.6))
def strawhat(band,c='#e8cc88',d='#dcbc74'): return ('head',{**{(x,y,0):(c if (x+y)%2 else d) for x in range(-2,10) for y in range(-2,10) if not(x in(-2,9) and y in(-2,9))},**{(x,y,1):band for x in range(8) for y in range(8)},**{(x,y,z):(c if (x+y+z)%2 else d) for x in range(8) for y in range(8) for z in(2,3)}},(4,4,0),(0,.5,7.4))
def shirtb(c,pant,shoe,braces=None,pat=None,short=False,shorts=False,inner=None):
    S=cloth(c,.05); PN=cloth(pant); pt=(lambda x,y,z:(pat(x,y,z) if pat else None) or S(x,y,z))
    def leg(x,y,z): return SB if shorts and z<6 else PN(x,y,z)
    return dict(body=lambda x,y,z:SB if y==0 and x in(3,4) and z>9 else '#4a2e1c' if z==0 else (cloth(inner)(x,y,z) if inner and y==0 and x in(3,4) else pt(x,y,z)),bodyO=lambda x,y,z:braces if braces and x in(1,6) else None if (y==0 and x in(3,4)) or z==0 or (braces and z<9) else pt(x,y,z),
     arm=(lambda x,y,z:SB if z<7 else S(x,y,z)) if short else hands(S,SB),armO=lambda x,y,z:None if z<(7 if short else 5) else sh(c,.86) if z==(7 if short else 5) else pt(x,y,z),leg=shoes(leg,shoe),legO=lambda x,y,z:sh(pant,.86) if z==(6 if shorts else 3) else None)
def coatb(c,inner,pant,shoe,scarf=None,brass='#1c1e24',long=5):
    CO=cloth(c); IN=knit(inner)
    d=dict(body=IN,bodyO=lambda x,y,z:None if y==0 and x in(3,4) and z>3 else sh(c,1.25) if y==0 and x in(2,5) and z>4 else brass if y==0 and x==5 and z in(1,3) else CO(x,y,z),arm=hands(CO,SB,sh(c,.75)),armO=lambda x,y,z:None if z<3 else sh(c,.75) if z==4 else CO(x,y,z),leg=shoes(cloth(pant),shoe,sh(shoe,.6),3),legO=lambda x,y,z:(None if y==0 and x==0 else CO(x,y,z)) if z>=long else None)
    if scarf: d['extra']=lambda:[('body',{(x,y,z):(scarf[0] if (x+z*2)%4 else scarf[1]) for x in range(-1,9) for y in range(-1,5) for z in range(2) if x in(-1,8) or y in(-1,4)},(4,2,0),(0,0,10.6)),('body',{(x,0,z):(scarf[0] if (z+x)%3 else scarf[1]) for x in(0,1) for z in range(6)},(0,0,0),(1.2,-3.6,5.2))]
    return d
def jacketb(c,sleeve,trim,inner,pant,shoe):
    JC=cloth(c,.06); SL=cloth(sleeve,.05); IN=cloth(inner,.04)
    return dict(body=IN,bodyO=lambda x,y,z:trim if z in(0,1) else None if y==0 and x in(3,4) else trim if y==0 and (x,z) in((1,6),(1,7),(1,8),(0,8),(2,8),(0,6)) else JC(x,y,z),arm=hands(SL,SB,trim),armO=lambda x,y,z:None if z<2 else trim if z in(2,) else SL(x,y,z),leg=shoes(cloth(pant),shoe),legO=lambda x,y,z:'#e8b84a' if z==2 and x==3 else sh(pant,1.2) if z==3 else None,extra=lambda:[('body',{(x,y,0):trim for x in range(8) for y in range(4) if x in(0,7) or y in(0,3)},(4,2,0),(0,0,11.2))])
def suitb(c,lapel,shirt,tie,pant,shoe,pocket):
    SU=cloth(c,.05); SS_=cloth(shirt,.03)
    return dict(body=lambda x,y,z:tie if y==0 and x in(3,4) and 2<z<11 and (x==3 or z<9) else sh(c,.8) if z<3 else SS_(x,y,z),bodyO=lambda x,y,z:None if y==0 and ((x in(3,4) and z>2) or (x in(2,5) and z>8)) else lapel if y==0 and x in(2,5) and z>3 else pocket if y==0 and x==6 and z==8 else sh(c,.55) if y==0 and x==4 and z==2 else SU(x,y,z),arm=hands(SU,SB,shirt),armO=lambda x,y,z:None if z<3 else SU(x,y,z),leg=shoes(cloth(pant,.05),shoe,sh(shoe,.6),1),legO=none,extra=lambda:[('body',{(0,0,0):'#f4a6c0',(1,0,0):'#e87aa0',(0,0,1):'#ffd0de',(1,0,1):'#f4a6c0',(0,0,-1):'#4a8a4a'},(0,0,0),(-3.4,-3.3,7.6))])
def dressg(c,trim,z1,fl,sleeve,shoe,pat=None,top=None,belt=None,extra=None,hl=8):
    tp=top or c; TP=cloth(tp,.07); q=(lambda x,y,z,b:(pat(x,y,z) if pat else None) or b)
    def sk(x,y,z): return trim if z==z1+1 else q(x,y,z,sh(c,1.08 if (x+y)%3 else .92))
    return dict(body=lambda x,y,z:SG if z>10 else TP(x,y,z),bodyO=lambda x,y,z:(belt or trim) if z==3 else None if z>10 else trim if y==0 and x in(3,4) and z==9 else q(x,y,z,TP(x,y,z)),arm=(lambda x,y,z:SG) if sleeve<2 else hands(TP,SG),armO=lambda x,y,z:(q(x,y,z,TP(x,y,z)) if z>8 else trim if z==8 else None) if sleeve==1 else ((None if z<2 else trim if z==2 else TP(x,y,z)) if sleeve==2 else (TP(x,y,z) if z>10 else None)),
     leg=shoes(lambda x,y,z:SG,shoe,sh(shoe,.7),1),legO=none,extra=lambda:[longhair(hl),('body',skirt(2,z1,fl,sk),(4,2,0),(0,0,0))]+(extra() if extra else []))
def coatg(c,trim,z1,fl,leg,shoe,extra=None,inner='#f6f0e6',bh=4):
    TT=cloth(c,.06)
    return dict(body=lambda x,y,z:inner if y==0 and x in(3,4) and z>8 else TT(x,y,z),bodyO=lambda x,y,z:None if y==0 and x in(3,4) and z>8 else trim if (y==0 and x==4) or z==2 else TT(x,y,z),arm=hands(TT,SG,trim),armO=lambda x,y,z:None if z<3 else trim if z==3 else TT(x,y,z),leg=shoes(cloth(leg,.05),shoe,sh(shoe,.6),bh),legO=none,extra=lambda:[longhair(7),('body',skirt(2,z1,fl,lambda x,y,z:trim if z==z1+1 else sh(c,1.05 if x%3 else .9)),(4,2,0),(0,0,0))]+(extra() if extra else []))
B_,G_=OUTFITS['boy'],OUTFITS['girl']
B_['farm']=shirtb('#f4ecdc','#8a6a44','#5a3420',braces='#6a3c22'); G_['farm']=dressg('#fbf3e2','#e8a840',-9,.30,2,'#8a5a34',pat=lambda x,y,z:'#f0b84a' if (x*5+z*3+y*2)%19==0 else '#e07a5a' if (x*3+z*7+y)%31==0 else None,belt='#c8783c',extra=lambda:[ribbon('#e07a3c','#a8481c')])
B_['rain']=coatb('#2c4a7a','#e6dcc8','#2a2f3e','#3a2a20',brass='#e8c860'); G_['rain']=coatg('#ffc828','#e89c10',-5,.30,'#3a4468','#d8404a',extra=lambda:[('head',{**{(x,y,0):'#e89c10' for x in range(-1,9) for y in range(-1,9)},**{(x,y,z):'#ffc828' for x in range(8) for y in range(8) for z in(1,2)}},(4,4,0),(0,0,7.6))])
B_['simple']=kurta('#a8dcc4','#ffffff','#f6f2e6','#7ab89c','#fbf7ee'); G_['simple']=lehenga('#fdf8ee','#f0a0bc','#fdf8ee','#f05a90',-8,.22)
B_['beach']=shirtb('#1fa8a4','#e8d8b0','#c89a60',pat=lambda x,y,z:'#ffffff' if (x*3+z*5+y)%9==0 else '#ffd05a' if (x*3+z*5+y)%9==4 else None,short=True,shorts=True,inner='#ffffff'); G_['beach']=dressg('#ff7a68','#ffffff',-7,.42,0,'#f4e4d0',pat=lambda x,y,z:'#ffd8a0' if (x*4+z*3+y*2)%13==0 else None,extra=lambda:[bloom('#ffffff','#ffd84a')])
B_['fair']=jacketb('#b82434','#f4eee0','#ffffff','#22242e','#2a3a5c','#ffffff'); _sk=lambda x,y,z:'#ffffff' if z==-3 else sh('#5a86c8',1.06 if (x+z)%3 else .92)
G_['fair']={**dressg('#5a86c8','#ffffff',-4,.40,2,'#ffffff',top='#ff8ab8',belt='#ffffff',extra=lambda:[ribbon('#ffffff','#ff5a94')])}
B_['autumn']=coatb('#7a4a2a','#f0e2c4','#3a3440','#3a2418',scarf=('#d8842a','#f0d8a0'),brass='#e8c078'); _pl=lambda x,y,z:'#e8d090' if (x%4==0 and z%3==0) else '#1e4434' if (x%4==0 or z%3==0) else None
G_['autumn']=dressg('#2f6a4c','#1e4434',-6,.34,2,'#6a3a20',pat=lambda x,y,z:_pl(x,y,z) if z<2 else ('#f8d070' if (x+z)%2 else None),top='#e8a82c',belt='#6a3a20',extra=lambda:[('head',{**{(x,y,0):'#8a3418' for x in range(-1,9) for y in range(0,9)},**{(x,y,1):('#c0562c' if (x+y)%3 else '#a84420') for x in range(-2,9) for y in range(-1,9) if not(x in(-2,8) and y in(-1,8))},**{(x,y,2):'#c85e30' for x in range(0,7) for y in range(1,7)}},(4,4,0),(-.4,.2,8))])
B_['sky']=suitb('#c8d0e0','#e4e8f2','#ffffff','#9a78d0','#b8c2d6','#5a4a44','#c8a8f0'); G_['sky']=dressg('#b494ec','#fff0fa',-12,.44,0,'#f4e0f8',pat=lambda x,y,z:'#fff4c8' if (x*5+z*3+y*7)%23==0 else '#d0b8fa' if (x*3+z*2+y)%7==0 else None,belt='#fff0c0',extra=lambda:[bloom('#fff0fa','#f8b8d8',3.4,-5.3,6.0),bloom('#f8b8d8','#fff0fa',-1.6,-5.3,6.6),('body',{(x,0,0 if 2<=x<=4 else 1):'#fff0c0' for x in range(0,7)},(3.5,0,0),(0,-2.6,10.4))])
B_['royal']=kurta('#1e2c66','#e8c050','#26387e','#f0c860','#f4ecdc','#d8a83a'); G_['royal']=lehenga('#0f7a5c','#f8d060','#0c5e48','#e8344e',-12,.42)
# ---- market people ----
def npc(robe,skin='#c08a66',hat=None):
    RB=cloth(robe,.1); fc=face(['SSSSSSSS','SSSSSSSS','SSSSSSSS','SBBBBBBS','SWESSEWS','SWESSEWS','SSSNNSSS','SSSNNSSS'],{'S':skin,'H':skin,'B':'#3a2418','W':'#ffffff','E':'#2a6a3a','N':sh(skin,.82)},skin)
    return dict(face=lambda x,y,z:fc(x,y,z) if y==0 else skin,hair=lambda x,y,z:hat if hat and z>=6 else None,body=RB,bodyO=lambda x,y,z:sh(robe,.7) if z==3 else RB(x,y,z),arm=hands(RB,skin),armO=lambda x,y,z:RB(x,y,z) if z>2 else None,leg=shoes(RB,'#3a2a1c','#2a1c12',1),legO=lambda x,y,z:RB(x,y,z) if z>2 else None,extra=lambda:[('head',{(x,0,z):sh(skin,.88) for x in(0,1) for z in(0,1,2)},(1,.5,0),(0,-4.6,.2))])
OUTFITS['npc']={k:npc(*v) for k,v in {'a':('#7a5236','#c08a66','#e8cc88'),'b':('#4a6a3a','#b07a58'),'c':('#6a3a6a','#c8946e','#c83238'),'d':('#8a6a30','#a87250','#f4efe6')}.items()}; FACE['npc']=None; FACE['npc_hair']=none
# ================= third set, made for The End Of The World (Doomsday nods) =================
def cape(c,z1=-10,c2=None): return ('body',{(x,y,z):(c2 or c) if z==z1 else sh(c,1.08 if (x+z//4)%3 else .9) for x in range(-1,9) for y in(5,) for z in range(z1,12)}|{(x,y,12):c for x in range(-1,9) for y in range(-1,6) if not(1<=x<=6 and y<4)},(4,2,0),(0,0,0))
STAR={(3,9),(4,9),(1,8),(2,8),(3,8),(4,8),(5,8),(6,8),(2,7),(3,7),(4,7),(5,7),(2,6),(3,6),(4,6),(5,6),(2,5),(5,5)}
B_['home']=shirtb('#cfe0f2','#7a5a3a','#3a2418',braces='#5a3420'); G_['home']=dressg('#c81e30','#ffffff',-6,.34,1,'#8a1420',pat=lambda x,y,z:'#ffd8d8' if (x*5+z*3+y*2)%17==0 else None,belt='#3a1014',extra=lambda:[ribbon('#ffffff','#c81e30')])
B_['time']=suitb('#1e4a34','#d8a83a','#f4eee0','#2a2418','#1a2c24','#2a1a10','#e8c050'); G_['time']=dressg('#1f7a4c','#f0c850',-12,.40,0,'#e2b858',pat=lambda x,y,z:'#f0d070' if (x*5+z*3+y*7)%23==0 else None,belt='#f0c850',extra=lambda:[('head',{(x,0,z):'#f0c850' for x in range(9) for z in(0,1) if z==0 or x%2==0},(4.5,0,0),(0,-4.8,6.6)),('body',{(x,0,0 if 2<=x<=4 else 1):'#f0c850' for x in range(0,7)},(3.5,0,0),(0,-2.6,10.4))])
B_['mutant']=jacketb('#2446a0','#f4c020','#f4c020','#1a2034','#1c2c5c','#22242e'); G_['mutant']=dressg('#f4c020','#2446a0',-5,.36,2,'#2446a0',top='#2446a0',belt='#f4c020',extra=lambda:[ribbon('#f4c020','#2446a0')])
_h=jacketb('#20386e','#20386e','#c8283a','#e8ecf4','#1c2a50','#5a2018'); _hb=_h['bodyO']
B_['hero']={**_h,'body':cloth('#20386e',.05),'bodyO':lambda x,y,z:'#ffffff' if y==0 and (x,z) in STAR else ('#c8283a' if x%2 else '#f4f4f6') if 1<=z<=3 and y in(0,3) else '#7a4a2a' if z==0 else sh('#20386e',1.0+.05*((x+z)%2)),'extra':lambda:[]}
G_['hero']=coatg('#2c3044','#c8283a',-5,.28,'#22242e','#3a1418',inner='#f4f0ea',extra=lambda:[('body',{(x,y,z):('#c8283a' if (x+z)%3 else '#e04a58') for x in range(-1,9) for y in range(-1,5) for z in range(2) if x in(-1,8) or y in(-1,4)},(4,2,0),(0,0,10.6))])
B_['dark']={**coatb('#33343e','#8a2430','#22242e','#1a1410',brass='#d8a83a',long=4)}; _de=B_['dark'].get('extra'); B_['dark']['extra']=lambda:[cape('#8a1a28',-9)]
G_['dark']=dressg('#8a1a2c','#e8606e',-10,.36,2,'#3a1018',pat=lambda x,y,z:'#b8344a' if (x*3+z*5+y)%11==0 else None,belt='#2a1018',extra=lambda:[('head',{(x,0,z):'#e83a50' for x in range(9) for z in(0,1,2) if z==0 or (z==1 and x in(0,1,4,7,8)) or (z==2 and x in(0,8))},(4.5,0,0),(0,-4.8,6.0))])
_f=jacketb('#7cc0ee','#7cc0ee','#ffffff','#ffffff','#7cc0ee','#ffffff'); FOUR={(3,9),(4,9),(2,8),(4,8),(2,7),(3,7),(4,7),(5,7),(4,6),(4,5)}
def f4(o,sk): return {**o,'body':cloth('#7cc0ee',.04),'bodyO':lambda x,y,z:('#1e4a8a' if (x,z) in FOUR else '#ffffff') if y==0 and 1<=x<=6 and 4<=z<=10 and not(x in(1,6) and z in(4,10)) else '#ffffff' if z in(0,1,11) else sh('#7cc0ee',1.0+.04*((x+z)%2)),'arm':hands(cloth('#7cc0ee',.04),'#ffffff','#ffffff'),'armO':lambda x,y,z:None if z<2 else '#ffffff' if z in(2,3) or z==11 else sh('#7cc0ee',1.0)}
B_['space']=f4(_f,SB); G_['space']={**f4(_f,SG),'extra':lambda:[longhair(7),ribbon('#ffffff','#1e4a8a')]}
B_['final']=suitb('#22305a','#33467e','#ffffff','#c8a050','#22305a','#3a2a20','#ffffff'); G_['final']=dressg('#fbf6ee','#f0d890',-12,.46,0,'#f0d890',pat=lambda x,y,z:'#f4e2b0' if (x*5+z*3+y*7)%19==0 else '#ffffff' if (x+z)%5==0 else None,belt='#f0d890',extra=lambda:[bloom('#ffffff','#f8c8d8',3.4,-5.3,6.0),bloom('#f8c8d8','#ffffff',-1.6,-5.3,6.6),('body',{(x,0,0 if 2<=x<=4 else 1):'#f0d890' for x in range(0,7)},(3.5,0,0),(0,-2.6,10.4))])
# ---- film characters, drawn as block skins ----
def film(rows,pal,skin,hair,body,bodyO,arm,armO,leg,legO=none,extra=lambda:[]):
    fc=face(rows,{'H':skin,**pal},skin); return dict(face=lambda x,y,z:fc(x,y,z) if y==0 else skin,hair=hair,body=body,bodyO=bodyO,arm=arm,armO=armO,leg=leg,legO=legO,extra=extra)
GR,GD,MT='#1f5a38','#143c26','#9aa2a8'; _mt=cloth(MT,.12); _gr=cloth(GR,.16)
OUTFITS['npc'].update({
 'doom':film(['MMMMMMMM','MMMMMMMM','MNNMMNNM','NKGNNGKN','MMMNNMMM','MNMNNMNM','MNKNKNKM','MMNNNNMM'],{'M':MT,'N':'#747c84','K':'#14181a','G':'#8affb0'},MT,
   lambda x,y,z:GD if y==0 and (x in(0,7) or z>=6) else None if y==0 else GR if (x+y+z)%3 else '#1a4c30',lambda x,y,z:_mt(x,y,z),lambda x,y,z:'#d8a83a' if z==3 else GR if z<9 and x not in(0,7) else (GD if z<9 else '#7c848c' if (x+z)%2 else MT),
   lambda x,y,z:MT if z>1 else '#6c747c',lambda x,y,z:GR if z>8 else '#7c848c' if z in(3,6) else None,lambda x,y,z:MT if z>1 else '#5c646c',lambda x,y,z:GR if z>7 and y in(0,3) else None,lambda:[cape(GR,-11,GD),('body',{(a,0,b):'#e8b840' for x0 in(0,7) for a in(x0,x0+1) for b in(0,1)},(4.5,0,0),(0,-3.4,9.6)),('body',skirt(2,-6,.16,lambda x,y,z:GR if (x+y)%3 else GD),(4,2,0),(0,0,0))]),
 'sentinel':film(['PPPPPPPP','PVVVVVVP','PVVVVVVP','VYYVVYYV','VYYVVYYV','VVVVVVVV','VKKKKKKV','VVVVVVVV'],{'P':'#6a2a80','V':'#a85ac0','Y':'#fff07a','K':'#3a1a4c'},'#7a3a92',lambda x,y,z:'#5e2470' if z>=6 or (x in(0,7) and y<5) else None,cloth('#8a3aa0',.14),lambda x,y,z:'#4a3a6c' if z<4 else '#ffb84a' if y==0 and x in(3,4) and z in(8,9) else '#a04ab8' if (x+z)%2 else '#8a3aa0',lambda x,y,z:'#4a3a6c' if z<4 else '#8a3aa0',lambda x,y,z:'#5e2470' if z in(3,4,11) else None,lambda x,y,z:'#4a3a6c' if z<5 else '#7a3490',lambda x,y,z:'#5e2470' if z in(5,6) else None),
 'thor':film(['YYYYYYYY','YSSSSSSY','SSSSSSSS','SBBSSBBS','SWESSEWS','YSSSSSSY','YYYMMYYY','YYYYYYYY'],{'S':'#ecc4a0','Y':'#d8a850','B':'#a87c34','W':'#ffffff','E':'#3a7ac0','M':'#b06a58'},'#ecc4a0',lambda x,y,z:('#d8a850' if (x+z)%2 else '#c89840') if z>=6 or y>=2 else None,cloth('#22262e',.12),lambda x,y,z:'#c8d0d8' if y==0 and (x,z) in((1,9),(2,9),(5,9),(6,9),(1,6),(2,6),(5,6),(6,6)) else '#d8a83a' if z==2 else '#2c323c',lambda x,y,z:'#ecc4a0' if z<2 or 4<z<8 else '#2c323c',lambda x,y,z:'#8a929a' if z in(2,3,4,10,11) else None,shoes(cloth('#22262e'),'#3a2a1c'),none,lambda:[cape('#b81e2c',-10)]),
 'capsam':film(['WWWWWWWW','WWWWWWWW','RRRRRRRR','RNERRENR','SSSSSSSS','SSSSSSSS','SDSMMSDS','DDDDDDDD'],{'W':'#f0f2f6','R':'#c8283a','N':'#ffffff','E':'#3a2418','S':'#7a5034','D':'#3a2418','M':'#5a3424'},'#7a5034',lambda x,y,z:'#f0f2f6' if z>=5 and y>0 else None,cloth('#f0f2f6',.05),lambda x,y,z:'#20386e' if (x,z) in STAR and y==0 else '#c8283a' if z<5 and x%2 else '#e8ecf4',lambda x,y,z:'#c8283a' if z<3 else '#20386e',lambda x,y,z:'#f0f2f6' if z>9 else None,shoes(cloth('#20386e'),'#c8283a'),none,lambda:[('body',{(sx,0,z):('#f0f2f6' if z>4 else '#c8283a' if (sx+z)%2 else '#d84a58') for k in range(1,13) for sx in(-k,k) for z in range(12-k,13-k//3)},(0,0,0),(0,2.8,0))]),
 'thing':film(['OOOOOOOO','OQOQOOQO','QOOOOQOO','DDDOODDD','OWEOOEWO','OOOQQOOO','OQKKKKQO','OOQOOQOO'],{'O':'#d87a34','Q':'#b85e22','D':'#8a4418','W':'#ffffff','E':'#2a6ac8','K':'#5a2a10'},'#d87a34',lambda x,y,z:('#d87a34' if (x*3+y+z*2)%3 else '#b05820') if z>=7 else None,lambda x,y,z:'#d87a34' if (x*2+z+y)%3 else '#b05820',lambda x,y,z:'#4a90d8' if z<3 else ('#e88a44' if (x+z)%2 else '#c0662a'),lambda x,y,z:'#d87a34' if (x*2+z+y)%3 else '#b05820',lambda x,y,z:'#e88a44' if (x+z+y)%2 else '#b85e22',lambda x,y,z:'#4a90d8' if z>4 else '#d87a34' if (x+z)%3 else '#b05820',lambda x,y,z:'#e88a44' if z<4 and (x+z)%2 else None),
 'cyclops':film(['HHHHHHHH','HHHHHHHH','YYYYYYYY','RRRRRRRR','YYYYYYYY','SSSSSSSS','SSSMMSSS','SSSSSSSS'],{'H':'#5a3a22','Y':'#f4c020','R':'#ff3030','S':'#ecc4a0','M':'#b06a58'},'#ecc4a0',lambda x,y,z:'#5a3a22' if z>=6 or (y>=4 and z>1) else None,cloth('#2446a0',.08),lambda x,y,z:'#f4c020' if z in(2,3) or x in(1,6) or (y==0 and abs(x-3.5)==abs(z-7.5)) else None,lambda x,y,z:'#f4c020' if z<4 else '#2446a0',none,shoes(cloth('#2446a0'),'#f4c020','#c89a10',4)),
 'magneto':film(['RRRRRRRR','RRRRRRRR','RSSSSSSR','RSBSSBSR','RSESSESR','RSSSSSSR','RRSMMSRR','RRSSSSRR'],{'R':'#a8202c','S':'#ecc8a8','B':'#d8d8d8','E':'#3a5a8a','M':'#a86a5a'},'#a8202c',lambda x,y,z:'#b82a38' if y>0 or z>=6 or x in(0,7) else None,cloth('#a8202c',.08),lambda x,y,z:'#6a2a8a' if z in(2,3) else None,lambda x,y,z:'#6a2a8a' if z<4 else '#a8202c',none,shoes(cloth('#a8202c'),'#6a2a8a','#4a1a60',4),none,lambda:[cape('#6a2a8a',-10)]),
 'panther':film(['KKKKKKKK','KKKKKKKK','KKPKKPKK','KWWKKWWK','KKWKKWKK','KKKPPKKK','KPKKKKPK','KKPKKPKK'],{'K':'#1c1c26','P':'#5a4a8a','W':'#e8f0ff'},'#1c1c26',lambda x,y,z:'#1c1c26' if z==7 and x in(1,6) and y in(3,4) else None,cloth('#1c1c26',.14),lambda x,y,z:'#c8d0dc' if z>=9 and y==0 and (x+z)%2 else '#5a4a8a' if (x*3+z*2)%7==0 else None,lambda x,y,z:'#1c1c26' if (x+z)%5 else '#5a4a8a',none,lambda x,y,z:'#1c1c26' if (x+z)%5 else '#4a3e78')})
# ================= fourth set, made for Just The Two Of Us =================
_rb=('#ff5a6a','#ff9a3c','#ffdc4a','#5fd86a','#4ac0f4','#5a7af0','#b070f0')
B_['crys']=coatb('#2f7f8c','#f0e6d2','#2a3048','#3a2a20',scarf=('#f0a848','#fff0d0'),brass='#f0d070'); G_['crys']=coatg('#a88cf0','#f4e6ff',-6,.30,'#3c3a66','#f4ecff',extra=lambda:[('body',{(x,y,z):('#ff9ac8' if (x+z)%3 else '#ffd0e4') for x in range(-1,9) for y in range(-1,5) for z in range(2) if x in(-1,8) or y in(-1,4)},(4,2,0),(0,0,10.6)),ribbon('#fff0fa','#ff9ac8')])
B_['sunny']=shirtb('#fff4dc','#4a6a8c','#8a5a34',braces='#a86a3c'); G_['sunny']=dressg('#ffd23c','#ffffff',-7,.36,1,'#f4e4d0',pat=lambda x,y,z:'#ffffff' if (x*4+z*3+y*2)%11==0 else None,belt='#ff8a5a',extra=lambda:[strawhat('#ff8a5a')])
B_['dream']=suitb('#fbf6ff','#ffd8ec','#d8f0ff','#ff9ac8','#fbf6ff','#ffffff','#ff9ac8'); G_['dream']=dressg('#ffffff','#ffffff',-10,.40,0,'#ffffff',pat=lambda x,y,z:_rb[(-2-z)//1] if -8<=z<=-2 else None,top='#fff6fc',belt='#ffd8ec',extra=lambda:[bloom('#ff9ac8','#ffdc4a',3.4,-5.3,6.0),bloom('#4ac0f4','#ffffff',.6,-5.3,6.4)])
B_['moon']=coatb('#46305c','#e8d8c8','#22243a','#2a1c18',brass='#e8c878'); G_['moon']=dressg('#2c3c7c','#ffb8d0',-6,.34,2,'#f4d8e0',pat=lambda x,y,z:'#ffe8a0' if (x*5+z*3+y*7)%19==0 else None,top='#ff9abc',belt='#ffb8d0',extra=lambda:[ribbon('#ffe08a','#ffb8d0')])
B_['town']=jacketb('#7a4a28','#7a4a28','#e8b860','#fff0d8','#38506e','#4a2e1c'); G_['town']=dressg('#e8682c','#ffe4b8',-7,.38,1,'#8a4a24',pat=lambda x,y,z:'#ffc85a' if (x*3+z*5+y*2)%13==0 else None,belt='#8a3a18',extra=lambda:[bloom('#ffe4b8','#ffc85a')])
B_['soul']=suitb('#f8f4ea','#e4dcc8','#8a1c3c','#e8b84a','#f8f4ea','#4a2a1c','#e8b84a'); G_['soul']=dressg('#f0b83c','#fff0b0',-11,.36,0,'#fff0c0',pat=lambda x,y,z:'#fff2b8' if (x*5+z*3+y*7)%5==0 else '#d8962a' if (x+z*2)%7==0 else None,belt='#fff0b0',extra=lambda:[ribbon('#fff4d0','#f0b83c')])
B_['drive']=jacketb('#4a72a8','#4a72a8','#e8d8b0','#ffffff','#2c3a5c','#f4f4f4'); G_['drive']=dressg('#fffaf4','#e8283c',-5,.34,1,'#e8283c',pat=lambda x,y,z:'#e8283c' if (x*2+z*3+y)%6==0 else None,belt='#e8283c',extra=lambda:[('head',{(x,y,z):'#e8283c' if (x+y)%3 else '#ff5a6a' for x in range(-1,9) for y in range(0,7) for z in(0,) },(4,4,0),(0,.4,7.7)),ribbon('#e8283c','#a8182c',1.6,-4.9,7.4)])
OUTFITS['npc']['sax']=film(['KKKKKKKK','KKKKKKKK','SSSSSSSS','SBBSSBBS','GGGSSGGG','SSSSSSSS','SDDDDDDS','SSDMMDSS'],{'K':'#241a16','S':'#8a5a3a','B':'#241a16','G':'#1a1a22','D':'#3a261c','M':'#6a3a2c'},'#8a5a3a',lambda x,y,z:'#1c2a5c' if z>=6 else ('#241a16' if y>=3 and z>2 else None),cloth('#1c2a5c',.06),lambda x,y,z:'#ffffff' if y==0 and x in(3,4) and z>4 else '#24346e',hands(cloth('#1c2a5c',.05),'#8a5a3a','#ffffff'),lambda x,y,z:'#24346e' if z>3 else None,shoes(cloth('#1c2a5c',.05),'#ffffff'))
# ================= fifth set, made for Chaar Kadam =================
B_['dhoop']=coatb('#fbf0dc','#ffffff','#a8784a','#6a4226',scarf=('#1fb0a8','#d8fff4'),brass='#e8b84a',long=9); G_['dhoop']=dressg('#ff6a5a','#ffe4b8',-7,.38,1,'#8a4a24',pat=lambda x,y,z:'#ffd88a' if (x*3+z*5+y*2)%11==0 else None,belt='#1fb0a8',extra=lambda:[bloom('#ffd84a','#ffffff')])
B_['chaanv']=kurta('#2f9a5c','#f4e0a0','#f8f0dc','#e0b448','#fbf6ea'); G_['chaanv']=dressg('#ffffff','#ff9ac0',-9,.36,1,'#e87aa8',pat=lambda x,y,z:'#5cc86a' if (x*3+z*4+y)%7==0 else '#ff8ab8' if (x*5+z*3+y*2)%9==0 else None,belt='#3fae62',extra=lambda:[bloom('#ff8ab8','#ffffff',3.4,-5.3,6.0),bloom('#ffffff','#ffd84a',.6,-5.3,6.4)])
B_['raat']=coatb('#2c4486','#d8e4ff','#1c2446','#2a1c18',scarf=('#ffb648','#fff0c0'),brass='#ffd870'); G_['raat']=coatg('#e02c3c','#ffd890',-8,.32,'#3a2440','#4a2418',inner='#fff4e8',extra=lambda:[('head',{(x,y,z):('#e02c3c' if (x+y+z)%4 else '#ee3e4c') for x in range(-1,9) for y in range(1,10) for z in range(-1,10) if (x in(-1,8) or y==9 or z==9)},(4,4,0),(0,-.4,-.4)),('body',{(x,y,z):('#e02c3c' if (x+z)%3 else '#c81e30') for x in range(-1,9) for y in(4,5) for z in range(0,12)},(4,2,0),(0,.4,.2))])
B_['falak']=kurta('#2438a0','#ffd86a','#1a2a78','#ffd86a','#f4ecdc','#f0a030'); G_['falak']=lehenga('#f2f0ff','#ffd86a','#8a6af0','#ff8ac0',-12,.42)
B_['udaas']=coatb('#ffc828','#fff4d8','#33507e','#e04a30',brass='#ffffff',long=8); G_['udaas']=dressg('#7a9ae0','#dce8ff',-8,.32,2,'#4a5a98',pat=lambda x,y,z:'#a8c0f4' if (x*3+z*5+y)%9==0 else None,belt='#dce8ff',extra=lambda:[ribbon('#dce8ff','#7a9ae0')])
B_['joker']=suitb('#7a3ad0','#ffd23c','#fff6e0','#ff5a7a','#5a28a8','#ff8a2c','#58e0a0'); G_['joker']=dressg('#ff7ab4','#ffffff',-6,.42,1,'#ffffff',pat=lambda x,y,z:'#ffffff' if (x*2+z*3+y)%6==0 else None,belt='#ffd23c',extra=lambda:[ribbon('#ffd23c','#ff9a2c')])
B_['sargam']=suitb('#fffaf2','#1c1c26','#ffffff','#1c1c26','#fffaf2','#1c1c26','#e8283c'); G_['sargam']=dressg('#1e1e28','#ffffff',-8,.44,1,'#e8283c',pat=lambda x,y,z:('#fffaf2' if z<-1 and (x+y)%4<2 else None),top='#fffaf2',belt='#e8283c',extra=lambda:[ribbon('#e8283c','#b8142a')])
B_['kadam']=kurta('#9c1c3c','#ffd86a','#7a1230','#ffd86a','#f8f0e0','#f0b040'); G_['kadam']=lehenga('#ffb088','#ffe08a','#ff7a5a','#fff0c0',-12,.42)

_sd=lambda x,y,z:'#1a1530'
OUTFITS['npc']['shade']=dict(face=_sd,hair=lambda x,y,z:'#120e22' if z>=7 or (z>5 and (x+y)%3==0) else None,body=_sd,bodyO=lambda x,y,z:'#221a3e' if (x+z*2)%5==0 else None,arm=_sd,armO=lambda x,y,z:'#120e22' if z<2 and x%2 else None,leg=_sd,legO=lambda x,y,z:None,extra=lambda:[('head',{(x,y,z):'#120e22' for x,y,z in ((0,0,0),(0,0,1),(-1,0,2),(7,0,0),(7,0,1),(8,0,2))},(4,0,0),(0,0,8))])

# ================= sixth set, made for Rabba =================
def furhat(c,f): return ('head',{**{(x,y,z):c for x in range(8) for y in range(8) for z in(1,2)},**{(x,y,0):f for x in range(-1,9) for y in range(-1,9)},(3,3,3):f,(4,3,3):f,(3,4,3):f,(4,4,3):f},(4,4,0),(0,.3,7.2))
def scarfx(a,b): return [('body',{(x,y,z):(a if (x+z*2+y)%4 else b) for x in range(-1,9) for y in range(-1,5) for z in range(2) if x in(-1,8) or y in(-1,4)},(4,2,0),(0,0,10.6)),('body',{(x,0,z):(a if (z+x)%3 else b) for x in(0,1) for z in range(6)},(0,0,0),(1.2,-3.6,5.2))]
B_['snow']=coatb('#8a4a2c','#fff0d8','#2c3a5c','#4a2c1c',scarf=('#f0a838','#fff4d8'),brass='#ffd870',long=6); G_['snow']=coatg('#c8283c','#ffffff',-6,.34,'#3a2c44','#6a3a24',inner='#fff4e8',extra=lambda:[furhat('#c8283c','#ffffff'),*scarfx('#ffffff','#ffd0c8')])
B_['skate']=coatb('#fff6e8','#ff8a74','#2a7a8c','#fbfbff',scarf=('#ff7a68','#fff0e4'),brass='#ff7a68',long=9); G_['skate']=dressg('#ff8a76','#ffffff',-5,.46,2,'#ffffff',pat=lambda x,y,z:'#fff0e4' if (x*3+z*5+y*2)%11==0 else None,belt='#fff6e8',extra=lambda:[furhat('#fff6e8','#ffffff'),*scarfx('#fff6e8','#7ae0d8')])
B_['wax']=kurta('#7a1830','#ffd070','#5a1022','#ffd070','#fbeed4','#ff9a3c'); G_['wax']=lehenga('#ffcc58','#fff0b8','#a01c38','#c8283c',-12,.44)
B_['star']=suitb('#12606e','#f0b098','#f4fffc','#f0a890','#0e4a58','#2a2030','#7ff0e0'); G_['star']=dressg('#f0a890','#fff0e4',-12,.44,0,'#ffe0d0',pat=lambda x,y,z:'#7ff0e0' if (x*5+z*3+y*7)%23==0 else '#ffd0bc' if (x*3+z*2+y)%7==0 else None,belt='#12606e',extra=lambda:[('head',{(x,0,z):'#ffe0a8' for x in range(9) for z in(0,1,2) if z==0 or (z==1 and x in(1,4,7)) or (z==2 and x==4)},(4.5,0,0),(0,-4.8,6.4))])
B_['sea']=shirtb('#ffffff','#e8d4a8','#a8703c',pat=lambda x,y,z:'#5ab4f4' if z%3==0 else None,braces=None); G_['sea']=dressg('#ffe46c','#ffffff',-7,.42,1,'#ffffff',pat=lambda x,y,z:'#ffffff' if (x*4+z*3+y*2)%9==0 else '#ff8a76' if (x*3+z*5+y)%17==0 else None,belt='#ff8a76',extra=lambda:[strawhat('#ff8a76')])
B_['chaand']=suitb('#1c2a66','#c8d4f8','#ffffff','#e8c868','#1c2a66','#2a2030','#ffe8a0'); G_['chaand']=dressg('#eef2ff','#ffe8a8',-12,.46,0,'#e8ecff',pat=lambda x,y,z:'#ffe8a8' if (x*5+z*3+y*7)%19==0 else '#c8d4ff' if (x*3+z*2+y)%6==0 else None,belt='#ffe8a8',extra=lambda:[('head',{(x,0,z):'#ffe8a0' for x,z in((0,1),(1,0),(2,0),(3,0),(4,1),(0,2),(4,2))},(2.5,0,0),(0,-4.9,7.0)),('body',{(x,0,0 if 2<=x<=4 else 1):'#ffe8a8' for x in range(0,7)},(3.5,0,0),(0,-2.6,10.4))])

# ================= seventh set, made for Farak Taare =================
B_['likha']=kurta('#f6ead0','#e8b04a','#1f6a78','#ffce6a','#f4ecdc','#f08a3c'); G_['likha']=lehenga('#d8385c','#ffd070','#b02448','#ffc04a',-12,.42)
B_['khaali']=shirtb('#cfdcf0','#5a4a3c','#3a2a20',braces='#8a4a28',pat=lambda x,y,z:'#a8bcdc' if x%2==0 else None); G_['khaali']=dressg('#e8d8f0','#ffffff',-9,.30,2,'#8a5a34',belt='#b898c8')
B_['safar']=coatb('#2a6a58','#f4e6c8','#33304a','#3a2418',scarf=('#f0643c','#ffe0a8'),brass='#ffd070',long=8); G_['safar']=coatg('#c83248','#ffe0a8',-7,.34,'#3a2c44','#5a2c1c',inner='#fff4e8',extra=lambda:[*scarfx('#fff0d8','#ffc890'),bloom('#ffd86a','#ffffff')])
B_['barish']=B_['safar']; G_['barish']=coatg('#ffc42c','#ff8a3c',-5,.32,'#3a4468','#e0483c',extra=lambda:[('head',{**{(x,y,0):'#ff9a3c' for x in range(-1,9) for y in range(-1,9)},**{(x,y,z):'#ffc42c' for x in range(8) for y in range(8) for z in(1,2)}},(4,4,0),(0,0,7.6))])

# ================= eighth set, made for O Meri Laila =================
B_['bhatak']=coatb('#5a4a48','#c8b498','#33302e','#3a2618',scarf=('#e8a02c','#8a4a1c'),brass='#c89a5c',long=4); G_['bhatak']=lehenga('#d81c34','#ffd070','#a81028','#ff4a5c',-12,.42)
def _half(d,l): return lambda x,y,z:(d if x<4 else l)(x,y,z)
_bk=kurta('#1c1a24','#c83a3c','#24202e','#e04a3c','#1c1a24'); _wh=kurta('#fbf6ea','#e8b84a','#fffaf0','#f0c860','#fbf6ea')
B_['mizan']=dict(body=_half(_bk['body'],_wh['body']),bodyO=_half(_bk['bodyO'],_wh['bodyO']),arm=_wh['arm'],armO=_wh['armO'],leg=_wh['leg'],legO=_wh['legO'],extra=lambda:[('body',{(x,y,z):('#24202e' if x<4 else '#fffaf0') if z else '#e8b84a' for x in range(8) for y in range(4) for z in(0,1) if (x in(0,1,6,7) or y in(0,3)) and not(y==0 and x in(3,4))},(4,2,0),(0,-.1,10.6))])
G_['gunah']=lehenga('#1e141e','#e83a3c','#2a0c18','#a01028',-12,.42); G_['mizan']=lehenga('#fffaf0','#ffd86a','#fff0cc','#ffe9b0',-12,.42)
B_['yaad']=shirtb('#7aa8c8','#5a4838','#4a3020',pat=lambda x,y,z:'#e8f0f4' if z%4==0 else None,inner='#ffffff'); G_['yaad']=G_['khaali']
B_['bachpan']=kurta('#2fb4a4','#ffe08a','#28a898','#e02438','#fbf4e2'); G_['bachpan']=dressg('#ffd23c','#ffffff',-9,.38,1,'#e85a3c',pat=lambda x,y,z:'#ffffff' if (x*4+z*3+y*2)%9==0 else '#ff7a4a' if (x*3+z*5+y)%17==0 else None,belt='#e85a3c',extra=lambda:[ribbon('#e85a3c','#b83a24'),bloom('#ffffff','#ffb0c8',-1.6,-5.3,6.2)])
def pheranb(c,trim,pant,shoe,cap):
    d=coatb(c,'#f4e6cc',pant,shoe,brass=trim,long=3); o0=d['bodyO']; d['bodyO']=lambda x,y,z:trim if y==0 and ((x in(2,5) and z>4) or (z in(4,5) and x in(3,4)) or (x+z)%4==0 and x in(1,6) and z>5) else (cloth(c)(x,y,z) if y==0 and x in(3,4) and z<9 else o0(x,y,z)); d['legO']=lambda x,y,z:trim if z==3 else cloth(c)(x,y,z) if z>3 else None
    d['extra']=lambda:[('head',{(x,y,z):(cap if z else trim) for x in range(8) for y in range(8) for z in(0,1)},(4,4,0),(0,.2,7.6)),('body',{(x,y,z):trim for x in range(-1,9) for y in range(-1,5) for z in(0,) if x in(-1,8) or y in(-1,4)},(4,2,0),(0,0,10.9))]; return d
B_['dal']=pheranb('#23407c','#ffd070','#f0e6d0','#7a4a24','#2c4e96'); G_['dal']=coatg('#e0487c','#ffd878',-7,.36,'#f4e4d0','#c8742c',inner='#fff0d8',extra=lambda:[('head',{**{(x,y,0):'#ffd878' for x in range(8) for y in range(8) if x in(0,7) or y in(0,7)},**{(x,y,z):('#ff8ab4' if (x+y+z)%5 else '#ffd878') for x in range(-1,9) for y in range(2,10) for z in range(-7,2) if (x in(-1,8) or y==9 or z==1)}},(4,4,0),(0,-.2,7.6)),('head',{(x,0,0 if x%2 else -1):'#ffe8a0' for x in range(7)},(3.5,0,0),(0,-4.8,6.8))])
B_['dua']=kurta('#fbf8ee','#d8c890','#fffdf4','#e8d8a0','#fbf8ee','#1f8a5a'); G_['dua']=lehenga('#fff6e0','#ffd070','#ffe8c0','#ffd0d8',-12,.42)
B_['rang']=kurta('#fff0d8','#f0a83c','#f8dca8','#ffc850','#fff6e6','#e8344e'); G_['rang']=lehenga('#ee3450','#ffd86a','#c81c3c','#ffa84a',-12,.44)

# ================= ninth set, made for Line Without a Hook =================
def _torn(d,c,k=5):
    a,o,l=d['armO'],d['bodyO'],d['legO']; h=lambda x,y,z:(x*7+y*13+z*5)%11
    d['armO']=lambda x,y,z:None if h(x,y,z) in(2,) or (z<5 and h(x,y,z)%3==0) else a(x,y,z); d['bodyO']=lambda x,y,z:None if h(x,y,z)==3 else sh(c,.7) if h(x,y,z)==5 and z<9 else o(x,y,z); d['legO']=lambda x,y,z:None if z<7 and h(x,y,z)%2 else l(x,y,z); return d
def _anchor(c): return [('body',{(1,0,0):c,(0,0,1):c,(2,0,1):c,(1,0,1):c,(1,0,2):c,(0,0,3):c,(1,0,3):c,(2,0,3):c,(1,0,4):c},(1,0,0),(2.2,-3.3,3.6))]
def _seacap(c,b,g): return ('head',{**{(x,y,0):b for x in range(8) for y in range(-1,8)},**{(x,y,z):c for x in range(-1,9) for y in range(0,9) for z in(1,2)},(3,-1,1):g,(4,-1,1):g,(3,-1,2):g,(4,-1,2):g},(4,4,0),(0,-.1,7.2))
RS_=('#e02a3c','#ff6a5c')
B_['wreck']=_torn(coatb('#24427c','#e8e0d0','#3a3f58','#2c1c18',brass='#e8b850',long=6),'#24427c')
B_['fly']=dict(jacketb('#8a5230','#8a5230','#f4e4c4','#f4ead4','#4a5a3c','#3a2418'),extra=lambda:[('body',{(x,y,z):'#f8ecd4' for x in range(8) for y in range(4) for z in(0,1) if x in(0,7) or y in(0,3)},(4,2,0),(0,0,10.9)),('head',{**{(x,0,z):('#7ae0f0' if x in(1,2,5,6) and z==1 else '#5a3420') for x in range(8) for z in(0,1,2) if not(x in(3,4) and z!=1)},**{(x,y,1):'#5a3420' for x in(-1,8) for y in range(0,9)}},(4,0,0),(0,-4.7,5.6))])
B_['home']=coatb('#e8b458','#fff6e4','#4a4a6c','#7a4a2c',brass='#8a4a28',long=9); B_['wet']=shirtb('#eef6ff','#3a4668','#2a1c18',pat=lambda x,y,z:'#c8dcf4' if (x*3+z*5+y)%7==0 else None)
B_['capt']=dict(coatb('#1f3f8c','#ffffff','#f4f0e6','#2a1c18',brass='#ffd060',long=6)); _co=B_['capt']['bodyO']; B_['capt']['bodyO']=lambda x,y,z:'#ffd060' if y==0 and x in(1,6) and z in(4,6,8) else _co(x,y,z); B_['capt']['extra']=lambda:[('body',{(x,y,0):'#ffd060' for x in(-1,0,1,6,7,8) for y in range(0,4)},(4,2,0),(0,0,11.6))]
def _gh(k): return lambda x,y,z:sh(k,1+.10*((x+z+y)%2))
G_['ghost']=dict(dressg('#a8d8ff','#ffffff',-9,.34,2,'#d8f0ff',pat=lambda x,y,z:'#e8f8ff' if (x*3+z*5+y)%5==0 else None)); G_['ghost'].update(face=lambda x,y,z:('#ffffff' if (7-z,x) in((4,1),(4,6),(5,1),(5,6)) else '#5a9ae0' if (7-z,x) in((4,2),(4,5),(5,2),(5,5),(6,3),(6,4)) else '#c8e8ff') if y==0 else '#b8dcff',arm=_gh('#c8e8ff')); G_['ghost']['hair']=lambda x,y,z:(None if hg(x,y,z) is None else ('#7ab8f0' if (x+z)%2 else '#8cc6f8')); G_['ghost']['extra']=lambda:[longhair(8,('#7ab8f0','#8cc6f8','#6aa8e4','#9cd0fa')),('body',skirt(2,-9,.34,lambda x,y,z:'#e8f8ff' if (x*3+z*5+y)%5==0 else '#a8d8ff'),(4,2,0),(0,0,0))]
G_['lake']=dressg('#a8dcf4','#ffffff',-8,.38,1,'#e8d0b8',pat=lambda x,y,z:'#ffffff' if (x*4+z*3+y*2)%11==0 else '#7cc0ec' if (x*3+z*5+y)%13==0 else None,belt='#5aa0dc',extra=lambda:[bloom('#ffffff','#ffd84a',3.4,-5.3,6.0),bloom('#ffb0cc','#ffd84a',.6,-5.3,6.4)])
G_['home']=dressg('#c4a0f0','#fff0ff',-8,.38,1,'#8a5a78',pat=lambda x,y,z:'#e4d0ff' if (x*3+z*4+y*2)%9==0 else None,belt='#8a64c8',extra=lambda:[*scarfx(*RS_),ribbon('#e4d0ff','#8a64c8')])
G_['pearl']=dressg('#f4fbff','#ffe0a0',-12,.44,0,'#e8f4ff',pat=lambda x,y,z:'#a8e8f0' if (x*5+z*3+y*7)%13==0 else '#ffd8e0' if (x*3+z*2+y)%11==0 else None,belt='#7cd8e4',extra=lambda:[('head',{(x,0,z):'#ffe8c0' for x,z in((0,0),(1,1),(2,0),(3,1),(4,2),(5,1),(6,0),(7,1),(8,0))},(4.5,0,0),(0,-4.8,6.6))])
OUTFITS['boy']['skel']=dict(face=lambda x,y,z:('#10142c' if (7-z,x) in((3,1),(3,2),(3,5),(3,6),(4,1),(4,2),(4,5),(4,6),(5,3),(5,4),(7,2),(7,5)) else '#ffffff') if y==0 else '#f0f4ff',hair=lambda x,y,z:None,body=lambda x,y,z:'#ffffff' if (z in(10,8,6,4) and 0<x<7) or x in(3,4) or z in(0,1) and 1<x<6 else '#10142c',bodyO=lambda x,y,z:None,arm=lambda x,y,z:'#ffffff' if x in(1,2) or z in(0,1,5,6,11) else '#10142c',armO=lambda x,y,z:None,leg=lambda x,y,z:'#ffffff' if x in(1,2) or z in(0,1,6,7,11) else '#10142c',legO=lambda x,y,z:None)

# ================= tenth set, made for Noormahal: Punjab, turbans, phulkari =================
def pagri(c,gem='#ffd86a',fan=None):
    V={}
    for z in range(5):
        a,b=((-1,8),(-1,8),(-1,8),(0,7),(1,6))[z]
        for x in range(a,b+1):
            for y in range(a,b+1):
                if z<2 and a<x<b and a<y<b: continue
                if z==0 and y==a and 2<=x<=5: continue
                V[(x,y,z)]=sh(c,1.12 if (x+z*2+y)%4==0 else .86 if (x+z*2+y)%4==2 else 1)
    V[(3,-2,2)]=V[(4,-2,2)]=gem; V[(3,-2,3)]=gem
    if fan:
        for x in range(4): 
            for z in range(4-(x in(0,3))): V[(6+x,4,4+z)]=sh(fan,1.1 if x%2 else .92)
    return ('head',V,(4,4,0),(0,0,5.7))
def odhni(c,g,z1=-6,hood=True,pat=None):
    f=lambda x,y,z:(pat(x,y,z) if pat else None) or sh(c,1.08 if (x+z)%3 else .92); r=[('body',{(x,5,z):g if z<=z1+1 or x in(-1,8) else f(x,5,z) for x in range(-1,9) for z in range(z1,12)}|{(x,y,12):f(x,y,12) for x in(-1,0,1,6,7,8) for y in range(-1,6)},(4,2,0),(0,.2,.3))]
    if hood: r.append(('head',{(x,y,z):(g if y==1 else f(x,y,z)) for x in range(-1,9) for y in range(1,10) for z in range(-2,10) if x in(-1,8) or y==9 or z==9},(4,4,0),(0,.1,.1)))
    return r
def withx(d,*ex): o=d.get('extra'); return dict(d,extra=lambda:(o() if o else [])+[q for q in ex])
_ph=lambda a,b:(lambda x,y,z:a if (x+z)%4==0 and (x-z)%4==0 else b if (x+z)%4==2 and (x-z)%4==2 else None)
B_['ndukh']=withx(kurta('#efe2c8','#b88a4c','#4c4260','#8a6a9a','#e8dcc4','#c8923c'),pagri('#e0a030'))
B_['nraat']=withx(kurta('#2c3c70','#8aa0d8','#1e2a54','#8aa0d8','#c8cce0'),pagri('#7a88c0','#d8e0ff'))
B_['nektara']=withx(kurta('#fff8ea','#ff9a2c','#fff0d8','#ffb648','#fff8ea','#e8481c'),pagri('#ff7a1c','#ffe08a','#ff9a3c'))
B_['nsawar']=withx(kurta('#f4e4c4','#e8b04a','#6a3420','#f0c060','#f4e8d0','#1f9a94'),pagri('#18a098','#ffe08a','#2cc0b4'))
B_['ndulha']=withx(kurta('#fff4dc','#e8b040','#f6dfae','#f0c050','#fff4e0','#d01c38'),pagri('#d8203c','#ffe08a','#f04a5c'))
G_['ndoli']=withx(lehenga('#8c1024','#f0c050','#6e0a1c','#a81830',-12,.42),*odhni('#a81428','#f0c050'))
G_['nkudi']=withx(dict(dressg('#16a06a','#ffd86a',-6,.24,2,'#f0b83c',pat=lambda x,y,z:'#ffd86a' if (x*5+z*3+y*7)%19==0 else None,belt='#ffd86a'),leg=shoes(cloth('#ff8a3c'),'#f0b83c','#c88a2c',1)),*odhni('#ff4a86','#ffd86a',-5,True,_ph('#ffd23c','#ffffff')))
G_['nsawar']=withx(lehenga('#e02c78','#ffe08a','#c01c60','#ff8a3c',-10,.36),*odhni('#ff7a2c','#ffe08a',-5,True,_ph('#d81848','#ffe89a')))
G_['ndulhan']=withx(lehenga('#dc1c34','#ffd86a','#b8122a','#ff7a2c',-12,.44),*odhni('#c81830','#ffd86a',-8,True,_ph('#ffb42c','#ff5a9c')))
_dk=kurta('#e8c878','#b8203c','#f0d490','#c8283c','#fff0d8','#b8203c')
OUTFITS['npc']['dulha']=withx(dict(_dk,face=lambda x,y,z:('#ffffff','#ffd86a','#f0405c','#ffffff')[(x+z//3)%4] if y==0 else '#c89878',hair=lambda x,y,z:None),pagri('#c81830','#ffe08a','#f04a5c'),('head',{(x,0,z):('#ffffff','#ff5a78','#ffffff','#ffd86a')[(x+z//2)%4] for x in range(8) for z in range(-3,7) if (x*3)%5!=z+3},(4,0,0),(0,-4.9,.2)))
for k,(r_,h_,s_) in {'kahar1':('#d8c8a8','#e8481c','#a86a48'),'kahar2':('#c8b894','#18808a','#b07850'),'gaon1':('#7a4a8a','#f0a830','#b07a58'),'gaon2':('#2a7a5a','#e04a3c','#c08a66'),'gaon3':('#b06a2a','#f4ecdc','#a87250')}.items(): OUTFITS['npc'][k]=withx(npc(r_,s_,None),pagri(h_))

# ================= eleventh set, made for I Think They Call This Love: pyjamas, a stone girl, 1950s diner, jester and queen, bookworms, ball, warm knits =================
def _greyc(c):
    if c is None: return None
    c=c.lstrip('#'); l=(int(c[:2],16)*.3+int(c[2:4],16)*.59+int(c[4:],16)*.11)/255; l=.34+.62*l; return '#%02x%02x%02x'%(int(236*l),int(242*l),int(min(255,262*l)))
def stone(d,who='girl'):
    """the same clothes, face and hair, cut in grey stone"""
    r={k:(lambda f:lambda x,y,z:_greyc(f(x,y,z)))(d[k]) for k in('body','bodyO','arm','armO','leg','legO')}; r['face']=lambda x,y,z:_greyc(FACE[who](x,y,z)); r['hair']=lambda x,y,z:_greyc(FACE[who+'_hair'](x,y,z)); o=d.get('extra',lambda:[]); r['extra']=lambda:[(p,{k:_greyc(v) for k,v in V.items()},a,b) for p,V,a,b in o()]; return r
def nightcap(a,b,pom='#ffffff'):
    V={(x,y,0):pom for x in range(-1,9) for y in range(-1,9) if x in(-1,8) or y in(-1,8)}
    for k,(q0,q1,dy) in enumerate(((0,7,0),(0,7,0),(1,6,1),(1,6,2),(2,5,4))):
        for x in range(q0,q1+1):
            for y in range(q0+dy,min(q1+dy,10)+1): V[(x,y,1+k)]=a if k%2 else b
    for k in range(6): [V.__setitem__((x,10+k//3,4-k),a if k%2 else b) for x in range(3,6-(k>3))]
    for x in(3,4,5): [V.__setitem__((x,y,z),pom) for y in(11,12) for z in(-3,-2,-4)]
    return ('head',V,(4,4,0),(0,0,6.3))
def specs(c='#e8b850'): return ('head',{(x,0,z):c for x in range(8) for z in(1,2,3) if z==1 and x not in(3,4) or z==2 and x in(0,3,4,7) or z==3 and x in(0,7)},(4,0,0),(0,-4.75,.0))
def jesterhat(a,b,g='#ffd84a'):
    V={(x,y,0):(a if x<4 else b) for x in range(-1,9) for y in range(-1,9)}
    for z in range(1,4): V.update({(x,y,z):(a if x<4 else b) for x in range(z//2,8-z//2) for y in range(z//2,8-z//2)})
    for sg,c in((-1,a),(1,b)):
        for k,(dx,dz) in enumerate(((0,3),(1,4),(2,5),(3,5),(4,5),(5,4),(6,3),(6,2))): [V.__setitem__((int(3.5+sg*(3.5+dx))+(i if sg>0 else -i),y,dz+j),c if k%2 else sh(c,.84)) for i in(0,1) for j in(0,1) for y in range(2+(k>3),6-(k>5))]
        for i in(0,1): [V.__setitem__((int(3.5+sg*(9.5))+(i if sg>0 else -i),y,z),g) for y in(3,4) for z in(0,1)]
    return ('head',V,(4,4,0),(0,0,6.8))
def crownx(c='#ffd24a',gem='#e8344e',h=3): return ('head',{(x,y,z):(gem if z==1 and (x+y)%4==1 else c) for x in range(0,8) for y in range(0,8) for z in range(h+1) if (x in(0,7) or y in(0,7)) and (z<h-1 or (x+y)%3==0)},(4,4,0),(0,0,7.6))
def ruff(c='#ffffff',d='#ffd0d8'): return ('body',{(x,y,z):(c if (x+y+z)%2 else d) for x in range(-2,10) for y in range(-2,6) for z in(0,) if x in(-2,-1,8,9) or y in(-2,-1,4,5)},(4,2,0),(0,0,10.9))
B_['pyjama']=withx(shirtb('#7fb0e8','#7fb0e8','#f0889a',pat=lambda x,y,z:'#f4faff' if (x+(y if 0<y<3 else 0))%3==0 else None),nightcap('#f0607c','#fff4f0')); B_['pyjama']['leg']=lambda x,y,z:'#f0889a' if z<2 else '#f4faff' if (x+y)%3==0 else '#7fb0e8'
B_['shy']=coatb('#c88a4c','#fff0d8','#33405c','#5a3420',scarf=('#2f7f9c','#c8f0f4'),brass='#ffe0a0',long=8)
G_['spring']=dressg('#ff8cb0','#ffffff',-9,.42,1,'#fff0f4',pat=lambda x,y,z:'#ffffff' if (x*4+z*3+y*2)%11==0 else '#ffd86a' if (x*3+z*5+y)%13==0 else None,belt='#e8486c',extra=lambda:[bloom('#ffffff','#ffd84a',3.4,-5.3,6.0),bloom('#e8486c','#ffd84a',.6,-5.3,6.6),bloom('#ffd84a','#ffffff',-1.8,-5.3,6.2)]); G_['statue']=stone(G_['spring'])
B_['rocker']=jacketb('#22242e','#22242e','#d8dce6','#ffffff','#38588c','#f4f4f4'); G_['polka']=dressg('#e8283c','#ffffff',-5,.52,1,'#ffffff',pat=lambda x,y,z:'#ffffff' if (x*2+z*3+y)%6==0 else None,belt='#ffffff',extra=lambda:[ribbon('#ffffff','#e8283c',1.6,-4.9,7.0)])
def _jes(d,a,b,g):
    q=lambda x,y,z:a if x<4 else b; d['body']=q; d['bodyO']=lambda x,y,z:g if z==3 else (b if x<4 else a) if y==0 and (abs(x-(1.5 if x<4 else 5.5))+abs((z-4)%4-1.5))<1.6 and z>3 else q(x,y,z); d['arm']=hands(lambda x,y,z:a if (z//2)%2 else b,SB,'#ffffff'); d['armO']=lambda x,y,z:(a if (z//2)%2 else b) if z>4 else g if z==4 else None; d['leg']=shoes(lambda x,y,z:b if (z//2)%2 else a,g,'#e89a2c',1); d['legO']=none; return d
B_['jester']=withx(_jes(suitb('#d82a44','#ffd84a','#fff6e0','#ffd84a','#2c4aa8','#ffd84a','#ffd84a'),'#d82a44','#2c4ab8','#ffd84a'),jesterhat('#d82a44','#2c4ab8'),ruff()); B_['jester']['extra']=(lambda o=B_['jester']['extra']:[q for q in o() if q[0]!='body' or len(q[1])>20])
G_['queen']=withx(dressg('#d8203c','#ffd86a',-12,.46,2,'#ffd86a',pat=lambda x,y,z:('#fffaf0' if (x+z)%8<4 else None) if z<0 else '#fffaf0' if (x*3+z*4+y)%9==0 else None,belt='#ffd86a'),crownx(),ruff('#ffffff','#ffe8a0'))
B_['bookish']=withx(shirtb('#fff4e0','#5a4634','#3a2418',braces='#7a3a24'),specs()); G_['bookish']=withx(dressg('#2f7a6c','#ffe0a8',-7,.32,2,'#6a3a24',pat=lambda x,y,z:'#4a9a8a' if (x+z)%5==0 else None,top='#f0b450',belt='#6a3a24'),ribbon('#d8485c','#a82c40'))
B_['ball']=suitb('#fff4e0','#ffffff','#ffffff','#c81e38','#2a2438','#1c1824','#e8283c'); G_['ball']=dressg('#ff9cc0','#fff4e0',-12,.50,0,'#ffe0ec',pat=lambda x,y,z:'#ffffff' if (x*5+z*3+y*7)%13==0 else '#ffc8dc' if (x*3+z*2+y)%5==0 else None,belt='#e8486c',extra=lambda:[('head',{(x,0,z):'#ffe8a8' for x,z in((0,0),(1,1),(2,0),(3,1),(4,2),(5,1),(6,0),(7,1),(8,0))},(4.5,0,0),(0,-4.8,6.6)),bloom('#ffffff','#ffd84a',3.6,-5.2,5.0)])
B_['cosy']=coatb('#e88a5a','#fff4e4','#5a5078','#fff0dc',scarf=('#fff0dc','#ffd0a8'),brass='#ffe0b0',long=10); G_['cosy']=dressg('#fff0dc','#ff9c84',-8,.34,2,'#f0a890',pat=lambda x,y,z:'#ffc8b0' if (x*3+z*4+y)%9==0 else None,top='#c8a8f0',belt='#ff9c84',extra=lambda:[bloom('#ff9c84','#fff0dc',3.4,-5.3,6.0),*scarfx('#ffb8a0','#ffe4d4')])
B_['shy2']=B_['shy']
G_['moonlit']=dressg('#aab4f4','#ffe0a8',-10,.40,0,'#ffe8d8',pat=lambda x,y,z:'#ffe8a8' if (x*5+z*3+y*7)%17==0 else '#e4e6ff' if (x*3+z*2+y)%7==0 else None,belt='#ffd070',extra=lambda:[('head',{(x,0,z):'#ffe8a0' for x,z in((1,0),(2,0),(4,1),(6,0),(7,0),(4,2),(3,1),(5,1))},(4.5,0,0),(0,-4.8,6.8))])

# ================= twelfth set, made for American Wedding =================
def flowr(c,d): return lambda x,y,z:c if (x*3+z*2+y)%7==0 else d if (x*3+z*2+y)%7==3 else None
B_['palm']=shirtb('#ff7a6c','#fff0d8','#8a5a3c',pat=lambda x,y,z:'#fff6e0' if (x*3+z*2+y)%7==0 else '#2fb8a8' if (x*2+z*3+y)%6==0 else None,short=True,inner='#ffffff')
B_['tux']=suitb('#15161f','#3a3c4c','#ffffff','#ffffff','#15161f','#0c0c12','#e8283c')
B_['tux']=withx(B_['tux'],('body',{(x,0,z):'#0c0c14' for x,z in((0,0),(0,1),(0,2),(1,1),(2,0),(2,1),(2,2),(-1,0),(-1,2),(3,0),(3,2))},(1.5,0,1),(0,-2.75,10.0)))
G_['glowd']=dressg('#f4f0ff','#ffe0a8',-11,.46,0,'#fff0ff',pat=lambda x,y,z:'#ffe8b0' if (x*5+z*3+y*7)%13==0 else '#d8ccff' if (x*3+z*2+y)%6==0 else None,belt='#ffd888',extra=lambda:[bloom('#ffffff','#ffd84a',3.4,-5.3,6.4),bloom('#ff9cc8','#ffd84a',.8,-5.3,6.8),bloom('#b8a0ff','#ffffff',-1.6,-5.3,6.5)])
G_['redgown']=dressg('#d3142e','#ffcf60',-2,.30,0,'#d3142e',pat=lambda x,y,z:'#ff4a58' if (x*3+z*2+y)%7==0 else None,belt='#ffcf60',extra=lambda:[('head',{(x,0,z):('#fff4d0' if z==0 else '#ffd24a') for x,z in((0,0),(1,0),(2,0),(3,0),(4,0),(5,0),(6,0),(7,0),(1,1),(3,1),(4,1),(6,1),(3,2),(4,2))},(3.5,0,0),(0,-4.9,6.7)),('body',{(x,0,0):'#fff6e0' if x%2 else '#ffd24a' for x in range(1,7)},(4,0,0),(0,-2.6,11.0))])
G_['bride']=dressg('#fffaf4','#ffe6b8',-12,.50,2,'#ffffff',pat=lambda x,y,z:'#ffe9d2' if (x+z)%5==0 and (x-z)%3==0 else '#f0e8f8' if (x*3+z*2+y)%8==0 else None,belt='#ffdc98',extra=lambda:[bloom('#ffffff','#ffe08a',3.4,-5.3,6.4),bloom('#ffd0dc','#ffe08a',.8,-5.3,6.8),bloom('#ffffff','#ffe08a',-1.6,-5.3,6.5),('head',{(x,(y),z):('#ffffff' if (x+z)%3 else '#f2ecfa') for x in range(-1,9) for z in range(-12,7) for y in (0+(6-z)//7,)},(4,0,0),(0,4.7,0))])

# ================= thirteenth set, made for Rakhlo Tum Chupaake =================
G_['likhna']=dressg('#b9a2f0','#fff2dc',-9,.36,2,'#7a4a34',pat=lambda x,y,z:'#fff2dc' if (x*5+z*3+y*7)%15==0 else '#a68ce8' if (x*3+z*2+y)%6==0 else None,top='#fff0dc',belt='#e8587c',extra=lambda:[bloom('#ff7a9c','#ffd84a',3.4,-5.3,6.4),bloom('#fff0dc','#ffd84a',.8,-5.3,6.8),('body',{(x,0,z):'#e8587c' for x,z in((0,1),(1,0),(1,1),(2,0),(3,0),(3,1),(4,1))},(2,0,0),(0,-2.7,9.4))])
G_['sajna']=lehenga('#0f9a94','#ffd45a','#e8306a','#ffb02e',-12,.44)
B_['dak']=coatb('#e0a030','#fff4e0','#2c3a5a','#5a3420',scarf=('#c8304a','#ffe4c8'),brass='#ffe8a0',long=6)
G_['udaas']=coatg('#7f93c8','#dfe6fa',-7,.30,'#3a4468','#3a3450',extra=lambda:[bloom('#a8b4e0','#e8ecff',3.4,-5.3,6.2)])
B_['subah']=shirtb('#ffffff','#7a90b8','#8a5a3a',braces='#c8783c',pat=lambda x,y,z:'#cfe4ff' if x%2==0 else None); G_['subah']=dressg('#ffd23e','#ffffff',-8,.42,1,'#ffffff',pat=lambda x,y,z:'#ffffff' if (x*4+z*3+y*2)%11==0 else '#ff9a4a' if (x*3+z*5+y)%13==0 else None,belt='#ff7a5c',extra=lambda:[bloom('#ffffff','#ffd84a',3.4,-5.3,6.2),bloom('#ff8a7a','#ffd84a',.6,-5.3,6.7)])
B_['shaam']=kurta('#232f78','#ffcf60','#3a2a7a','#ffd878','#f4ecdc'); G_['shaam']=dressg('#d42a7c','#ffd45a',-12,.46,2,'#ffd45a',pat=lambda x,y,z:'#ffd86a' if (x*5+z*3+y*7)%13==0 else '#f04c98' if (x*3+z*2+y)%5==0 else None,belt='#ffd45a',extra=lambda:[bloom('#fff0dc','#ffd84a',3.4,-5.3,6.4),bloom('#ffb02e','#fff0dc',.8,-5.3,6.8)])
B_['reti']=withx(shirtb('#fff2dc','#a8743c','#6a3a20',inner='#ffffff'),*scarfx('#1fa09c','#ffe0a0'))
B_['barf']=coatb('#d8384a','#ffffff','#2c3a64','#4a2c20',scarf=('#ffffff','#a8d4ff'),brass='#ffffff',long=8)
B_['milan']=suitb('#fff0dc','#ffffff','#ffffff','#ff9cb8','#e8d4b8','#8a5a3c','#ff7a9c'); G_['milan']=dressg('#ffb4cc','#ffffff',-10,.46,1,'#ffffff',pat=lambda x,y,z:'#ffffff' if (x*5+z*3+y*7)%11==0 else '#ff8ab0' if (x*3+z*2+y)%6==0 else None,belt='#ffffff',extra=lambda:[bloom('#ffffff','#ffd84a',3.4,-5.3,6.4),bloom('#ff6a94','#ffd84a',.8,-5.3,6.8),bloom('#ffffff','#ffd84a',-1.6,-5.3,6.5)])

# ================= fourteenth set, made for Ranjha =================
B_['rnadi']=withx(kurta('#f6ecd6','#d89a3c','#1f6a78','#e8b84a','#3a4a8a'),pagri('#1f8a92','#ffe08a','#3ac0b8'))
B_['rped']=withx(kurta('#4a4fb0','#ffcf60','#c8502c','#ffd878','#f4ecdc'),pagri('#e8782c','#ffe08a','#ffa85a'))
B_['rmor']=withx(kurta('#ffb03c','#fff4c8','#b81c3c','#ffd45a','#fff4e0'),pagri('#c8203c','#ffe08a','#f04a5c'))
B_['rtakht']=withx(kurta('#fff4dc','#e8b040','#128a88','#f0c050','#fff4e0','#ff7a2c'),pagri('#ff7a2c','#ffe08a','#ffb04a'))
G_['hmahal']=withx(lehenga('#3a48b8','#f2d27a','#26328c','#6a7af0',-12,.42),*odhni('#4c5cd0','#f2d27a',-8,True,_ph('#f2d27a','#a8b4ff')))
G_['hrooh']=withx(lehenga('#f6f2ff','#ffd890','#d8ccff','#ffffff',-11,.42),*odhni('#ffffff','#ffd890',-7,True,_ph('#bcd4ff','#ffe0b0')))
G_['htaane']=withx(lehenga('#f4b424','#fff0c0','#d8481c','#ffd45a',-10,.36),*odhni('#ffcf3c','#e8402c',-7))
G_['hrani']=withx(lehenga('#d81c3c','#ffd86a','#a8102c','#ffb02e',-13,.50),*odhni('#ffb02e','#fff0c0',-12,False))
G_['hmor']=withx(lehenga('#12a89c','#ffe08a','#e8581c','#ff9a2c',-9,.34),*odhni('#ff6a3c','#ffe08a',-8,True,_ph('#ffd86a','#ffffff')))
G_['htakht']=withx(lehenga('#e8246c','#ffe08a','#b8145c','#ffb02e',-12,.46),*odhni('#ffb02e','#fff4d0',-6,True,_ph('#e8246c','#ffffff')))

# ================= fifteenth set, made for Reflections =================
_stars=lambda a,b:(lambda x,y,z:a if (x*5+z*3+y*7)%17==0 else b if (x*3+z*7+y*2)%29==0 else None)
B_['rwing']=shirtb('#fff6e4','#e8c078','#c88a3c',pat=lambda x,y,z:'#f4c050' if z in(2,11) or (x in(0,7) and z%3==0) else None,inner='#ffe0a0'); G_['rwing']=dressg('#fff8ec','#f4c050',-10,.40,0,'#f4c050',pat=lambda x,y,z:'#ffe2a0' if (x*5+z*3+y*7)%11==0 else None,belt='#f4c050',extra=lambda:[('head',{(x,0,0 if x%2 else 1):'#f4c050' for x in range(9)},(4.5,0,0),(0,-4.8,6.4))])
B_['rburn']=shirtb('#e8cba8','#8a6a4c','#5a3a24',pat=lambda x,y,z:'#4a2c20' if (x*7+z*5+y*3)%9==0 else '#ff8a3c' if (x*3+z*7+y*5)%23==0 else None,inner='#ffe0a0'); G_['rburn']=dressg('#f0d4b4','#6a3c28',-9,.40,0,'#6a3c28',pat=lambda x,y,z:'#5a3424' if z<-6 and (x+y+z)%2 else '#ff8a3c' if (x*5+z*3+y*7)%19==0 else None,belt='#c8783c')
B_['rgrey']=suitb('#6a7080','#5a6070','#a8aebc','#4a505e','#585e6c','#30343e','#8a90a0'); B_['rtown']=coatb('#1a8a90','#fff0d8','#2c3a64','#6a3a24',scarf=('#ff8a3c','#ffe4b8'),brass='#ffe08a',long=6)
def beret(c,d): return ('head',{**{(x,y,0):c for x in range(-1,9) for y in range(-1,9) if not(x in(-1,8) and y in(-1,8))},**{(x,y,1):c for x in range(1,9) for y in range(1,8)},(4,4,2):d},(4,4,0),(.3,.3,7.4))
G_['rred']=coatg('#e01c34','#ffd45a',-7,.36,'#2c2438','#5a1420',extra=lambda:[beret('#e01c34','#a81028'),*scarfx('#fff0e0','#ffb0a0')])
B_['rstage']=suitb('#7a1428','#c83048','#fff4e4','#1c1420','#2a1a24','#1c1218','#ffd45a')
G_['rpupp']=dressg('#7ab4f0','#ffffff',-5,.62,1,'#ff9cb8',pat=lambda x,y,z:'#ffffff' if (x+y+z)%4==0 else '#ffb4cc' if (x*3+z*5+y)%9==0 else None,top='#ff9cb8',belt='#ffffff',extra=lambda:[ribbon('#ff6a94','#fff0f4',2.4,-5.4,6.8),ribbon('#ff6a94','#fff0f4',-2.4,-5.4,6.8)],hl=7)
B_['rwood']=withx(coatb('#2c5a48','#e8d4b0','#4a3a2c','#3a2418',brass='#e8b84a',long=4),*scarfx('#c8783c','#f0c890'))
def _hood(c,d,h,m,gl):
    """black hood with horns and a white mask"""
    H={(x,y,z):(c if (x+y+z)%3 else d) for x in range(-1,9) for y in range(-1,10) for z in range(0,11) if (x in(-1,8) or y==9 or z==10) and not(z==10 and x in(-1,8))}
    N={}
    for sg in(-1,1):
        for k in range(9):
            x=int(4+sg*(3.5+min(k,5)*.75-max(0,k-5)*.6)); [N.__setitem__((x+a,2+b,k),h if k<7 else gl) for a in(0,1) for b in((0,1) if k<6 else (0,))]
    M={}
    for x in range(8):
        for z in range(0,9):
            if (x in(0,7) and z<2) or (z==0 and x in(1,6)): continue
            e=z in(4,5) and x in(1,2,5,6); M[(x,0,z)]=gl if e and z==4 else '#120c18' if e else '#c8283c' if (x in(3,4) and z in(6,7,8)) or (z==2 and x in(1,6)) else sh(m,.88) if (x,z) in((2,7),(3,3),(5,1)) else m
    return H,N,M
_H,_N,_M=_hood('#1c1628','#2a2238','#d8c8a8','#f6f0ea','#ff5a4a')
MASKV=_M
G_['rcloak']=dressg('#1c1628','#5a2c4c',-12,.52,2,'#120c18',pat=lambda x,y,z:'#2e2440' if (x*3+z*2+y)%5==0 else '#7a2c48' if (x*5+z*3+y*7)%37==0 else None,belt='#7a2c48',extra=lambda:[('head',_H,(4,4,0),(0,0,-.8)),('head',_N,(4,2,0),(0,-.6,8.6)),('body',{(x,y,0):'#2e2440' for x in range(-1,9) for y in range(-1,5)},(4,2,0),(0,0,11.4))])
G_['rhalo']=dressg('#fffaf0','#ffd45a',-12,.50,2,'#ffe8b0',pat=lambda x,y,z:'#ffe6a4' if (x*5+z*3+y*7)%13==0 else '#ffd0dc' if (x*3+z*2+y)%9==0 else None,belt='#ffd45a',extra=lambda:[bloom('#ff9cb8','#ffd84a',3.4,-5.3,6.4),bloom('#fff0dc','#ffd84a',1.0,-5.3,6.9),bloom('#ffb87a','#ffd84a',-1.4,-5.3,6.6)])
B_['rnight']=suitb('#1e2c6e','#8aa8f0','#e8f0ff','#8ac8ff','#182252','#101634','#c8e0ff'); G_['rday']=dressg('#ffc23c','#ffffff',-12,.48,0,'#ffe8a8',pat=lambda x,y,z:'#fff4c8' if (x*5+z*3+y*7)%13==0 else '#ff9a4a' if (x*3+z*2+y)%7==0 else None,belt='#ff7a4a',extra=lambda:[bloom('#ffffff','#ff9a3c',3.4,-5.3,6.4),bloom('#ff8a5a','#ffd84a',.8,-5.3,6.8)])
B_['rdawn']=suitb('#fff2e0','#ffd8c0','#ffffff','#ff8a9c','#f0dcc4','#a86a48','#ff7a9c'); G_['rdawn']=dressg('#ff9ab0','#fff0dc',-12,.48,0,'#ffe0d0',pat=lambda x,y,z:'#fff0dc' if (x*5+z*3+y*7)%12==0 else '#ff7a98' if (x*3+z*2+y)%6==0 else None,belt='#fff0dc',extra=lambda:[bloom('#ffffff','#ffd84a',3.4,-5.3,6.4),bloom('#ffd0a0','#ff8a5a',.9,-5.3,6.9),bloom('#ff6a8c','#ffd84a',-1.5,-5.3,6.6)])

# ================= sixteenth set, made for High On You =================
def _beanie(c,d): return ('head',{**{(x,y,z):(d if z<2 else sh(c,1.1 if (x+y)%2 else .92)) for x in range(-1,9) for y in range(-1,9) for z in range(4) if (z<3 or (0<=x<=7 and 0<=y<=7)) and not(z<2 and 0<=x<=7 and 0<=y<=7)},**{(x,y,4):d for x in(3,4) for y in(3,4)},**{(x,y,5):d for x in(3,4) for y in(3,4)}},(4,4,0),(0,0,5.4))
def _pcap(c,d,g): return ('head',{**{(x,y,z):(d if z==0 else c) for x in range(-1,9) for y in range(-1,9) for z in range(3) if (z==2 or x in(-1,8) or y in(-1,8))},**{(x,-2,0):d for x in range(1,7)},**{(x,-3,0):d for x in range(2,6)},(3,-2,1):g,(4,-2,1):g,(3,-2,2):g,(4,-2,2):g},(4,4,0),(0,0,5.6))
def _cape(c,f): return [('body',{(x,5+(z<-4)+(z<-9),z):(f if z<=-12 or x in(-2,9) else sh(c,1.1 if x%3 else .86)) for x in range(-2,10) for z in range(-13,12)}|{(x,y,z):(f if (x+y+z)%4 else '#2a2028') for x in range(-1,9) for y in range(-1,6) for z in(11,12) if x in(-1,0,7,8) or y in(4,5)},(4,2,0),(0,0,.4))]
B_['hcoast']=withx(coatb('#ffb81c','#fff6e4','#24386a','#ffffff',brass='#e8283c',long=12),*scarfx('#e8283c','#fff0d0'))
B_['hbahar']=shirtb('#ffffff','#e8c8a0','#8a5a3a',braces='#ff6a94',pat=lambda x,y,z:'#ffb4cc' if (x*3+z*5+y)%7==0 else None)
B_['hsawan']=withx(coatb('#ffd020','#fff4c0','#2c4a6a','#ffb000',brass='#ffffff',long=3),('head',{(x,y,z):sh('#ffd020',1.06 if (x+z)%2 else .94) for x in range(-1,9) for y in range(-1,9) for z in range(5) if (y==8 or z==4 or (x in(-1,8) and y>1))},(4,4,0),(0,.3,4.4)))
B_['hpatjhad']=withx(coatb('#9a4a20','#f4dcb0','#4a3426','#3a2418',brass='#ffd070',long=4),*scarfx('#1f8a7a','#f0e0a8'))
B_['hsiyaal']=withx(coatb('#2348a8','#ffffff','#28304c','#ffffff',scarf=('#e8304a','#ffffff'),brass='#ffffff',long=12),_beanie('#e8304a','#ffffff'))
B_['hraja']=withx(kurta('#fff2d8','#f0b840','#a01232','#ffd45a','#fff2d8'),*_cape('#b01430','#fff8ec'))
_kh=shirtb('#c0a068','#8c7044','#2a1c14',pat=lambda x,y,z:'#a88a54' if (y==0 and z in(8,9) and x in(1,2,5,6)) else '#ffd45a' if y==0 and x==4 and z%3==1 else None,inner='#c0a068')
B_['hchowki']=withx(_kh,_pcap('#a8884e','#2c2018','#ffd45a'))
G_['hbahar']=withx(lehenga('#ff8fb8','#fff0c0','#7cc85a','#fff4d8',-10,.36),*odhni('#c4f09a','#fff4d0',-7,False,_ph('#ff8fb8','#ffffff')))
G_['hsawan']=withx(lehenga('#12a8a8','#e4fff4','#0c7288','#8af4e0',-10,.36),*odhni('#ffd84a','#ffffff',-7,False,_ph('#12a8a8','#ffffff')))
G_['hpatjhad']=withx(lehenga('#e0641c','#ffe08a','#9a2418','#ffc23c',-10,.36),*odhni('#c8283c','#ffd86a',-8,False,_ph('#ffd86a','#ff9a4a')))
G_['hsiyaal']=coatg('#e0243c','#ffffff',-9,.36,'#fff4f0','#ffffff',extra=lambda:[_beanie('#ffffff','#ffd0dc'),*scarfx('#ffffff','#ffd8e0')])
G_['hsaadi']=withx(dressg('#fffcf2','#f0e4cc',-10,.26,2,'#e8d8bc'),*odhni('#ffffff','#f4e8d0',-8,False),('head',{**{(x,0,z):('#ff9a14' if (x+z)%2 else '#ffb83c') for x in range(4) for z in range(4) if not(x in(0,3) and z in(0,3))},**{(x,-1,z):'#ffc85a' for x in(1,2) for z in(1,2)}},(2,0,2),(4.0,-4.0,6.0)))
_stp=lambda x,y,z:'#f8f4ec' if (z//2)%2 else '#1a1c28'
G_['hchor']=dict(body=lambda x,y,z:SG if z>10 else _stp(x,y,z),bodyO=lambda x,y,z:'#e8304a' if z==2 else None if z>10 else _stp(x,y,z) if z>2 else '#1a1c28',arm=hands(_stp,SG),armO=lambda x,y,z:'#1a1c28' if z<3 else _stp(x,y,z),leg=shoes(cloth('#1c1e2c',.05),'#e8304a','#ffffff',1),legO=none,
 extra=lambda:[longhair(8),beret('#1c1e2c','#e8304a'),('head',{(x,0,z):'#12131c' for x in range(8) for z in(1,2,3,4) if not(z in(2,3) and x in(1,2,5,6)) and not(z==1 and x in(3,4))},(4,0,0),(0,-4.32,0)),('body',{(x,y,z):'#e8304a' for x in range(-1,9) for y in range(-1,5) for z in(0,) if x in(-1,8) or y in(-1,4)},(4,2,0),(0,0,11.0))])

# ================= seventeenth set, made for Ambarsariya: Punjabi suits, the kohl seller =================
def salwar(c,trim,pant,shoe,z1=-7,fl=.22,pat=None,belt=None):
    """long kameez over a salwar, full sleeves"""
    return dict(dressg(c,trim,z1,fl,2,shoe,pat=pat,belt=belt or sh(c,.9)),leg=shoes(cloth(pant),shoe,sh(shoe,.7),1))
def gutt(c,c2='#ffe08a'):
    """plait over the shoulder with a coloured paranda"""
    H=('#7a3a22','#8e4829','#693019','#a0552f'); return ('body',{(x,y,z):(H[(x+y+z)%4] if (z%3) else sh(H[0],.8)) if z>-3 else (c2 if z in(-3,-4,-9) else sh(c,1.1 if (x+z)%2 else .9)) for x in(0,1) for y in(0,1) for z in range(-12,10) if not(z<-9 and x+y==2)},(1,1,0),(-3.0,-3.1,1.2))
def _goldc(c):
    if c is None: return None
    c=c.lstrip('#'); l=(int(c[:2],16)*.3+int(c[2:4],16)*.59+int(c[4:],16)*.11)/255; l=.30+.70*l; return '#%02x%02x%02x'%(int(255*min(1,l*1.12)),int(206*l),int(84*l*l+20*l))
def golden(d,who='girl'):
    """the same person cast in gold"""
    r={k:(lambda f:lambda x,y,z:_goldc(f(x,y,z)))(d[k]) for k in('body','bodyO','arm','armO','leg','legO')}; r['face']=lambda x,y,z:_goldc(FACE[who](x,y,z)); r['hair']=lambda x,y,z:_goldc(FACE[who+'_hair'](x,y,z)); o=d.get('extra',lambda:[]); r['extra']=lambda:[(p,{k:_goldc(v) for k,v in V.items()},a,b) for p,V,a,b in o()]; return r
def apron(c,t): return ('body',{(x,0,z):(t if z in(-6,8) or x in(0,7) else c) for x in range(8) for z in range(-6,9) if not(z>5 and x in(0,7))},(4,0,0),(0,-3.0,0))
B_['asurma']=withx(kurta('#fff2dc','#e8b040','#0c8a7c','#ffd45a','#f4ecdc'),pagri('#ff7a1c','#ffe08a','#ffa04a'))
B_['akaam']=withx(shirtb('#f4e6cc','#2c62b0','#4a2c1c',braces='#2c62b0'),apron('#2c62b0','#ffd45a'),pagri('#e8b81c','#ffffff'))
B_['asona']=golden(B_['akaam'],'boy')
B_['atoofan']=withx(kurta('#ffffff','#ffd45a','#7a1a6a','#ffd45a','#fff4e0'),pagri('#12a89c','#ffe08a','#4ad0c4'))
B_['achaand']=withx(shirtb('#fff4e0','#3c4c8c','#5a3a24',braces='#e0602c'),pagri('#e0382c','#ffe08a','#ff7a5a'))
B_['anasha']=withx(kurta('#fff4dc','#e8b040','#1c3c9c','#ffd45a','#fff4e0'),pagri('#d01c4c','#ffe08a','#ff5a84'))
B_['adukaan']=withx(shirtb('#fff0d4','#7a5030','#4a2c1c'),apron('#d0381c','#ffd45a'),pagri('#ffc21c','#ffffff','#ffd85a'))
_dt=lambda a,b=None:(lambda x,y,z:a if (x*5+z*3+y*7)%11==0 else b if b and (x*3+z*7+y*5)%13==0 else None)
G_['asurma']=withx(salwar('#7cdcc0','#ffffff','#ff5f9c','#ffd45a',pat=_dt('#ffffff','#ffd45a')),*odhni('#ff4f92','#ffe08a',-6,False,_ph('#ffd640','#ffffff')),gutt('#ff4f92'))
G_['akaam']=withx(salwar('#4a9cf0','#ffffff','#fff4e4','#ffffff',pat=_dt('#ffffff')),*odhni('#ffd23c','#ffffff',-6,False),gutt('#ffd23c','#ffffff'))
G_['asona']=golden(G_['akaam'])
G_['atoofan']=withx(salwar('#e0246c','#ffd86a','#ffb02e','#ffd86a',pat=_dt('#ffd86a','#ff9ac8')),gutt('#18b0a4'),bloom('#ffd640','#ff8a1e',3.4,-5.3,6.0),bloom('#ffffff','#ffd640',1.0,-5.3,6.7))
G_['achaand']=withx(salwar('#cfe0ff','#ffffff','#6a80f0','#ffffff',pat=_dt('#ffffff','#8aa4ff')),*odhni('#4c62e0','#ffffff',-7,False,_ph('#ffffff','#a8c0ff')),gutt('#8aa4ff','#ffffff'))
G_['anasha']=withx(salwar('#a80f3c','#ffd86a','#ffb02e','#ffd86a',pat=_dt('#ffd86a')),*odhni('#d01c50','#ffd86a',-7,True,_ph('#ffd86a','#ff8ab0')))
G_['adukaan']=withx(salwar('#fffaf0','#ff4f92','#ff8a3c','#ffd45a',pat=_dt('#ff4f92','#18b0a4')),*odhni('#ffffff','#ff4f92',-7,False,lambda x,y,z:('#ff4f92','#ffc21c','#18b0a4','#7a4ae0')[(x+z)%4] if (x*2+z)%5==0 else None),gutt('#ff4f92'))

# ================= eighteenth set, made for M: Turkish bazaar, wish tree, clay and tiles, boat bed, tulips, tea, Cappadocia, cistern, star dance =================
def yelek(c,vest,trim,sash,pant,shoe):
    """shirt, embroidered waistcoat, wide sash, loose trousers"""
    S=cloth(c,.05); V=cloth(vest,.07); PN=cloth(pant,.08)
    return dict(body=lambda x,y,z:SB if y==0 and x in(3,4) and z>9 else S(x,y,z),bodyO=lambda x,y,z:(sash if (x+z)%3 else sh(sash,1.25)) if z<=2 else None if y==0 and x in(3,4) else trim if (y==0 and x in(2,5)) or z==3 or (z in(7,8) and (x+z)%3==0 and y in(0,3)) else V(x,y,z),arm=hands(S,SB),armO=lambda x,y,z:None if z<3 else trim if z==3 else S(x,y,z),leg=shoes(PN,shoe,sh(shoe,.6),1),legO=lambda x,y,z:PN(x,y,z) if z>3 else None)
def coinband(c='#ffd45a',d='#fff0b0'): return ('head',{**{(x,0,1):c for x in range(8)},**{(x,0,0):d for x in range(0,8,2)}},(4,0,0),(0,-4.75,6.3))
def beadneck(): return ('body',{(0,0,0):'#1034c0',(1,0,0):'#1034c0',(0,0,1):'#1034c0',(1,0,1):'#ffffff'},(1,0,0),(0,-3.2,8.2))
def bowtie(c): return ('body',{(0,0,0):c,(0,0,1):c,(1,0,0):sh(c,.75),(2,0,0):c,(2,0,1):c},(1.5,0,0),(0,-3.3,9.6))
_iz=lambda x,y,z:'#e83a2c' if (x*3+z*2+y)%11==0 else '#1c4fc4' if (x*3+z*2+y)%11 in(3,8) else '#2ab8d0' if (x*3+z*2+y)%11==5 else None
def _st(*c): return lambda x,y,z:c[(x+z)%len(c)] if (x*5+z*3+y*2)%17==0 else None
B_['mcarsi']=yelek('#fff6e4','#a81c2c','#ffc84a','#1c6a8c','#2c2c50','#7a3a1c'); G_['mcarsi']=dressg('#12a4a0','#ffc84a',-10,.32,2,'#ffc84a',pat=_st('#ffc84a','#fff0c0','#ff7a5a'),belt='#ffc84a',extra=lambda:[coinband()])
B_['mnazar']=withx(shirtb('#fffaf0','#d0b484','#a86a3c',short=True),beadneck()); G_['mnazar']=dressg('#fbfdff','#1c5ad0',-8,.36,1,'#e8c890',pat=lambda x,y,z:'#1c5ad0' if z in(-5,-4) and (x+y+z)%2 else '#58c0f4' if (x*3+z*2+y)%9==0 else None,belt='#1c5ad0',extra=lambda:[bloom('#ff5a9c','#ffd84a')])
B_['mcomlek']=withx(shirtb('#f0e0c4','#5a4030','#3a2418',pat=None),apron('#7a8c5c','#5c6c44')); G_['mcomlek']=withx(dressg('#f0c890','#c86a3c',-7,.28,2,'#7a4428',pat=_st('#d8743c','#fff0d8')),apron('#c85a44','#a04030'),bloom('#fff4dc','#ffb84a'))
B_['mcini']=kurta('#f6fbff','#1c4fc4','#1a44b8','#2ab8d0','#1c3c8c'); B_['mcini']['bodyO']=(lambda f:lambda x,y,z:(_iz(x,y,z) if x not in(3,4) and z>1 else None) or f(x,y,z))(B_['mcini']['bodyO']); G_['mcini']=dressg('#fbfdff','#1c4fc4',-11,.34,2,'#1c4fc4',pat=_iz,belt='#e83a2c',extra=lambda:[coinband('#2ab8d0','#ffffff')])
B_['mgece']=withx(shirtb('#4668d8','#4668d8','#f0e4d0',pat=lambda x,y,z:'#fff0b0' if (x*3+z*5+y)%13==0 else None),nightcap('#4668d8','#ffffff','#ffe08a')); G_['mgece']=dressg('#ffd0e0','#ffffff',-8,.30,2,'#ffffff',pat=lambda x,y,z:'#ffffff' if (x*3+z*5+y)%13==0 else '#ff8ab0' if (x*3+z*5+y)%13==6 else None,extra=lambda:[ribbon('#ff7aa8','#ffffff')])
B_['mlale']=withx(shirtb('#ffe88a','#4a7ac0','#8a5a34',braces='#ffffff'),strawhat('#e8344c')); G_['mlale']=dressg('#ff5a6c','#ffffff',-7,.42,1,'#ffffff',pat=lambda x,y,z:'#ffe08a' if (x*3+z*4+y)%13==0 else '#ffffff' if (x*3+z*4+y)%13==6 else None,belt='#ffffff',extra=lambda:[bloom('#ffe25a','#ffffff'),bloom('#ff9ac0','#ffe25a',1.0,-5.3,6.6)])
B_['mcay']=withx(shirtb('#fffaf0','#3c2030','#2a1810',braces='#5a2438'),bowtie('#e0283c')); G_['mcay']=dressg('#18a090','#fff4e0',-7,.44,1,'#fff4e0',pat=lambda x,y,z:'#fff4e0' if (x*3+z*5+y*2)%11==0 else None,belt='#ffcf5a',extra=lambda:[ribbon('#fff4e0','#ffcf5a')])
B_['mkapa']=coatb('#ead4ac','#fffaf0','#a8805a','#6a3c20',scarf=('#2c8c9c','#ffffff'),brass='#c89a5a'); G_['mkapa']=dressg('#e02c3c','#ffd86a',-12,.40,2,'#ffd86a',pat=_st('#ff9a5a','#ffd86a','#ff6a7a'),belt='#ffd86a',extra=lambda:[coinband(),bloom('#ff4a5c','#ffd84a')])
B_['msarnic']=coatb('#34466c','#e8dcc4','#283250','#4a2c1c',scarf=('#e02c3c','#ff9a5a'),brass='#ffd070')
B_['mdans']=suitb('#f8f4ea','#ffd86a','#2c3c9c','#ffd86a','#f4f0e6','#c89a40','#ffd86a'); G_['mdans']=dressg('#3444c8','#ffd86a',-12,.46,1,'#ffd86a',pat=lambda x,y,z:'#ffe9a0' if (x*5+z*3+y*2)%13==0 else '#8a6aff' if (x*5+z*3+y*2)%13 in(4,9) else '#5a78f0' if (x+z)%4==0 else None,belt='#ffd86a',extra=lambda:[coinband('#ffd86a','#ffffff'),bloom('#ff6aa8','#ffd84a')])
G_['mnur']=golden(G_['mdans'])

# ================= nineteenth set, made for We Don't Talk Anymore: hoodie, raincoat, pier whites, clock waistcoat, snow coat, flower dress, the new boy =================
def hoodie(c,d,pant,shoe):
    H=knit(c); PN=cloth(pant)
    return dict(body=H,bodyO=lambda x,y,z:sh(c,.78) if z in(0,1) or (y==0 and z in(2,3,4) and x in(1,6)) or (y==0 and z==5 and 1<=x<=6) else '#ffffff' if y==0 and x in(3,4) and z in(8,9) and (x==3 or z==9) else H(x,y,z),arm=hands(H,SB,sh(c,.78)),armO=lambda x,y,z:None if z<3 else sh(c,.78) if z==3 else H(x,y,z),leg=shoes(PN,shoe),legO=lambda x,y,z:sh(pant,1.25) if z==3 else None,
     extra=lambda:[('body',{(x,y,z):sh(c,.9+.08*((x+y)%2)) for x in range(-1,9) for y in range(0,6) for z in range(3) if (x in(-1,8) or y in(4,5)) and not(y==5 and x in(-1,8))},(4,2,0),(0,0,9.8))])
_blond=lambda x,y,z:(lambda c:c if z>=6 else (c if (z==5 and x in(0,1,2,6,7)) or (z==4 and x in(0,7)) else None) if y==0 else (c if z>=2 else None) if y>=5 else (c if z>=3+(y<3) else None))(('#e8bc5c','#d8a848','#f4cc74','#c89a3c')[(x*3+y*5+z*2)%4])
_nf=face(['HHHHHHHH','HHHHHHHH','HSSSSSSH','SBBSSBBS','SWESSEWS','SWeSSeWS','SSSSSSSS','SSSSSSSS'],{'H':'#d8a848','S':'#efc49c','B':'#c8963c','W':'#ffffff','E':'#2468b0','e':'#6ab0f0'},'#efc49c')
def newguy(d): return dict(d,face=lambda x,y,z:'#c9765e' if y==0 and z==1 and 3<=x<=4 else _nf(x,y,z),hair=_blond)
B_['wflat']=hoodie('#6c7896','#ffffff','#2c3044','#f4f4f4')
B_['wrain']=coatb('#2c3a5c','#8a94a8','#22283c','#2a1c18',brass='#8a94a8')
B_['wpier']=shirtb('#fffaf0','#c8a878','#8a5a34',pat=None,short=False,inner='#ffffff')
B_['wclock']=withx(yelek('#f6eedc','#24346c','#ffc84a','#7a2a3c','#2a2a44','#5a3420'),bowtie('#b02c40'))
B_['wsnow']=withx(coatb('#3a4a78','#f4eee0','#232840','#3a2418',scarf=('#e0344a','#ffd8c0'),brass='#ffd070',long=12),('head',{(x,y,2):'#ffffff' for x in range(8) for y in range(8) if (x*3+y*5)%4},(4,4,0),(0,0,6.4)))
G_['wrain']=coatg('#ffc21c','#ff8a1c',-6,.32,'#2c3a5c','#e8344e',inner='#ffffff',extra=lambda:[beret('#ff5a7c','#ffb0c0')])
G_['wpier']=dressg('#ffb89a','#fff4e4',-9,.38,1,'#fff0dc',pat=lambda x,y,z:'#fff4e4' if (x*3+z*4+y)%11==0 else '#ff8a7a' if (x*3+z*4+y)%11==5 else None,belt='#fff4e4',extra=lambda:[bloom('#ffffff','#ffd84a'),bloom('#ff8a9a','#ffe08a',1.0,-5.3,6.6)])
G_['wsnow']=coatg('#e83a52','#fff4ea',-8,.34,'#fff0ec','#fff4ea',extra=lambda:[_beanie('#fff4ea','#ffd0d8'),*scarfx('#fff4ea','#ffc0cc')])
G_['wbloom']=dressg('#fff6fa','#ff8ab8',-10,.46,1,'#ffe0b0',pat=lambda x,y,z:'#ff7aa8' if (x*3+z*5+y*2)%11==0 else '#ffc84a' if (x*3+z*5+y*2)%11==4 else '#8ad0a0' if (x*3+z*5+y*2)%11==8 else None,belt='#ff8ab8',extra=lambda:[bloom('#ff7aa8','#ffe25a',3.4,-5.3,6.0),bloom('#ffffff','#ffc84a',1.2,-5.3,6.8),bloom('#ffb0d0','#ffe25a',-1.2,-5.3,6.8),bloom('#ff9a7a','#fff0a0',-3.4,-5.3,6.0)])
B_['wnewrain']=newguy(coatb('#141c34','#f0ece4','#20263c','#2a1c18',scarf=('#2aa0b0','#d8f8ff'),brass='#ffd070',long=4))
B_['wnewsun']=newguy(shirtb('#ffeccc','#5a86b8','#9a6438',braces='#c8743c',pat=lambda x,y,z:'#ffffff' if (x+z)%4==0 else None))

# ================= twentieth set, made for Something About You: bar, candy, snow, jumpers, light floor, dream gown, flower gown, runway =================
def shades(c='#1c1424',l='#ff6ab0'): return ('head',{**{(x,0,z):l if (x+z)%3==0 else c for x in(0,1,2,5,6,7) for z in(0,1)},**{(x,0,1):c for x in(3,4)},**{(x,y,1):c for x in(-1,8) for y in range(0,5)}},(4,0,0),(0,-4.7,3.2))
def tiara(c,d): return ('head',{**{(x,y,0):c for x in range(-1,9) for y in range(-1,9) if x in(-1,8) or y in(-1,8)},**{(x,-1,1):c for x in(1,2,3,4,5,6)},**{(x,-1,2):d for x in(3,4)},(2,-1,2):c,(5,-1,2):c,(3,-1,3):d,(4,-1,3):d},(4,4,0),(0,0,6.7))
def wreath(cs): return ('head',{**{(x,y,z):cs[(x*3+y*5+z*7)%len(cs)] for x in range(-1,9) for y in range(-1,9) for z in(0,1) if (x in(-1,8) or y in(-1,8)) and (z==0 or (x+y)%2==0)}},(4,4,0),(0,0,6.6))
_dot=lambda a,b,n=11:lambda x,y,z:a if (x*3+z*5+y*2)%n==0 else b if (x*3+z*5+y*2)%n==5 else None
B_['ybar']=withx(yelek('#fffaf0','#7a1c34','#ffc84a','#2c1c2c','#241c2c','#1c1418'),bowtie('#ffc84a')); G_['ybar']=dressg('#0e9c74','#ffd86a',-10,.36,1,'#ffd86a',pat=lambda x,y,z:'#5af0c0' if (x*5+z*3+y*2)%13==0 else '#0a7c5c' if (x+z)%5==0 else None,belt='#ffd86a',extra=lambda:[bloom('#ff5a8a','#ffe08a')])
B_['ycandy']=withx(shirtb('#fff6fa','#7ab8f0','#ffffff',pat=lambda x,y,z:'#ff9ac4' if x%3==0 else None),bowtie('#5ad8c0')); G_['ycandy']=dressg('#ffb0d4','#ffffff',-7,.50,1,'#ffffff',pat=lambda x,y,z:('#ffffff','#7ae8cc','#ffe06a','#ff6a9a')[(x+z*2+y)%4] if (x*3+z*5+y*2)%7==0 else None,belt='#7ae8cc',extra=lambda:[ribbon('#7ae8cc','#ffffff')])
def _bean(c,d): return ('head',{**{(x,y,z):(d if z<2 else c if (x+y+z)%3 else sh(c,1.15)) for x in range(-1,9) for y in range(-1,9) for z in range(4) if not(x in(-1,8) and y in(-1,8)) and (z<3 or (0<=x<8 and 0<=y<8))},**{(x,y,z):'#ffffff' for x in(3,4) for y in(3,4) for z in(4,5)}},(4,4,0),(0,.3,5.6))
B_['ysnow']=withx(coatb('#2c6a9c','#fff0dc','#24304c','#5a3a24',scarf=('#ffb02c','#fff4dc'),brass='#ffd070',long=4),_bean('#ffb02c','#fff4dc')); G_['ysnow']=coatg('#e8304c','#fff8f0',-7,.34,'#fff0ec','#fff8f0',extra=lambda:[_bean('#fff8f0','#ffd0dc'),*scarfx('#fff8f0','#ffb0c0')])
B_['yknit']=shirtb('#c8782c','#2c4468','#6a4028',pat=lambda x,y,z:'#fff4e0' if z in(7,8) and (x+y+z)%2 else '#a85c1c' if z in(6,9) else None); B_['yknit']['body']=B_['yknit']['bodyO'] if False else B_['yknit']['body']
G_['yknit']=dressg('#f4ecdc','#e8506a',-6,.26,2,'#c87a4c',pat=lambda x,y,z:'#e8506a' if z in(6,-3) and (x+y)%2 else '#ffb0c0' if z in(7,-4) and (x+y)%3==0 else None,belt='#e8dcc4',extra=lambda:[ribbon('#e8506a','#ffd0d8')])
B_['ydisco']=withx(suitb('#8a5cf0','#ff7ad0','#fff6ff','#ff4aa8','#7a4ce0','#ffffff','#4af0ff'),shades('#241838','#4af0ff')); G_['ydisco']=dressg('#ff4aa8','#ffe06a',-6,.42,1,'#ffffff',pat=lambda x,y,z:('#ffd0f0','#ffe06a','#4af0ff','#ff8ad0')[(x*7+z*3+y)%4] if (x+z+y)%2==0 else None,belt='#ffe06a',extra=lambda:[tiara('#ffe06a','#4af0ff')])
B_['ydream']=suitb('#a8c8ff','#ffffff','#fff6fa','#ff9ac8','#c4dcff','#ffffff','#ffd0e8'); G_['ydream']=dressg('#fff4fc','#ffffff',-12,.60,1,'#ffe8b0',pat=lambda x,y,z:'#ffc8e8' if z<-7 and (x+y)%2 else '#d8e4ff' if z<-3 and (x*3+z+y)%5==0 else '#ffe9a0' if (x*3+z*5+y*2)%13==0 else None,belt='#ffe08a',extra=lambda:[tiara('#ffe08a','#ffffff')])
B_['yrose']=shirtb('#fff4e4','#c89a6a','#7a4a2c',braces='#8a5a3a'); G_['yrose']=dressg('#fff0f4','#ff7aa8',-11,.50,1,'#ffe0b0',pat=lambda x,y,z:('#ff5a8c','#ffb84a','#ff9ac8','#7ad09a')[(x+y+z)%4] if (x*3+z*5+y*2)%6==0 else None,belt='#ff9ac8',extra=lambda:[wreath(('#ff5a8c','#ffffff','#ffc84a','#ff9ac8','#7ad09a'))])
B_['yrun']=coatb('#1c1c2c','#ff4a6a','#24243a','#ffffff',brass='#ffd070',long=99); G_['yrun']=dressg('#e81c3c','#ffd86a',-12,.44,0,'#ffd86a',pat=lambda x,y,z:'#ffd86a' if (x*5+z*3+y*2)%17==0 else '#ff5a6a' if (x+z*2)%7==0 else None,belt='#ffd86a',extra=lambda:[tiara('#ffd86a','#ffffff')])
# ================= Tribute to a captain (2026-12-29): one man at every age. Plain kits, a 7, no crests, no sponsors =================
SD='#bd8760'                                                     # his skin; song.py sets LID['boy']=SD
def _tan(d):
    r=dict(d)
    for k in('body','bodyO','arm','armO','leg','legO'): r[k]=(lambda f:lambda x,y,z:SD if f(x,y,z)==SB else f(x,y,z))(d[k])
    return r
_dp=lambda h,b,g=None:{'H':h,'S':SD,'B':b,'W':'#ffffff','E':'#2a1710','e':'#5a3420','M':'#96503c','D':'#ae7852','G':g or '#ae7852','g':sh(g,1.35) if g else '#ae7852'}
_dr=lambda a,b:['HHHHHHHH','HHHHHHHH','HSSSSSSH','SBBSSBBS','SWESSEWS','SWeSSeWS',a,b]
def dface(h,b,beard=None): return face(_dr('GSSMMSSG','GGgGGgGG') if beard=='thin' else _dr('GgSMMSgG','GGgGGgGG') if beard else _dr('DSSMMSSD','DDSSSSDD'),_dp(h,b,{'thin':'#3a2a22','grey':'#8c8884',None:None}[beard]),SD)
def dhair(cs,low=1,side=None):
    def f(x,y,z):
        c=cs[(x*3+y*5+z*2)%len(cs)]
        if side and z<=4 and (x in(0,7) or y>=6): c=side[(x+y+z)%len(side)]
        if z>=6: return c
        if y==0: return c if z==5 and x not in(4,5) or (z==4 and x in(0,7)) else None
        if y>=5: return c if z>=low+(x%2) else None
        return c if z>=3+(y<3) else None
    return f
_blk=('#1c1512','#2a1e18','#120d0b','#33251d'); _lng=('#2e1a12','#4a2a1a','#5e361f','#3a2115','#6e4226'); _gry=('#8e8a86','#66625e','#a8a4a0'); _slt=('#2c2624','#4a4442','#1e1a18','#6e6864')
def dlong(x,y,z):                                                # long hair, parted, open over the ears
    c=_lng[(x*3+y*5+z*2)%5]
    if z>=6: return c
    if y==0: return c if (z==5 and x not in(3,4)) or x in(0,7) and z>=2 else None
    return c if y>=2 or z>=1 else c
def dlocks(l=4):                                                 # and down to the shoulders behind
    return ('hair',{(x,y,z):_lng[(x*2+z*3+y)%5] for x in range(8) for y in(0,1) for z in range(-l,1) if not(z==-l and x%2)}|{(x,y,z):_lng[(x+z*3+y)%5] for x in(0,7) for y in(-3,-2,-1) for z in range(-l+1,1)},(4,0,0),(0,1.6,.4))
_n7b={(x,10) for x in(2,3,4,5)}|{(2,9),(3,8),(3,7),(4,6),(4,5),(4,4)}; _n7f={(x,8) for x in(2,3,4,5)}|{(5,7),(4,6),(4,5),(3,4),(3,3)}
def ckit(c,trim,pant,num,fc,hr,shoe='#f4f4f4',pads=False,gloves=None,ex=(),long=False,front=True):
    CL=cloth(c,.05); PN=cloth(pant,.04)
    pat=lambda x,y,z:num if (y==3 and (x,z) in _n7b) or (front and y==0 and (x,z) in _n7f) else trim if (x in(0,7) and y in(1,2)) or z==1 else None
    d=shirtb(c,pant,shoe,pat=pat,short=not long); o0=d['body']
    d['body']=lambda x,y,z:sh(c,.8) if z==0 else o0(x,y,z)
    d['armO']=lambda x,y,z:(gloves if z<4 else trim if z==4 else None) if gloves and z<5 else None if z<(3 if long else 7) else trim if z==(3 if long else 7) else CL(x,y,z)
    if gloves: a0=d['arm']; d['arm']=lambda x,y,z:gloves if z<4 else a0(x,y,z)
    d['legO']=(lambda x,y,z:(sh('#f6f4ee',1.0 if x%2 else .86) if y==0 or (x in(0,3) and y==1) else ('#d8d4c8' if z in(3,7) else None)) if z<10 else None) if pads else (lambda x,y,z:trim if y in(1,2) and x==3 and z>3 else None)
    d=_tan(d); d['face']=fc; d['hair']=hr
    return withx(d,*ex) if ex else d
def helmet(c,g='#c8ccd4'):
    R_h=[(-1,8,-1,8),(-1,8,-1,8),(-1,8,-1,8),(-1,8,-1,8),(0,7,0,7),(1,6,1,6)]; V={}
    for z,(x0,x1,y0,y1) in enumerate(R_h):
        for x in range(x0,x1+1):
            for y in range(y0,y1+1):
                if (x in(x0,x1) or y in(y0,y1) or z>=4) and not(z<4 and x in(-1,8) and y in(-1,8)): V[(x,y,z)]=sh(c,1.10 if (x+y+z)%3 else .92)
    for x in range(0,8): V[(x,-2,0)]=V[(x,-3,0)]=sh(c,.72)
    for z in(-1,-2,-3,-4):
        for y in range(1,9): 
            if z>-3 or y>3: V[(-1,y,z)]=V[(8,y,z)]=sh(c,.86)
    for x in range(0,8): V[(x,-3,-4)]=g
    for x in(-1,8):
        for y in range(-3,2): V[(x,y,-4)]=g
    return ('head',V,(4,4,0),(0,0,5.0))
def capx(c,d): return _pcap(c,d,d)
YEL,BLU,NVY='#ffcf12','#1c62d8','#14285a'
_old=(dface('#6e6864','#4a4442','grey'),dhair(_slt,1,_gry)); _mid=(dface('#1c1512','#1c1512','thin'),dhair(_blk,2)); _yng=(dface('#2e1a12','#2a1810'),dlong)
B_['dtee']=dict(_tan(shirtb('#39424e','#23272e','#e8e8e8',short=True)),face=_old[0],hair=_old[1])
B_['dyel']=ckit(YEL,NVY,YEL,NVY,*_old)
B_['dbat']=ckit(YEL,NVY,YEL,NVY,*_old,pads=True,gloves='#f4f0e4')
B_['dfive']=ckit(YEL,NVY,YEL,NVY,*_mid)
B_['dkid']=dict(_tan(shirtb('#f2ead8','#6a7a4a','#7a4a2c',short=True,shorts=True,pat=lambda x,y,z:'#c84a3a' if z in(5,6) else None)),face=dface('#1c1512','#1c1512'),hair=dhair(_blk,2))
B_['dfan']=dict(ckit(YEL,NVY,'#3a5a9a',NVY,dface('#1c1512','#1c1512'),dhair(_blk,2)))
_rl=_tan(coatb('#20242e','#f4f2ea','#1a1d26','#141414',brass='#e8c060',long=5)); B_['drail']=withx(dict(_rl,face=_yng[0],hair=_yng[1]),dlocks(3))
B_['dnet']=ckit(BLU,'#ff9a2a',BLU,'#ffffff',*_yng,ex=(dlocks(4),),pads=True,gloves='#f4f0e4')
B_['dcup']=ckit(BLU,'#ff9a2a',BLU,'#ffffff',*_yng,ex=(dlocks(4),))
B_['dsix']=ckit(BLU,'#ff9a2a',BLU,'#ffffff',dface('#1c1512','#1c1512'),dhair(_blk,2),ex=(helmet('#16408e'),),pads=True,gloves='#f4f0e4')
_wh=_tan(suitb('#f8f6f0','#e8e4da','#2a68d8','#2a68d8','#2a4a9a','#f4f4f4','#e8b040')); B_['dwhite']=dict(_wh,face=_mid[0],hair=_mid[1])
def _mate(sk,h,c=BLU,tr='#ff9a2a',cap=False):                    # team mates: other skin, other hair, no number
    f=face(_dr('DSSMMSSD','DDSSSSDD'),dict(_dp(h,h),S=sk,D=sh(sk,.9)),sk); d=ckit(c,tr,c,c,f,lambda x,y,z:sh(h,1.2 if (x+z)%3 else .9) if z>=6 or (y>=5 and z>=2) or (y>0 and z>=4) else None,front=False)
    for k in('body','arm'): d[k]=(lambda g:lambda x,y,z:sk if g(x,y,z)==SD else g(x,y,z))(d[k])
    return withx(d,capx(c,sh(c,.7))) if cap else d
B_['dm1']=_mate('#a87048','#171210'); B_['dm2']=_mate('#d09a70','#2a1c14',cap=True); B_['dm3']=_mate('#8c5a38','#0f0c0a'); B_['dm4']=_mate('#c89066','#3a2418')
# ---- Nazar Na Lag Jaaye: one set of clothes for each world of the game. She wears no red dot here: the black one is the story
def _nodot(d): o=d['extra']; return dict(d,extra=lambda:[q for q in o() if not(q[0]=='head' and q[3][2] in(4.6,5.8))])
B_['zgul']=kurta('#fbeedd','#e8a0b8','#c8587e','#ffe0a0','#f6ead6'); G_['zgul']=withx(_nodot(lehenga('#f49cc0','#ffe8b0','#d8568c','#fff0f6',-11,.40)),bloom('#ffd8ea','#f48cbc',3.6,-5.0,5.6))
def armour(c,d,e,pant,edge):
    A=cloth(c,.05); return dict(body=cloth(d,.05),bodyO=lambda x,y,z:edge if z in(0,) or (z==11 and x in(1,6)) else e if y==0 and (x,z) in((3,7),(4,7),(3,8),(4,8),(2,8),(5,8),(3,6),(4,6)) else sh(c,.72) if z==4 or (y==0 and x in(0,7)) else A(x,y,z),arm=hands(cloth(d,.05),SB),armO=lambda x,y,z:edge if z==8 else A(x,y,z) if z>8 or 2<z<6 else sh(c,.72) if z==2 else None,leg=shoes(cloth(pant,.05),c,sh(c,.6),3),legO=lambda x,y,z:edge if z==5 else A(x,y,z) if z>7 or z<4 else None,extra=lambda:[('body',{(x,y,z):A(x,y,z) if x in(-3,-2,9,10) else c for x in(-3,-2,-1,8,9,10) for y in range(-1,5) for z in(0,1)},(4,2,0),(0,0,10.2)),('body',{(x,0,z):sh('#8a1420',1.1 if (x+z)%3 else .85) for x in range(-1,9) for z in range(-7,12)},(4,0,0),(0,2.9,.4))])
B_['zjung']=armour('#4a4654','#2a2632','#f0b83c','#2c2834','#c88a3c'); G_['zjung']=dressg('#a8141e','#f0a83c',-10,.30,2,'#5a1a14',pat=lambda x,y,z:'#e8722c' if z<-5 and (x*3+y*5+z*7)%5==0 else None,belt='#f0b83c')
def _scarf(a,b): return ('body',{(x,y,z):(a if (x+z*2)%4 else b) for x in range(-1,9) for y in range(-1,5) for z in range(2) if x in(-1,8) or y in(-1,4)},(4,2,0),(0,0,10.6))
B_['zurr']=withx(jacketb('#f4f6fa','#f4f6fa','#4a9cd8','#cfe4f4','#5a7ea8','#7a5a3c'),_scarf('#4a9cd8','#ffffff')); G_['zurr']=withx(dressg('#eaf4ff','#6ab4ec',-10,.36,2,'#ffffff',pat=lambda x,y,z:'#b8dcf8' if (x+y*2+z)%5==0 else None),_scarf('#ffd8e8','#ffffff'))
B_['zreg']=withx(shirtb('#fbf4e4','#c8a468','#8a5a34',pat=lambda x,y,z:'#e0b868' if y==0 and x in(2,5) and z<9 else None),_scarf('#e0702c','#f8c860')); G_['zreg']=withx(_nodot(lehenga('#f0982c','#fff0b0','#c84a1c','#fbe4b0',-11,.36)),bloom('#ffd860','#ff8a2c',3.6,-5.0,5.6))
B_['zbel']=kurta('#1c7a68','#a8e07a','#0f5548','#c8f08a','#e8f0dc'); G_['zbel']=withx(dressg('#58a844','#d8f4a0',-10,.38,1,'#3a6a2c',pat=lambda x,y,z:'#8cd068' if (x*2+y+z*3)%7==0 else '#ffb0dc' if (x*5+y*3+z*7)%23==0 else None),wreath(('#ff9ad0','#ffffff','#ffd860')))
B_['zant']=withx(coatb('#1c1828','#4a3470','#181422','#100c18',brass='#c070ff',long=4)); G_['zant']=dressg('#5a30a8','#e0b0ff',-11,.40,2,'#2c1858',pat=lambda x,y,z:'#e8c8ff' if (x*7+y*3+z*5)%17==0 else sh('#7a48d0',.9) if z<-6 and (x+y)%2 else None,belt='#ff8ae0')
# ---- Perfume: one set of clothes for each world he walks through, her red lehenga and four friends at the end
B_['pgar']=shirtb('#fff2de','#8c5a44','#5a3420',pat=lambda x,y,z:'#f0a8b8' if (x+z*3)%7==0 and z<11 else None,inner='#ffffff'); G_['pgar']=withx(dressg('#ea3a72','#ffe0ea',-10,.44,1,'#fff0f4',pat=lambda x,y,z:'#ffd0de' if (x*3+z*5+y*2)%13==0 else '#c4205a' if z<-7 and (x+y)%2 else None,belt='#ffe0ea'),bloom('#ffffff','#ffd24a',3.4,-5.3,6.0),bloom('#ff8ab0','#ffe27a',1.2,-5.3,6.8))
B_['pcls']=withx(shirtb('#ffffff','#2a3868','#2a1c18',pat=lambda x,y,z:'#c82a40' if y==0 and x in(3,4) and z<10 and (x==3 or z<8) else None),_scarf('#2a3868','#e8b84a'))
B_['pmkt']=withx(jacketb('#1a1e30','#d8283e','#ffc84a','#fbfbfb','#2a2e44','#f6f6f6'),_scarf('#ff7a2a','#ffc84a'))
B_['pice']=coatb('#24549c','#dcecff','#1a2848','#281a16',scarf=('#e8344e','#ff96a4'),brass='#dff0ff',long=2)
G_['pbed']=dressg('#b79cf0','#fff4ff',-9,.30,3,'#fff0f8',pat=lambda x,y,z:'#fff0b0' if (x*5+y*3+z*7)%19==0 else None,belt='#8a6ad8')
B_['psky']=withx(kurta('#ffffff','#ffc83a','#f0f4ff','#ffd860','#fbf4e4'),_scarf('#ff5a90','#ffd86a')); G_['psky']=G_['pbed']
B_['pgeo']=hoodie('#6c34c8','#ffffff','#241c44','#f4f0ff')
B_['pmes']=withx(jacketb('#5c3218','#7c4a28','#f0b848','#fff0d8','#2c3c60','#3a2416'),_scarf('#d83828','#ffd8a0'))
B_['pdrk']=withx(coatb('#11141e','#20404c','#0e1018','#08080c',brass='#3af0e8',long=2),_scarf('#1a8a94','#3af0e8'))
B_['psno']=coatb('#8c2036','#fff2e6','#22283e','#3a2416',scarf=('#fff2e6','#ffc8c8'),brass='#ffd070',long=4)
B_['pjun']=withx(shirtb('#d8b878','#5c4a2a','#4a2e1a',braces='#7a4422',short=True),strawhat('#a83020'))
B_['ppal']=kurta('#1c2a68','#ffcc4a','#f4e6c8','#f0b83a','#f6eedc','#c8203c'); G_['ppal']=withx(lehenga('#d4143e','#ffd24a','#a80c34','#ff6a94',-12,.44),bloom('#ffffff','#ffd24a',-3.0,-5.2,6.2),bloom('#fff0c0','#ff9a3c',-1.0,-5.2,6.9))
G_['pfr1']=lehenga('#1c9a8c','#ffe08a','#12786c','#ffc85a',-11,.36); G_['pfr2']=lehenga('#f0a01c','#fff0b0','#c8641c','#e0508c',-11,.36); G_['pfr3']=lehenga('#6a3ac8','#ffd86a','#4a2498','#f08ad0',-11,.36); G_['pfr4']=lehenga('#e86aa8','#fff0c0','#b83a7c','#8ae0d0',-11,.36)
OUTFITS['npc'].update({k:npc(*v) for k,v in {'p1':('#d8583a','#b07850','#ffd070'),'p2':('#2a8a7a','#c8946e'),'p3':('#7a4ab0','#a86c48','#f4efe6'),'p4':('#e0a030','#c08a66','#a02838')}.items()})

def goldtika(o):
    """the forehead jewel all gold, so that it does not join the red dot into a bar"""
    f=o['extra']; return dict(o,extra=lambda:[('head',{(0,0,0):'#ffd24a',(0,0,1):'#ffd24a'},(.5,.5,0),(0,-4.7,6.3)) if len(q)>3 and q[0]=='head' and q[1].get((0,0,-1))=='#d01c3c' else q for q in f()])
for k_ in('ppal','pfr1','pfr2','pfr3','pfr4'): G_[k_]=goldtika(G_[k_]); OUTFITS['girl'][k_]=G_[k_]

# ---- Headliner
_gl=lambda o,a,b,n=5:dict(o,bodyO=lambda x,y,z:(lambda v:(a if (x*3+z*5+y*2)%n==0 else b if (x*3+z*5+y*2)%n==2 else v) if v and z>1 else v)(o['bodyO'](x,y,z)),armO=lambda x,y,z:(lambda v:(a if (x*3+z*5+y*2)%n==0 else b if (x*3+z*5+y*2)%n==2 else v) if v and z>2 else v)(o['armO'](x,y,z)))
def chainx(c='#ffd24a',d='#fff0b0'): return ('body',{**{(x,0,z):(c if (x+z)%2 else d) for x,z in((1,3),(2,2),(3,1),(4,0),(5,1),(6,2),(7,3))}},(4,0,0),(0,-3.0,7.2))
shadeL=lambda c,l:(lambda q:(q[0],q[1],q[2],(0,-4.8,2.0)))(shades(c,l))      # sunglasses that sit on the eyes
B_['hpre']=withx(suitb('#17141f','#ffc84a','#241c30','#ffc84a','#17141f','#0c0a10','#ffd86a'),shadeL('#0c0a10','#ffc84a')); G_['hpre']=withx(dressg('#0f8a66','#ffd86a',-12,.44,1,'#ffd86a',pat=lambda x,y,z:'#5af0b8' if (x*5+z*3+y*2)%13==0 else '#0a6a4e' if (x+z)%5==0 else None,belt='#ffd86a'),bloom('#ffd86a','#ffffff'))
B_['hpas']=withx(coatb('#5a3a22','#d8c8a8','#2c2620','#1c1410',brass='#e0b050',long=2),_scarf('#b8482a','#e8c078')); G_['hpas']=withx(coatg('#a8552c','#ffd078',-8,.30,'#3a2a24','#5a3a24'),_scarf('#2a7a70','#8ad0b8'))
B_['hvil']=withx(kurta('#fbf6ea','#e8b84a','#c8702a','#ffd86a','#fbf6ea'),pagri('#ffb01c','#fff0b0','#e8780c')); G_['hvil']=salwar('#ea2f70','#ffd24a','#1c9a8c','#ffc84a',-8,.30,pat=lambda x,y,z:'#ffd24a' if (x*3+z*5+y*2)%11==0 else '#ff8ab8' if (x+z)%4==0 else None,belt='#ffd24a')
B_['hsea']=jacketb('#123f78','#123f78','#2af0e0','#0e2c54','#0e2c54','#2af0e0'); G_['hsea']=dressg('#17b8a4','#d0fff4',-9,.36,1,'#d0fff4',pat=lambda x,y,z:'#7afce0' if (x+z*2+y)%5==0 else '#0e8c80' if (x+z)%3==0 else None,belt='#ffe08a')
B_['hcoa']=withx(jacketb('#dc2a2a','#fbfbfb','#ffd040','#fbfbfb','#2a3a5a','#ffffff'),_pcap('#dc2a2a','#ffffff','#ffd040')); G_['hcoa']=dressg('#ffcf24','#ffffff',-5,.34,2,'#ffffff',pat=lambda x,y,z:'#ff8a2a' if z in(6,7) else None,belt='#3a6ad8',extra=lambda:[ribbon('#ff4a4a','#ffffff')])
B_['hcit']=withx(jacketb('#1a1526','#1a1526','#ff3ac8','#2e2640','#141020','#40f0ff'),shadeL('#0c0a14','#ffd040')); G_['hcit']=dressg('#8a3af0','#ff9aff',-6,.42,1,'#ffffff',pat=lambda x,y,z:'#e8b0ff' if (x*3+z*5+y*2)%7==0 else '#5ae8ff' if (x*3+z*5+y*2)%7==3 else None,belt='#ff5ad8')
_oa=suitb('#ffc91f','#ff6ab0','#ffffff','#2aa0f0','#ffc91f','#ff5a3a','#ffffff'); _ob=suitb('#2a9af0','#ffffff','#ffffff','#2aa0f0','#2a9af0','#8ae04a','#ffc91f')
B_['hday']=withx(dict(_oa,body=_half(_oa['body'],_ob['body']),bodyO=_half(_oa['bodyO'],_ob['bodyO'])),bowtie('#ff4a8a')); B_['hday']['armO']=lambda x,y,z:None if z<3 else '#8ae04a' if z%3==0 else '#ffffff'; G_['hday']=withx(dressg('#fff4b8','#ff9a2a',-8,.44,1,'#ffffff',pat=lambda x,y,z:'#ffb81c' if (x*3+z*5+y*2)%9==0 else '#7ac84a' if (x*3+z*5+y*2)%9==4 else None,belt='#ff9a2a'),strawhat('#ff6a4a'))
B_['hlou']=_gl(coatb('#8a1430','#17131d','#17131d','#0a080c',brass='#ffc84a',long=1),'#a81c3c','#74102a',9); G_['hlou']=dressg('#1f3070','#cfe0ff',-12,.40,2,'#8aa0e0',pat=lambda x,y,z:'#cfe0ff' if (x*7+y*3+z*5)%19==0 else None,belt='#ffd86a')
B_['hstg']=withx(_gl(jacketb('#cfd8ea','#cfd8ea','#ffc84a','#17141f','#17141f','#ffffff'),'#ffffff','#ffd86a',5),chainx()); G_['hstg']=dressg('#ff3a8a','#ffe0a0',-6,.38,1,'#ffffff',pat=lambda x,y,z:'#ffd0e8' if (x*3+z*5+y*2)%7==0 else '#ffd86a' if (x*3+z*5+y*2)%7==3 else None,belt='#ffd86a')
B_['hlak']=shirtb('#fffdf6','#e8d8c0','#c8a880',inner='#f0e4d0',pat=lambda x,y,z:'#f4ead8' if x%3==0 else None); G_['hlak']=withx(dressg('#ffd2d6','#ffffff',-12,.46,1,'#ffffff',pat=lambda x,y,z:'#ff9ab8' if (x*3+z*5+y*2)%17==0 else '#ffffff' if (x*3+z*5+y*2)%17==8 else None,belt='#ff9ab8'),wreath(['#ffffff','#ff9ab8','#ffffff','#ffd24a','#8ac878']))
OUTFITS['npc'].update({k:npc(*v) for k,v in {'h1':('#2a2438','#b07850'),'h2':('#4a2a3a','#c8946e','#1a1420'),'h3':('#2a4a4a','#a86c48'),'h4':('#6a5a3a','#c08a66')}.items()})

# ---- Bulleya: prisoner, freed, pale and in colour, night lake, dervish in patches, dance night, white whirl, road, shrine
def patchx(o,cols,legs=False):
    """clothes sewn from patches of many colours"""
    c_=[cloth(c,.08) for c in cols]
    def P(f,z0): return lambda x,y,z:(lambda v:(sh('#3a2418',1.0) if (x%4==0 and z%4==0) else c_[((x+1)//3*2+(z+1)//4*3+y//2*5+((x+1)//3)*((z+1)//4))%len(c_)](x,y,z)) if v and z>z0 else v)(f(x,y,z))
    d=dict(o,bodyO=P(o['bodyO'],-1),armO=P(o['armO'],2),body=P(o['body'],-1)); 
    if legs: d['legO']=P(o['legO'],5)
    return d
def robex(z1,fl,fn): return ('body',skirt(2,z1,fl,fn),(4,2,0),(0,0,0))
def beadsx(c='#6a3418',d='#c8783a',deep=5): return ('body',{**{(x,0,z):(c if (x+z)%2 else d) for x,z in((0,5),(1,3),(2,1),(3,0),(4,0),(5,1),(6,3),(7,5))}},(4,0,0),(0,-3.1,12-deep-1.2))
def belled(o,c='#ffd24a',d='#fff0b0'):
    """rows of small bells at the ankles"""
    lg=o['legO']; return dict(o,legO=lambda x,y,z:(c if (x+y+z)%2 else d) if z in(1,2,3) else lg(x,y,z))
def tornx(o,skin='#c08a66'):
    b,a,l=o['bodyO'],o['armO'],o['leg']; h=lambda x,y,z:(x*7+y*5+z*11)%13
    return dict(o,armO=lambda x,y,z:None if z<5 or h(x,y,z)==3 else a(x,y,z),leg=lambda x,y,z:l(x,y,z) if z>3+(h(x,y,0)%3) else SB,legO=lambda x,y,z:None)
_iron=lambda:[]
_jl=shirtb('#8f8a80','#5e5a56','#3a3632',pat=lambda x,y,z:'#77726a' if (x*3+z*5+y)%7==0 else '#6a5a4a' if (x*5+z*3+y*7)%23==0 else None); B_['bjai']=tornx(_jl)
G_['bjai']=withx(_nodot(lehenga('#fff6e2','#ffcf5a','#ffe6b0','#fffaf0',-12,.40)),*odhni('#fff8ea','#ffcf5a',-7,True))
B_['bsky']=kurta('#fffdf8','#ffe0b0','#fff4e2','#ffd690','#ffffff'); G_['bsky']=withx(dressg('#8fd0f4','#ffffff',-11,.44,1,'#ffffff',pat=lambda x,y,z:'#d8f2ff' if (x*3+z*5+y*2)%9==0 else '#ffffff' if (x*3+z*5+y*2)%9==5 and z<-5 else None,belt='#ffe0a0'),*odhni('#dff4ff','#ffffff',-6,False))
B_['bpal']=kurta('#d2d4d0','#a8aca8','#9ea29e','#c4c8c4','#dcdedb'); G_['bpal']=withx(dressg('#c4c8c4','#eceeec',-12,.42,2,'#a4a8a4',pat=lambda x,y,z:'#dfe2df' if (x*3+z*5+y*2)%11==0 else '#aeb2ae' if (x+z)%5==0 else None,belt='#9ea29e'),bloom('#e4e6e4','#b4b8b4',3.4,-5.3,6.0))
B_['bblm']=kurta('#fff6e4','#e0508a','#2f8a5a','#ffd86a','#fffaf0'); G_['bblm']=withx(dressg('#e8285e','#ffd86a',-12,.42,2,'#ffd86a',pat=lambda x,y,z:'#ff8ab0' if (x*3+z*5+y*2)%11==0 else '#c01848' if (x+z)%5==0 else None,belt='#ffd86a'),bloom('#ffffff','#ffd24a',3.4,-5.3,6.0))
B_['blak']=withx(kurta('#243c86','#a8c4ff','#16265a','#7aa0f0','#dfe8ff'),*scarfx('#5a7ad0','#a8c4ff')); G_['blak']=withx(_nodot(lehenga('#2c4cb0','#d8e6ff','#1c3484','#9ab8ff',-12,.42)),bloom('#ffffff','#b8d0ff',3.4,-5.3,6.0))
_pc=('#d8432c','#f0b02c','#2a8a6a','#2f5ab8','#efe2c4','#8a3a8a','#e8762a'); B_['btow']=withx(patchx(kurta('#d8432c','#3a2418','#1f7a4a','#ffd86a','#f2e8d0'),_pc),robex(-6,.26,lambda x,y,z:'#ffd86a' if z==-5 else _pc[((x+1)//3*2+(z+9)//3*3+(y+1)//3*5)%7]),beadsx(),*scarfx('#1f8a52','#47b878'),pagri('#1f8a52','#ffd86a'))
G_['btow']=salwar('#f2b41e','#e8408a','#e8408a','#ffd86a',-8,.32,pat=lambda x,y,z:'#ffffff' if (x*3+z*5+y*2)%13==0 else '#e8762a' if (x+z)%5==0 else None,belt='#e8408a'); G_['btow']=withx(G_['btow'],*odhni('#e8408a','#ffd86a',-6,False),bloom('#ff6aa8','#ffd84a'))
B_['bdha']=belled(withx(kurta('#17131c','#ffc84a','#241a26','#ffc84a','#f4ece0','#d0202c'),robex(-6,.30,lambda x,y,z:'#ffc84a' if z in(-5,-3) else sh('#1c1722',1.15 if (x+y)%3 else .9)),beadsx('#8a4a1c','#ffc84a',6),pagri('#d0202c','#ffd86a','#e83a44')))
G_['bdha']=withx(_nodot(lehenga('#c81428','#ffcf4a','#8c0c20','#ff7a1c',-12,.46)),bloom('#ffffff','#ffcf4a',-3.0,-5.2,6.2))
B_['bsta']=withx(kurta('#ffffff','#e8ecff','#f2f4ff','#ffd86a','#ffffff'),robex(-10,.62,lambda x,y,z:'#ffd86a' if z==-9 else sh('#ffffff',1.0 if (x+y)%3 else .90)),('body',{(x,y,z):sh('#d41c3a',1.1 if (x+z)%2 else .92) for x in range(-1,9) for y in range(-1,5) for z in(1,2,3) if x in(-1,8) or y in(-1,4)},(4,2,0),(0,0,.4)),pagri('#ffffff','#ffcf4a'))
G_['bsta']=withx(dressg('#eef0ff','#ffffff',-13,.48,2,'#ffffff',pat=lambda x,y,z:'#ffffff' if (x*3+z*5+y*2)%7==0 else '#c4ccf8' if (x*3+z*5+y*2)%7==3 else '#ffd8e8' if (x*5+z*3+y)%19==0 else None,belt='#ffd8a0'),*odhni('#f4f4ff','#ffe0b0',-8,False),wreath(['#ffffff','#ffd8ea','#ffffff','#ffd86a']))
B_['broa']=withx(kurta('#ff9422','#fff0c0','#e8641c','#ffe08a','#fff6e0'),*scarfx('#fff0c8','#ffcf6a')); G_['broa']=withx(dressg('#17a070','#ffe08a',-11,.44,1,'#ffe08a',pat=lambda x,y,z:'#6ae0b0' if (x*3+z*5+y*2)%11==0 else '#0e7c58' if (x+z)%5==0 else None,belt='#ffe08a'),*odhni('#ffe08a','#ffffff',-6,False))
B_['bshr']=withx(suitb('#fff8ea','#ffd86a','#fffdf6','#ffcf4a','#fff6e4','#d8a040','#ffd86a'),pagri('#ffffff','#ffcf4a','#ffd86a')); G_['bshr']=withx(_nodot(lehenga('#fffaf0','#ffcf4a','#fff0d0','#ffe6a8',-13,.46)),*odhni('#fffdf6','#ffcf4a',-8,True))
# ---- For A Reason: swing, balloons, rain, mirror palace, museum, farm, plain -> bride and groom, snow, Holi, neon, ink
B_['rswg']=withx(kurta('#ffffff','#ffd24a','#f4f8ff','#7ab8f0','#eef4ff'),pagri('#58b4f4','#ffd86a','#8ad0ff')); G_['rswg']=withx(salwar('#e8287e','#ffd84a','#ffd23a','#ffd86a',-9,.34,pat=lambda x,y,z:'#ffd84a' if (x*3+z*5+y*2)%13==0 else '#c4186a' if (x+z)%5==0 else None,belt='#ffd84a'),*odhni('#ffe04a','#ffffff',-6,False),bloom('#ffffff','#ffd24a',3.4,-5.3,6.0))
B_['rbal']=shirtb('#8fd4ff','#fff4ea','#c8743a',braces='#ff5a7a',short=True); G_['rbal']=withx(dressg('#ffffff','#ff6aa0',-10,.50,1,'#ff6aa0',pat=lambda x,y,z:'#ff9ac0' if (x*3+z*5+y*2)%9==0 else None,belt='#ff5a94'),ribbon('#ff5a94','#ffd0e0'))
B_['rrai']=coatb('#27407c','#e8dcc4','#232a40','#3a2a20',scarf=('#e8503a','#ffd0a0'),brass='#ffd86a'); G_['rrai']=coatg('#ffc91e','#fff0b0',-6,.34,'#2c3a66','#e8404a',extra=lambda:[('head',{**{(x,y,0):'#e8a010' for x in range(-1,9) for y in range(-1,9)},**{(x,y,z):'#ffc91e' for x in range(8) for y in range(8) for z in(1,2)}},(4,4,0),(0,.3,7.4))])
B_['rshm']=withx(kurta('#fff8ec','#e6b450','#fdf0da','#e6b450','#fffaf0','#e8a0b4'),pagri('#f6b8c8','#ffd86a','#ffe0e8')); G_['rshm']=withx(_nodot(lehenga('#e8c0d4','#ffe09a','#d89ab8','#fff0f6',-13,.46)),*odhni('#fff2f8','#ffd88a',-7,True))
B_['rmus']=suitb('#17181f','#3a3c4c','#ffffff','#c81e3c','#17181f','#0c0c10','#ffd86a'); G_['rmus']=withx(coatg('#a01c3c','#ffd070',-7,.34,'#2a1420','#3a1a14'),beret('#7a1230','#ffd070'))
B_['rfrm']=withx(shirtb('#e8503a','#39507a','#5a3420',pat=lambda x,y,z:'#ffe0c0' if x%3==0 and z%3==0 else '#a82a1e' if x%3==0 or z%3==0 else None),pagri('#ff9a1e','#ffe08a','#ffc05a')); G_['rfrm']=withx(salwar('#fffaf0','#e02a4a','#ffffff','#e02a4a',-9,.32,pat=lambda x,y,z:'#e02a4a' if (x*3+z*5+y*2)%15==0 else None,belt='#e02a4a'),*odhni('#d81e40','#ffc83a',-8,False,pat=lambda x,y,z:'#ffc83a' if (x*3+z*5+y)%6==0 else '#ff7a2a' if (x*3+z*5+y)%6==3 else None))
B_['rpln']=kurta('#b88a62','#a87a52','#a87a54','#9a6e48','#e4d4bc'); G_['rpln']=withx(salwar('#d8c0a0','#c8ac88','#cbb08c','#a88058',-9,.30,belt='#c8ac88'),*odhni('#e4d2b8','#d0b48e',-6,False))
B_['rgrm']=withx(kurta('#8c1230','#ffcf5a','#a81838','#ffcf5a','#fff4e0','#ffcf5a'),pagri('#ff4a7a','#ffe08a','#ffb0c8'),beadsx('#ffffff','#ffd86a',6)); G_['rbri']=withx(lehenga('#d81040','#ffd050','#a80c30','#ff4a8a',-13,.48),*odhni('#e81a50','#ffd86a',-9,True))
B_['rsno']=withx(jacketb('#2850a8','#2850a8','#ffffff','#ffffff','#2a3248','#5a3420'),_beanie('#ff8a2a','#ffffff'),*scarfx('#ff8a2a','#ffd8a0')); G_['rsno']=withx(coatg('#e0283c','#ffffff',-8,.36,'#ffffff','#8a4a2a'),furhat('#e0283c','#ffffff'),*scarfx('#ffffff','#ffd0d8'))
_hc=('#ff2f8a','#ffc21a','#28b8e8','#8a3af0','#2fd07a','#ff7a1a'); _hs=lambda x,y,z:(lambda h:_hc[(x//3+z//3*2+y)%6] if h<5 else None)((x*7+z*5+y*3+(x//3)*(z//3)*4)%13)
B_['rhol']=shirtb('#ffffff','#f4f0e8','#c8743a',pat=_hs); G_['rhol']=salwar('#ffffff','#ff2f8a','#ffffff','#ff2f8a',-9,.32,pat=_hs,belt='#ffc21a')
B_['rneo']=withx(jacketb('#16141f','#16141f','#20e8ff','#ffffff','#1c1a28','#f4f4f4'),('head',{**{(x,4,8):'#20e8ff' for x in range(-1,9)},**{(x,y,z):('#20e8ff' if z in(4,) else '#1c1a28') for x in(-1,8) for y in(3,4,5) for z in range(2,8)}},(4,4,0),(0,0,.4))); G_['rneo']=dressg('#7a2cf0','#ff5ad0',-10,.44,1,'#ffffff',pat=lambda x,y,z:'#ff5ad0' if (x*3+z*5+y*2)%9==0 else '#40e8ff' if (x*3+z*5+y*2)%9==5 else None,belt='#40e8ff')
_il=lambda x,y,z:'#1d2440' if (x*3+z*5+y*2)%11==0 else '#8a9ac8' if (x*3+z*5+y*2)%11==6 else None
B_['rink']=shirtb('#fffaf0','#c8d2ec','#1d2440',braces='#1d2440',pat=lambda x,y,z:'#8fb0e8' if z%3==0 else None); G_['rink']=withx(dressg('#fffaf0','#1d2440',-10,.46,1,'#1d2440',pat=_il,belt='#ee5a5a'),ribbon('#ee5a5a','#1d2440'))

# Ik Tera (2026-12-31): tulip field, scooter evening, forest night, Nether, run, space, wrestling ground, bhangra
_dt=lambda a,b,n=13:(lambda x,y,z:a if (x*3+z*5+y*2)%n==0 else b if (x+z)%5==0 else None)
B_['itul']=withx(kurta('#ffffff','#ffd24a','#fff6e6','#f0b429','#f4f0e6'),pagri('#f5b01c','#e02a3c','#ffd86a')); G_['itul']=withx(salwar('#12b0a8','#ffd86a','#ffffff','#ffd86a',-9,.34,pat=_dt('#ffe9a0','#0c9890'),belt='#ffd86a'),bloom('#ffffff','#ffd24a',3.4,-5.3,6.0))
B_['ieve']=withx(jacketb('#33201c','#33201c','#d8a848','#f6f0e6','#2b3f6c','#1a1414'),pagri('#7a1230','#ffd86a','#b02048')); G_['ieve']=withx(salwar('#d8187a','#ffd24a','#6a2cc0','#ffd24a',-9,.36,pat=_dt('#ffd84a','#b01064',11),belt='#ffd24a'),bloom('#ffffff','#ffd24a',3.4,-5.3,6.0))
B_['init']=withx(kurta('#17171f','#d0a848','#262633','#e8c050','#17171f'),pagri('#e9e4f6','#58b4f4','#ffffff')); G_['init']=withx(salwar('#fff1d6','#e8b840','#fff1d6','#e8b840',-9,.34,pat=_dt('#e8b840','#f0dcb4'),belt='#e8b840'),bloom('#ff6a8a','#ffd24a',3.4,-5.3,6.0))
B_['inth']=withx(jacketb('#17131a','#17131a','#ffb030','#4a1a14','#17131a','#3a2418'),pagri('#ffb020','#e02a3c','#ffe08a')); G_['inth']=withx(salwar('#08a862','#ffd86a','#08a862','#ffd86a',-9,.36,pat=_dt('#ffd86a','#068a50'),belt='#ffd86a'),bloom('#ffffff','#ffd24a',3.4,-5.3,6.0))
B_['irun']=withx(shirtb('#2a6af0','#1c2c5a','#ffffff',pat=lambda x,y,z:'#ffffff' if z in(7,8) else None),pagri('#ff7a1e','#ffffff','#ffb060')); G_['irun']=withx(salwar('#ffd21e','#ffffff','#ffffff','#ff5a5a',-7,.26,pat=lambda x,y,z:'#ffffff' if (x+z)%6==0 else None,belt='#ff5a5a'),ribbon('#ff5a5a','#ffffff'))
B_['ispc']=withx(jacketb('#1a1e52','#1a1e52','#8ad0ff','#ffffff','#1a1e52','#c8d0e8'),pagri('#6a4ae8','#ffd86a','#a08aff')); G_['ispc']=withx(dressg('#cfd6fa','#8a6aff',-11,.48,1,'#8a6aff',pat=lambda x,y,z:'#ffffff' if (x*5+z*3+y*7)%13==0 else '#ffd86a' if (x*3+z*7+y*2)%17==0 else None,belt='#8a6aff'),crownx('#ffd24a','#8ad0ff',1))
B_['iakh']=withx(shirtb('#1f7af0','#ffb01e','#3a2418',short=True,pat=lambda x,y,z:'#ffd24a' if x in(0,7) or z in(2,) else None),pagri('#e02a3c','#ffd86a','#ff6a6a')); G_['iakh']=withx(salwar('#ff7a1a','#ffd86a','#e0207a','#ffd86a',-9,.36,pat=lambda x,y,z:'#e0207a' if (x+z)%4==0 and (x-z)%4==0 else '#ffe08a' if (x+z)%4==2 and (x-z)%4==2 else None,belt='#e0207a'),bloom('#ffffff','#ffd24a',3.4,-5.3,6.0))
B_['idhl']=withx(kurta('#ffce1e','#e02a3c','#e02a3c','#ffe08a','#2a6af0'),pagri('#e02a3c','#ffd86a','#ff5a6a')); G_['idhl']=withx(salwar('#1f3fd0','#ffd86a','#e02a8a','#ffd86a',-9,.38,pat=_dt('#ff5ab0','#1830a8',7),belt='#ff5ab0'),bloom('#ff6aa8','#ffd84a',3.4,-5.3,6.0))
