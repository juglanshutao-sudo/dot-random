import json,math,random,subprocess,itertools
from pathlib import Path
rows=json.loads(Path('evidence/experiment.json').read_text());assert len(rows)==96
def shortest(n,e,s):
 # Independent repeated relaxation.
 d=[math.inf]*n;d[s]=0
 for _ in range(n-1):
  prev=d[:]
  for i,j,w in e:d[j]=min(d[j],d[i]+w)
  if d==prev:break
 return [None if x==math.inf else x for x in d]
def simulate(n,e,s,dial):
 adj=[[]for _ in range(n)]
 for a,b,w in e:adj[a].append((b,w))
 dist=[math.inf]*n;dist[s]=0;done=set();order=[];stat=dict(push=0,pop=0,stale=0,edge=0,relax=0,heapCompare=0,bucketAdvance=0)
 h=[];b={};last=0
 def comp(a,b):
  stat['heapCompare']+=1
  return (a>b)-(a<b)
 def put(x):
  stat['push']+=1
  if dial:b.setdefault(x[0],[]).append(x)
  else:
   h.append(x);j=len(h)-1
   while j:
    p=(j-1)//2
    if comp(h[j],h[p])>=0:break
    h[j],h[p]=h[p],h[j];j=p
 def take():
  nonlocal last
  stat['pop']+=1
  if dial:
   d=min(b);stat['bucketAdvance']+=d-last;last=d;x=b[d].pop()
   if not b[d]:del b[d]
   return x
  x=h[0];tail=h.pop()
  if h:
   h[0]=tail;j=0
   while 2*j+1<len(h):
    q=2*j+1
    if q+1<len(h)and comp(h[q+1],h[q])<0:q+=1
    if comp(h[q],h[j])>=0:break
    h[q],h[j]=h[j],h[q];j=q
  return x
 put((0,s))
 while b if dial else h:
  d,t=take()
  if t in done or d!=dist[t]:stat['stale']+=1;continue
  done.add(t);order.append(t)
  for u,w in adj[t]:
   stat['edge']+=1
   if u not in done and d+w<dist[u]:
    dist[u]=d+w;stat['relax']+=1;put((d+w,u))
 return dict(dist=[None if x==math.inf else x for x in dist],stats=stat,finalized=order,bucketCount=(n-1)*max((w for a,b,w in e),default=0)+1 if dial else 0)
for row in rows:
 n,e=row['n'],row['e'];d=shortest(n,e,0)
 for mode in ['heap','dial']:assert row[mode]==simulate(n,e,0,mode=='dial') and row[mode]['dist']==d
rng=random.Random(19);cases=[[1,[],0],[2,[[0,1,0],[1,0,0]],0],[4,[[0,1,64],[1,2,64]],0]]
for i in range(75):
 n=rng.randrange(1,20);e=[[a,b,rng.randrange(0,65)]for a in range(n)for b in range(n)if rng.random()<.2];rng.shuffle(e);cases.append([n,e,rng.randrange(n)])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([n,e,s])=>[M.heap(n,e,s),M.dial(n,e,s)])))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for (n,e,s),r in zip(cases,o):
 for mode,v in zip(['heap','dial'],r):
  assert v==simulate(n,e,s,mode=='dial') and v['dist']==shortest(n,e,s)
print(len(rows),'raw all graphs and',len(cases),'random/zero/unreachable/selfloop cases independent Bellman-Ford and exact counters/finalization, Dial distance min-bucket skips')
