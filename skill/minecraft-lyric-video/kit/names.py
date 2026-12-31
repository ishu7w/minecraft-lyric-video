# names.py song.py : warns when the song (or a new worlds file) overwrites a name that the kit's own functions use. That broke a whole camera twice (R_, SPIN) and no report showed it
import ast,sys,re,symtable
OK={'C','cy','ZB','ZP','place','WIND','NOBLINK','DANCE','REFL','SGLOW','PASS','SKB','KEYS','CH','LY','Z','boy','girl','oldp','oldm','olda','HC_','EG','MOU','HF'}
CORE=['stage','fly','fx','acts','helpers','worlds','worlds8','worlds9','worlds10','worlds15','worlds18','worlds27','worlds31','worlds32']
def tops(t):                                     # names set at the top level: {name: line}
    r={}
    def tg(x,l):
        for n in ast.walk(x):
            if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store): r.setdefault(n.id,l)
    def go(b):
        for n in b:
            if isinstance(n,(ast.FunctionDef,ast.ClassDef)): r.setdefault(n.name,n.lineno)
            elif isinstance(n,ast.Assign): [tg(x,n.lineno) for x in n.targets]
            elif isinstance(n,(ast.AugAssign,ast.AnnAssign)): tg(n.target,n.lineno)
            elif isinstance(n,(ast.For,ast.While,ast.If,ast.With)):
                if isinstance(n,ast.For): tg(n.target,n.lineno)
                go(n.body); go(getattr(n,'orelse',[]))
    go(t.body); return r
used={}; own=set()
def walk(t,f):
    for c in t.get_children():
        if c.get_type()=='function':
            for q in c.get_symbols():
                if q.is_global() and q.is_referenced(): used.setdefault(q.get_name(),[]).append(f)
                if q.is_declared_global(): own.add(q.get_name())
        walk(c,f)
for f in CORE:
    src=open(f+'.py').read(); walk(symtable.symtable(src,f,'exec'),f); own|=set(tops(ast.parse(src)))-({'t','i','k','x','y','z','a','b','c'})
    for n in re.findall(r"globals\(\)\.get\('(\w+)'|'(\w+)' in globals\(\)",src): q=n[0] or n[1]; used.setdefault(q,[]).append(f); own.add(q)
for f in sys.argv[1:]:
    for n,l in sorted(tops(ast.parse(open(f).read())).items(),key=lambda q:q[1]):
        by=[q for q in used.get(n,()) if q+'.py'!=f]
        if n in own and by and n not in OK: print(f'NAME {n} (line {l} of {f}) is a name of the kit, used in {by[0]}.py: give it another name')
