import sys
def ed(f,pairs):
    s=open(f).read()
    for a,b in pairs:
        n=s.count(a)
        if n!=1: print('NOT ONCE',f,n,a[:80]); continue
        s=s.replace(a,b)
    open(f,'w').write(s)
