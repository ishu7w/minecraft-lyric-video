# fix.py: apply "old ==> new" pairs from stdin to a file; every old text must be there once
import sys
f=sys.argv[1]; s=open(f).read()
for l in sys.stdin.read().split('\n'):
    if '==>' not in l: continue
    a,b=l.split(' ==> '); assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
open(f,'w').write(s)
