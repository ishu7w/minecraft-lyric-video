"""draws letter styles from Mac fonts as small pixel grids -> fontstyles.json   (python3 mkfonts.py)"""
import json,os
from PIL import Image,ImageDraw,ImageFont
D='/System/Library/Fonts/Supplemental/'; CH="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'!?,.-"
ST={'serif':(D+'Times New Roman Bold.ttf',0,15),'italic':(D+'Georgia Bold Italic.ttf',0,15),'slab':(D+'Rockwell.ttc',2,15),'heavy':(D+'Impact.ttf',0,14)}
out={}
for n,(p,ix,cap) in ST.items():
    s=8
    while True:                                                     # size at which a capital H is `cap` pixels high
        f=ImageFont.truetype(p,s,index=ix); b=f.getbbox('H')
        if b[3]-b[1]>=cap: break
        s+=1
    base=b[3]; G={}
    for c in CH:
        w=int(f.getlength(c))+8; im=Image.new('L',(w+8,base+14),0); ImageDraw.Draw(im).text((6,0),c,font=f,fill=255); px=im.load()
        on=[(x,base-1-y) for y in range(im.height) for x in range(im.width) if px[x,y]>115]
        if not on: continue
        x0=min(q[0] for q in on); G[c]=[max(q[0] for q in on)-x0+1,[[x-x0,z] for x,z in on]]
    out[n]={'cap':cap,'g':G}; print(n,s,len(G),f.getname())
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fontstyles.json'),'w'))
for n,t in (('serif',"DON'T"),('italic','love'),('slab','LAST'),('heavy','THEY')):
    for z in range(14,-4,-1): print(' '.join(''.join('#' if [x,z] in out[n]['g'][c][1] else '.' for x in range(out[n]['g'][c][0])) for c in t))
