import json,sys,subprocess
from pathlib import Path
from functools import lru_cache
p=Path(sys.argv[1])
def moves(n,pair,blocked,t):
 k=pair[t-1];free=set(range(n*n))-set(pair)-blocked
 return sorted(v for v in free if max(abs(k%n-v%n),abs(k//n-v//n))==1)
def children(n,pair,blocked,t):
 for j in moves(n,pair,blocked,t):
  q=list(pair);q[t-1]=j;q=tuple(q)
  for k in sorted(set(range(n*n))-set(q)-blocked):yield (j,k,q,blocked|{k})
records={}
@lru_cache(None)
def win(pair,blocked,t):
 options=list(children(3,pair,blocked,t));results=[not win(q,b,3-t)for _,_,q,b in options]
 first=next(([j,k]for (j,k,_,_),v in zip(options,results)if v),None);best=first if first else list(options[0][:2]) if options else None
 records[pair,blocked,t]=(any(results),best,moves(3,pair,blocked,t))
 return any(results)
win((0,8),frozenset(),1)
data=[dict(s=dict(n=3,p=pair,mask=sum(1<<v for v in blocked)),t=t)for pair,blocked,t in records]
(p/'a-inputs.json').write_text(json.dumps(data))
result=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(require('./a-inputs.json').map(({s,t})=>[M.win(s,t),M.best(s,t),M.moves(s,t)])));"],cwd=p))
for z,(key,value) in zip(result,records.items()):assert z==list(value)
path=[];q=(0,8);blocked=frozenset();t=1
while records[q,blocked,t][1] is not None:
 j,k=records[q,blocked,t][1];path.append(dict(t=t,j=j,k=k,moves=moves(3,q,blocked,t),blocks=[a[1]for a in children(3,q,blocked,t)if a[0]==j]))
 q2=list(q);q2[t-1]=j;q=tuple(q2);blocked|={k};t=3-t
(p/'a-path.json').write_text(json.dumps(path));print(len(records),'independent all reachable states with minimax moves/hint; path',len(path),'PASS')
