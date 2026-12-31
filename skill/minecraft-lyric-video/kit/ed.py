# ed.py file: replaces pairs "old ==> new" read from stdin (one per line; each old must be there once)
import sys
p=sys.argv[1]; t=open(p).read()
for l in sys.stdin.read().split('\n'):
    if ' ==> ' not in l: continue
    a,b=l.split(' ==> '); n=t.count(a)
    if n!=1: print('NOT ONCE',n,a[:90]); continue
    t=t.replace(a,b)
open(p,'w').write(t)
