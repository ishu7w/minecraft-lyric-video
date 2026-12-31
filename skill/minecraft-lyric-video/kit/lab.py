import json,sys
from PIL import Image,ImageDraw
A=Image.open('atlas.png').convert('RGB'); I=json.load(open('atlas.json')); n=[q for q in sys.argv[2:] if q in I or print("no",q)]; C=14; W=Image.new('RGB',(C*92,((len(n)+C-1)//C)*96),'#222'); d=ImageDraw.Draw(W)
for k,q in enumerate(n): i=I[q]; W.paste(A.crop((i%16*16,i//16*16,i%16*16+16,i//16*16+16)).resize((80,80),0),(k%C*92+6,k//C*96+2)); d.text((k%C*92+6,k//C*96+83),q,fill='white')
W.save(sys.argv[1])
