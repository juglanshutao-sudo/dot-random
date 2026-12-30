import json,collections,itertools
raw=json.load(open('evidence/raw.json'))
for x in raw:
 n=x['n']; N=n*n; a=[[] for _ in range(N)]
 assert len(x['edges'])==N-1
 assert len(set(tuple(sorted(e)) for e in x['edges']))==N-1
 for i,j in x['edges']:
  assert abs(i//n-j//n)+abs(i%n-j%n)==1
  a[i].append(j);a[j].append(i)
 best=0
 for i in range(N):
  q=collections.deque([i]);d={i:0}
  while q:
   u=q.popleft()
   for v in a[u]:
    if v not in d:d[v]=d[u]+1;q.append(v)
  assert len(d)==N
  best=max(best,max(d.values()))
 s=x['stats']; assert s['connected']==N and s['diameter']==best
 assert [s[k] for k in ['dead','straight','branch3','branch4']]==[sum(len(q)==d for q in a) for d in range(1,5)]
 assert len(s['path'])==best+1 and all(j in a[i] for i,j in zip(s['path'],s['path'][1:]))
pairs=list(zip(raw[::2],raw[1::2]))
for k in ['dead','diameter','branch3','branch4']:
 vals=[x['stats'][k]-y['stats'][k] for x,y in pairs];print(k,'DFS>Prim/equal/less',sum(v>0 for v in vals),sum(v==0 for v in vals),sum(v<0 for v in vals),'mean DFS',sum(x['stats'][k] for x,y in pairs)/len(pairs),'Prim',sum(y['stats'][k] for x,y in pairs)/len(pairs))
print('all-pairs BFS oracle, all 48 trees PASS')
