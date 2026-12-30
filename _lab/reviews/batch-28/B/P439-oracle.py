import json,csv,collections,math
from pathlib import Path
def bfs(adj,u):
 d={u:0};q=collections.deque([u])
 while q:
  u=q.popleft()
  for v in adj[u]:
   if v not in d:d[v]=d[u]+1;q.append(v)
 return d
data=json.loads(Path('evidence/raw.json').read_text())
rows=list(csv.DictReader(Path('evidence/metrics.csv').open()))
assert len(data)==len(rows)==48
pairs={}
for sample,row in zip(data,rows):
 n,seed,mode,edges,s=(sample[k] for k in ('n','seed','type','edges','stats'))
 N=n*n
 adj=[set() for _ in range(N)]
 for u,v in edges:
  assert 0<=u<N and 0<=v<N and abs(u//n-v//n)+abs(u%n-v%n)==1
  assert v not in adj[u]
  adj[u].add(v);adj[v].add(u)
 assert len(edges)==N-1 and len(bfs(adj,0))==N
 ds=collections.Counter(map(len,adj))
 assert ds==collections.Counter({1:s['dead'],2:s['straight'],3:s['branch3'],4:s['branch4']})
 diam=max(max(bfs(adj,i).values()) for i in range(N))
 assert s['diameter']==diam and len(s['path'])==diam+1 and len(set(s['path']))==len(s['path'])
 assert all(v in adj[u] for u,v in zip(s['path'],s['path'][1:])) and s['connected']==N
 assert [row[k] for k in ('size','seed','type','edges','connected','dead','degree2','degree3','degree4','diameter')]==list(map(str,[n,seed,mode,N-1,N,ds[1],ds[2],ds[3],ds[4],diam]))
 pairs.setdefault((n,seed),{})[mode]=(ds[1],diam)
assert len(pairs)==24 and all(set(v)=={'dfs','prim'} for v in pairs.values())
print('PASS independent exhaustive BFS all vertices: 48 mazes/24 paired seeds, connected grid-adjacent unique tree edges, exact degree counts, diameters and path witnesses, CSV parity')
print('Paired DFS vs Prim dead-end counts:',collections.Counter((d['dfs'][0]>d['prim'][0])-(d['dfs'][0]<d['prim'][0]) for d in pairs.values()))
