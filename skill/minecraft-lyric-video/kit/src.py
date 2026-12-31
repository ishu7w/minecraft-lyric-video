# src.py name name ... : prints the newest version of helper functions
import re,sys,glob
L=[f+'.py' for f in ('eng','stage','worlds','fly','worlds8','worlds9','fx','worlds10','worlds11','worlds12','worlds13','worlds14','worlds15','worlds16','worlds17','worlds18','worlds19','worlds20','worlds21','worlds22','acts','ward')]
for n in sys.argv[1:]:
    b=None
    for f in L:
        t=open(f).read()
        for m in re.finditer(r'(?m)^(def|class) '+re.escape(n)+r'\b.*?(?=^\S|\Z)|^'+re.escape(n)+r' *=.*$',t,re.S|re.M): b=(f,m.group(0)) if m.group(0).startswith(('def','class')) else (f,m.group(0).split('\n')[0])
    print('##',b[0] if b else 'none'); print(b[1].rstrip()[:2600] if b else n)
