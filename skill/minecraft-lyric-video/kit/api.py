# api.py : writes api.md, the cheat sheet of every helper, thing, world, block and outfit (made from the code itself, so it is always right). Run it after adding something: python3 api.py
import ast,json,re,glob
CORE=['stage','fly','acts','helpers','eng','fx']; DARK=lambda n:n.startswith('_') or len(n)<2
def items(f):
    src=open(f+'.py').read(); L=src.split('\n'); r=[]
    for n in ast.parse(src).body:
        ln=L[n.lineno-1]; com=(re.search(r'\s#\s*(.+)$',ln) or [0,''])[1]
        if isinstance(n,ast.FunctionDef): a=n.args; doc=(ast.get_docstring(n) or '').split('\n')[0]; nm=n.name
        elif isinstance(n,ast.Assign) and isinstance(n.value,ast.Lambda) and isinstance(n.targets[0],ast.Name): a=n.value.args; doc=''; nm=n.targets[0].id
        else: continue
        if DARK(nm): continue
        d=[None]*(len(a.args)-len(a.defaults))+a.defaults; s=[]
        for x,v in zip(a.args,d): s.append(x.arg if v is None else x.arg+'='+ast.unparse(v).replace(' ','').replace("'",''))
        if a.vararg: s.append('*'+a.vararg.arg)
        if a.kwarg: s.append('**'+a.kwarg.arg)
        r.append((nm,','.join(s),doc or com))
    return r
o=["# Cheat sheet (written by api.py from the code: do not edit by hand)","","How a thing was used: `grep -n \"name(\" ~/.claude/skills/minecraft-lyric-video/kit/song-example-*.txt | cut -c1-300`. `w` = the world it belongs to, `t0,t1` = from/to in seconds, `rr` = a random.Random, `S` at the end of a name = gives back blocks {(x,y,z):name} for `solo`, `prop` or `emit`.","","## Core helpers"]
for f in CORE:
    o.append(f'\n**{f}.py**\n')
    q=items(f)
    for n,a,d in q:
        if d: o.append(f'- `{n}({a})` {d[:210]}')
    o.append('- others: '+' · '.join(f'{n}({a})' for n,a,d in q if not d))
o.append('\n## Worlds, things and effects by file (worlds usually take the world first)\n')
for f in ['worlds']+[f'worlds{i}' for i in range(8,99)]:
    try: q=items(f)
    except FileNotFoundError: continue
    o.append(f'**{f}.py** '+' · '.join(f'{n}({a})' for n,a,d in q)+'\n')
I=[k for k in json.load(open('atlas.json'))]; import ward; FT={g:sorted(ward.OUTFITS[g]) for g in('boy','girl')}
o.append(f'\n## Blocks ({len(I)}; look at some: `python3 lab.py out.png name name ...`)\n\n'+' '.join(I)+'\n'); o.append('\n## Outfits in ward.py\n\n'+'\n\n'.join(f'{g}: '+' '.join(v) for g,v in FT.items())+'\n')
open('api.md','w').write('\n'.join(o)); print('api.md',round(len('\n'.join(o))/1000,1),'KB')
