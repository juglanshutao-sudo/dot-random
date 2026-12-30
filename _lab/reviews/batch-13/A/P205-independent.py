import sys,json,subprocess,collections
from pathlib import Path
p=Path(sys.argv[1]).resolve()
def generate(n,T,seed):
 def r():
  nonlocal seed;seed=(seed*1664525+1013904223)%2**32;return seed/2**32
 active=set();o=[]
 for t in range(T):
  u,v,z=int(r()*n),int(r()*n),r();k=tuple(sorted([u,v]));op='?'
  if u!=v and z<.55:
   op='-' if k in active else '+';active.symmetric_difference_update({k})
  o.append(dict(op=op,u=u,v=v))
 return o
def ref(n,ops):
 active={};iv=[];answers=[];rebuild=scan=0
 for i,x in enumerate(ops):
  a,b,z=x['u'],x['v'],x['op'];k=tuple(sorted([a,b]))
  if z=='+':active[k]=(i,a,b)
  elif z=='-':
   l,u,v=active.pop(k);iv.append(dict(l=l,r=i,u=u,v=v))
  else:
   rebuild+=len(active);adj=[[] for _ in range(n)]
   for _,u,v in active.values():adj[u].append(v);adj[v].append(u)
   q=collections.deque([a]);seen={a}
   while q:
    j=q.popleft()
    if j==b:break
    for v in adj[j]:
     scan+=1
     if v not in seen:seen.add(v);q.append(v)
   answers.append(dict(t=i,u=a,v=b,connected=b in seen))
 for l,u,v in active.values():iv.append(dict(l=l,r=len(ops),u=u,v=v))
 def rank(edges):
  sets=[{i} for i in range(n)]
  for a,b in edges:
   x=next(s for s in sets if a in s);y=next(s for s in sets if b in s)
   if x!=y:sets.remove(x);sets.remove(y);sets.append(x|y)
  return n-len(sets)
 attempt=success=0
 def visit(l,r,parent):
  nonlocal attempt,success
  whole=[(x['u'],x['v']) for x in iv if x['l']<=l and r<=x['r']]
  add=[x for x in whole if x not in parent]
  # each edge active at most one interval in relevant range, parent contains exact insertion orientation
  attempt+=len(add);success+=rank(whole)-rank(parent)
  if r-l>1:
   mid=(l+r)//2;visit(l,mid,whole);visit(mid,r,whole)
 if ops:visit(0,len(ops),[])
 return dict(answers=answers,intervals=iv,attempts=attempt,success=success,restored=success),dict(answers=answers,rebuildEdges=rebuild,scan=scan)
archive=json.loads((p/'evidence/experiment.json').read_text());assert len(archive)==80
for x in archive:
 assert generate(x['n'],x['T'],x['seed'])==x['ops'];a,b=ref(x['n'],x['ops']);assert a==x['offline'] and b==x['bfs']
cases=[[1,[]],[1,[dict(op='?',u=0,v=0)]],[64,generate(64,2000,4294967295)],[2,generate(2,2000,0)]]
for n in [2,8,64]:
 for T in [1,17,99]:
  for seed in [0,1,4294967295]:cases.append([n,generate(n,T,seed)])
js="const m=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>[m.offline(...a),m.bfs(...a)])))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for (n,ops),(a,b) in zip(cases,out):assert (a,b)==ref(n,ops)
print('80 archived +',len(cases),'additional; independent LCG, ordered BFS, per-segment active interval rank difference, attempts and rollback counts exact')
