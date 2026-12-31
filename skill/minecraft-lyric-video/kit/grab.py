# grab.py list.txt : lines "seconds percent samples file". Pictures the running render already has are only made smaller; the rest go to list.txt.todo for stills.py
import sys,os,json
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
d='full'; F=None
try:
    if int(open(d+'/now.mt').read())==int(os.path.getmtime('film.blend')): F=json.load(open(d+'/now.json'))
except (OSError,ValueError): pass
L=[l.split() for l in open(sys.argv[1]) if l.strip()]; todo=[]; have=[]
for q in L:
    j=round((float(q[0])*30+.25)*2); p=f'{d}/{j:04d}'
    try: ok=F and 0<=j<len(F) and open(p+'.fp').read().split()[0]==F[j]
    except (OSError,IndexError): ok=False
    (have if ok else todo).append((q,p))
# same size and kind as Blender's own stills, or ffmpeg starts the sheet again at each difference
def small(z): q,p=z; k=int(q[1])/100; im=Image.open(p+'.png').convert('RGBA'); im.resize((int(im.width*k+1e-6),int(im.height*k+1e-6)),Image.LANCZOS).save(q[3],compress_level=1)
with ThreadPoolExecutor(4) as ex: list(ex.map(small,have))
open(sys.argv[1]+'.todo','w').write(''.join(' '.join(q)+'\n' for q,_ in todo)); print(len(have),'from the render,',len(todo),'new')
