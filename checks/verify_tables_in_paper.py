#!/usr/bin/env python3
import ast, os, re
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPRO=os.path.join(ROOT,'checks','repro')
paper=open(os.path.join(ROOT,'PAPER.md')).read()
def load(fn):
    d={}
    for line in open(os.path.join(REPRO,fn)):
        m=re.match(r'q=(\d+) p\^f=(\d+)\^(\d+) type (\w+): (\d+) survive: (\[[^\]]*\])',line.strip())
        if m: d[(int(m[1]),int(m[3]),m[4])]=ast.literal_eval(m[6])
    return d
# counts in Table 2 (tab_counts.tex) vs fresh logs
tc=open(os.path.join(REPRO,'tab_counts.tex')).read()
ok=True
for line in tc.splitlines():
    if not re.match(r'^\d+ &',line): continue
    cells=[c.strip() for c in line.split('&')]
    q=int(cells[0]); f=int(cells[1].replace('$','').split('^')[1].replace('}','').replace('{','')); m=int(cells[2])
    # compare with logs for basic survivors
    R={}; R.update(load('lt3_prime.log'))
    for fn in ['lt3_q9.log','lt3_q25.log','lt3_q27.log','lt3_q49.log','lt3_q81.log','lt4_q25.log','lt4_q49.log']: R.update(load(fn))
    Cpl={}
    for fn in sorted(os.listdir(REPRO)):
        if fn.startswith(('lc_','lc2_')) and fn.endswith('.log'):
            for k,v in load(fn).items(): Cpl[k]=v
    # q=243 row only coupled
    if q==243:
        exp22,exp31=10,51
        if len(Cpl.get((243,4,'22c'),[]))!=exp22 or len(Cpl.get((243,4,'31c'),[]))!=exp31:
            print('FAIL 243',len(Cpl.get((243,4,'22c'),[])),len(Cpl.get((243,4,'31c'),[]))); ok=False
        continue
    for ty,idx in [('el',4),('22',5),('31',6),('4',7)]:
        if cells[idx]=='--': continue
        parts=[p.replace('\\,','').strip() for p in cells[idx].split('/')]
        if parts[0]!='n.c.':
            got=len(R.get((q,f,ty),[])) if (q,f,ty) in R else None
            if str(got)!=parts[0]: print('FAIL basic',q,f,ty,parts[0],got); ok=False
        if len(parts)>1 and parts[1]!='n.c.':
            got=len(Cpl.get((q,f,ty+'c'),[])) if (q,f,ty+'c') in Cpl else None
            if str(got)!=parts[1]: print('FAIL coupled',q,f,ty,parts[1],got); ok=False
# list lines in paper
for fn in ['tab_lists.tex','tab_lists31.tex','tab_q9.tex']:
    for line in open(os.path.join(REPRO,fn)):
        line=line.strip()
        if not line: continue
        # convert \item $q=9$, $p^f=3$: ... to substring check numbers
        nums=re.findall(r'\d+',line)
        # check the survivor tuple appears in paper by looking for the longest run after ':'
        tail=line.split(':',1)[1].strip().rstrip(';.').strip()
        if tail and tail not in paper:
            print('FAIL list line not in paper:',fn,line[:60]); ok=False
# table1 rows
u4=open(os.path.join(REPRO,'tab_u4.tex')).read()
for line in u4.splitlines():
    if not line.strip(): continue
    nums=line.split('&')[-1].replace('\\\\','').strip()
    if nums not in paper: print('FAIL table1 row',line[:50]); ok=False
print('TABLES_IN_PAPER', 'OK' if ok else 'FAIL')
