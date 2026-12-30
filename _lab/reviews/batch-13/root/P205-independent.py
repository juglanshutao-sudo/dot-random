from pathlib import Path
import sys,json,collections
records=json.loads((Path(sys.argv[1])/'evidence/experiment.json').read_text());assert len(records)==80
counts=collections.Counter()
def comps(n,edges):
 a=[set() for _ in range(n)]
 for u,v in edges:a[u].add(v);a[v].add(u)
 seen=set();number=0;label={}
 for u in range(n):
  if u in seen:continue
  number+=1;seen.add(u);q=[u]
  for x in q:
   label[x]=number
   for y in a[x]-seen:seen.add(y);q.append(y)
 return number,label
for rec in records:
 n=rec['n'];ops=rec['ops'];active={};intervals=[];answers=[];scans=rebuild=0
 for t,x in enumerate(ops):
  u,v=x['u'],x['v'];edge=tuple(sorted((u,v)))
  if x['op']=='+':assert edge not in active;active[edge]=(t,u,v)
  elif x['op']=='-':
   l,eu,ev=active.pop(edge);intervals.append(dict(l=l,r=t,u=eu,v=ev))
  else:
   adj=[[] for _ in range(n)]
   for _,eu,ev in active.values():adj[eu].append(ev);adj[ev].append(eu)
   rebuild+=len(active);found=set([u]);q=collections.deque([u])
   while q:
    h=q.popleft()
    if h==v:break
    scans+=len(adj[h])
    for j in adj[h]:
     if j not in found:found.add(j);q.append(j)
   answers.append(dict(t=t,u=u,v=v,connected=v in found))
 for l,u,v in active.values():intervals.append(dict(l=l,r=len(ops),u=u,v=v))
 assert rec['offline']['intervals']==intervals and rec['bfs']['answers']==answers==rec['offline']['answers']
 assert rec['bfs']['scan']==scans and rec['bfs']['rebuildEdges']==rebuild
 # Independent set connectivity difference across canonical temporal node covers, no DSU.
 def walk(lo,hi,prior,pending):
  cover=[(e['u'],e['v']) for e in pending if e['l']<=lo and hi<=e['r']]
  remain=[e for e in pending if not (e['l']<=lo and hi<=e['r'])]
  all_edges=prior+cover
  c0,_=comps(n,prior);c1,_=comps(n,all_edges)
  attempts=len(cover);success=c0-c1
  if hi-lo>1:
   mid=(lo+hi)//2
   for a,b in [(lo,mid),(mid,hi)]:
    x,y=walk(a,b,all_edges,[e for e in remain if e['l']<b and e['r']>a]);attempts+=x;success+=y
  return attempts,success
 attempts,success=walk(0,len(ops),[],intervals)
 assert attempts==rec['offline']['attempts'] and success==rec['offline']['success']==rec['offline']['restored']
 counts.update(queries=len(answers),attempts=attempts,success=success,rebuild=rebuild,scan=scans)
print('80 timelines, all interval endpoints, answers, canonical cover and independent component-count merge oracle PASS',dict(counts))
