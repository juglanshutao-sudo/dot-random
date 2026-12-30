import json,random,heapq,collections,subprocess,itertools
from functools import lru_cache
def adj(n,a):
 g=[[]for _ in range(n)]
 for i,e in enumerate(a):
  u,v,w=e['u'],e['v'],e['w'];g[u].append((v,w,i));g[v].append((u,w,i))
 return g
def walk(n,a):
 # Independent shortest closed walk that has covered every original edge, expanded state (vertex, covered mask).
 g=adj(n,a);goal=(1<<len(a))-1;D={(0,0):0};q=[(0,0,0)]
 while q:
  d,u,m=heapq.heappop(q)
  if D[u,m]!=d:continue
  if u==0 and m==goal:return d
  for v,w,i in g[u]:
   z=m|1<<i;k=d+w
   if k<D.get((v,z),float('inf')):D[v,z]=k;heapq.heappush(q,(k,v,z))
 return None
def check(n,a,r,fullwalk=True):
 g=adj(n,a);D=[]
 for src in range(n):
  dist=[float('inf')]*n;dist[src]=0;q=[(0,src)]
  while q:
   d,u=heapq.heappop(q)
   if d!=dist[u]:continue
   for v,w,i in g[u]:
    if d+w<dist[v]:dist[v]=d+w;heapq.heappush(q,(d+w,v))
  D.append(dist)
 assert D==r['D'];odd=[i for i in range(n)if len(g[i])%2];assert odd==r['odd']
 @lru_cache(None)
 def pairs(nodes):
  if not nodes:return 0
  return min(D[nodes[0]][v]+pairs(nodes[1:i]+nodes[i+1:])for i,v in enumerate(nodes[1:],1))
 extra=pairs(tuple(odd));base=sum(e['w']for e in a);assert r['base']==base and r['extra']==extra and r['total']==base+extra
 if fullwalk:assert walk(n,a)==r['total']
 lookup={tuple(sorted((e['u'],e['v']))):(i,e['w'])for i,e in enumerate(a)}
 m=collections.Counter();p=r['path'];assert p[0]==p[-1]==0
 for u,v in zip(p,p[1:]):i,w=lookup[tuple(sorted((u,v)))];m[i]+=1
 assert [m[i]for i in range(len(a))]==r['mult'] and all(x>=1 for x in r['mult'])
 assert sum(m[i]*a[i]['w']for i in m)==r['total']
 ends=[];mult=[1]*len(a)
 for pair in r['pairs']:
  p=pair['path'];ends.extend([p[0],p[-1]]);cost=0
  for u,v in zip(p,p[1:]):i,w=lookup[tuple(sorted((u,v)))];mult[i]+=1;cost+=w
  assert cost==pair['cost']==D[p[0]][p[-1]]
 assert sorted(ends)==odd and mult==r['mult']
if __name__=='__main__':
 rng=random.Random(571);cases=[]
 for i in range(44):
  n=rng.randint(2,7);a=[{'u':rng.randrange(v),'v':v,'w':rng.randrange(1,31)}for v in range(1,n)]
  avail=[(u,v)for u,v in itertools.combinations(range(n),2)if not any(x['u']==u and x['v']==v for x in a)]
  rng.shuffle(avail)
  for u,v in avail[:rng.randint(0,min(len(avail),10-len(a)))]:a.append({'u':u,'v':v,'w':rng.randrange(1,31)})
  cases.append([n,a])
 # Additional largest allowed graph, check direct route state too.
 n=8;a=[{'u':i,'v':i+1,'w':i+1}for i in range(n-1)];a += [{'u':u,'v':v,'w':11+u+v}for u,v in [(0,2),(0,4),(0,6),(1,3),(1,5),(2,4),(3,7)]];cases.append([n,a])
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(c=>m.solve(...c))))"
 rs=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),capture_output=True,text=True,check=True).stdout)
 for (n,a),r in zip(cases,rs):check(n,a,r)
 print('PASS',len(cases),'fresh connected graphs via independent edge-coverage-state Dijkstra, all-pairs Dijkstra and pairing, complete closed route/edge multiplicity')
