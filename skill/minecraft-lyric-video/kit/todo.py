# todo.py folder [from to] : which pictures are missing or changed since they were rendered -> folder/todo.txt, set changes first, then a spread over the film, then the rest
import sys,os,json,math
d=sys.argv[1]; F=json.load(open(d+'/now.json')); n=len(F); force=set()
if len(sys.argv)>3: a,b=float(sys.argv[2]),float(sys.argv[3]); force=set(range(max(0,math.floor(a*60)),min(n,math.ceil(b*60)+1)))
def ok(j):
    p=f'{d}/{j:04d}'
    try: return j not in force and os.path.getsize(p+'.png')>1000 and open(p+'.fp').read().split()[0]==F[j]
    except (OSError,IndexError): return False
T=[j for j in range(n) if not ok(j)]
for j in T:
    for e in('.png','.fp'):
        if os.path.exists(f'{d}/{j:04d}{e}'): os.remove(f'{d}/{j:04d}{e}')
I={l.split()[0]:[float(x) for x in l.split()[1:] if x.replace('.','',1).replace('-','',1).isdigit()] for l in open('info.txt') if l.strip()} if os.path.exists('info.txt') else {}
C=sorted(set(I.get('cuts',[])+I.get('joins',[])[::6])); rk=lambda j:(0 if any(-13<=j-c*60<=14 for c in C) else 1 if j%10==0 else 2,j)
open(d+'/todo.txt','w').write(' '.join(map(str,sorted(T,key=rk)))); print(len(T),'of',n,'to render,',n-len(T),'unchanged')
