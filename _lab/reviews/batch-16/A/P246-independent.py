import sys,json,subprocess,itertools
from functools import lru_cache
from pathlib import Path
p=Path(sys.argv[1])
def attr(x):return (x//9,x//3%3,x%3)
def valid(a):return len(set(a))==3 and all(len({attr(x)[j] for x in a}) in [1,3] for j in range(3))
def groups(a):return [g for g in itertools.combinations(a,3) if valid(g)]
def partition(a):
 gs=groups(a);a=tuple(sorted(a));rows={x:[g for g in gs if x in g] for x in a}
 @lru_cache(None)
 def go(xs):
  if not xs:return ()
  s=set(xs);g=min(([g for g in rows[i] if set(g)<=s] for i in xs),key=len)
  for x in g:
   rest=go(tuple(sorted(s-set(x))))
   if rest is not None:return (x,)+rest
  return None
 return go(a)
js="const M=require('./core');let all=[];for(let i=0;i<27;i++)for(let j=i+1;j<27;j++)for(let k=j+1;k<27;k++)all.push(M.valid([i,j,k]));console.log(JSON.stringify({all,levels:Array.from({length:4},(_,i)=>{let a=M.level(i);return [a,M.groups(a),M.partition(a)]})}))"
data=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True));assert data['all']==[valid(g) for g in itertools.combinations(range(27),3)]
out=[]
for a,g,part in data['levels']:
 assert {tuple(sorted(x)) for x in g}=={tuple(sorted(x)) for x in groups(a)}
 assert sorted(x for g in part for x in g)==sorted(a) and all(valid(x) for x in part)
 mine=partition(a);assert mine is not None
 wrong=next(g for g in itertools.combinations(a,3) if not valid(g));out.append(dict(a=a,path=mine,wrong=wrong));print(len(a),'cards; independent exact-cover partition, groups',len(g))
print('2925 all deck triples, four original full-deck partitions')
print(json.dumps(out))
