import sys,json,subprocess
from pathlib import Path
from itertools import permutations
p=Path(sys.argv[1])
js="const m=require(process.argv[1]);console.log(JSON.stringify(m.patterns.map((p,i)=>{let v=m.generate(p,m.seeds[i]);return {p:v,s:m.enumerate(v)}})))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
# Enumerate all full horizontal-run assignments, restrict vertical runs using exact possible tuples.
def solve(p,fixed={}):
 runs=p['runs'];across=[r for r in runs if r['dir']=='across'];down=[r for r in runs if r['dir']=='down']
 poss={i:[dict(zip(r['cells'],v)) for v in permutations(range(1,10),len(r['cells'])) if sum(v)==r['sum'] and all(j not in fixed or fixed[j]==x for j,x in zip(r['cells'],v))] for i,r in enumerate(down)}
 H=[[dict(zip(r['cells'],v)) for v in permutations(range(1,10),len(r['cells'])) if sum(v)==r['sum'] and all(j not in fixed or fixed[j]==x for j,x in zip(r['cells'],v))] for r in across]
 out=[]
 def rec(k,b,poss):
  if k==len(H):out.append(b);return
  for row in H[k]:
   fresh={**b,**row};P={i:[v for v in vs if all(j not in fresh or fresh[j]==x for j,x in v.items())] for i,vs in poss.items()}
   if all(P.values()):rec(k+1,fresh,P)
 rec(0,{},poss)
 return out
for d in out:
 p=d['p'];s=solve(p);assert len(s)==len(d['s'])==1 and {str(k):v for k,v in s[0].items()}==d['s'][0]
 for i in p['ids']:
  for v in range(1,10):
   if v!=s[0][i]:assert not solve(p,{i:v})
 print(len(p['ids']),'white cells',len(p['runs']),'runs, one unique solution, all incorrect fixed digits impossible')
