import json,random,subprocess,collections
rng=random.Random(510);cs=[]
for _ in range(150):
 n=rng.randint(1,12);rows=[[rng.randrange(n),rng.randrange(n)]for i in range(n)];start=rng.randrange(n);F=[i for i in range(n)if rng.random()<.5];cs.append([rows,start,F])
cs += [[[[0,0]],0,[]],[[[1,0],[1,1],[2,2]],0,[1]],[ [[(i+1)%12,i]for i in range(12)],0,[0]],[[[1,1],[0,0]],0,[0,1]]]
bad=[[[[1,0]],0,[]],[[[0,0]],1,[]],[[[0,0]],0,[1]], [[],0,[]]]
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>{try{return m.solve(...a)}catch(e){return {error:e.message}}})))"
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cs+bad).encode()))
def reachable(rows,start):
 seen={start};q=[start]
 for v in q:
  for u in rows[v]:
   if u not in seen:seen.add(u);q.append(u)
 return seen
def distinguish(rows,F,u,v):
 q=collections.deque([(u,v,'')]);seen={(u,v)}
 while q:
  a,b,s=q.popleft()
  if (a in F)!=(b in F):return s
  for k in range(2):
   x,y=rows[a][k],rows[b][k]
   if (x,y)not in seen:seen.add((x,y));q.append((x,y,s+str(k)))
 return None
def accepts(rows,start,F,s):
 for c in s:start=rows[start][int(c)]
 return start in F
for (rows,start,F),r in zip(cs,out):
 F=set(F);R=reachable(rows,start);n=len(rows)
 assert r['reachable']==sorted(R) and r['unreachable']==sorted(set(range(n))-R)
 D={(u,v):distinguish(rows,F,u,v)for u in R for v in R}
 groups=[]
 for u in sorted(R):
  if not any(u in g for g in groups):groups.append([v for v in sorted(R)if D[u,v]is None])
 assert r['groups']==groups
 for u in range(n):
  assert r['classOf'][u]==(next(i for i,g in enumerate(groups)if u in g)if u in R else -1)
  for v in R:
   if u not in R:assert r['witnesses'][u][v]is None;continue
   s=r['witnesses'][u][v];w=D[u,v]
   assert (s is None)==(w is None)
   if s is not None:assert len(s)==len(w) and accepts(rows,u,F,s)!=accepts(rows,v,F,s)
 # Trace partitions exactly distinguishability by shortest word length.
 for i,t in enumerate(r['trace']):
  G=[]
  for u in sorted(R):
   if not any(u in g for g in G):G.append([v for v in sorted(R)if D[u,v]is None or len(D[u,v])>i])
  assert t==G
 for i,g in enumerate(groups):
  assert r['reduced'][i]==[r['classOf'][z]for z in rows[g[0]]]
  assert all((u in F)==(i in r['reducedFinal'])for u in g)
 assert r['reducedStart']==r['classOf'][start]
 # Product reachable pairs between original and quotient prove language agreement.
 seen={(start,r['reducedStart'])};q=list(seen)
 for u,v in q:
  assert (u in F)==(v in r['reducedFinal'])
  for a in range(2):
   t=(rows[u][a],r['reduced'][v][a])
   if t not in seen:seen.add(t);q.append(t)
for r in out[len(cs):]:assert 'error'in r
print('PASS',len(cs),'independent reachable product-automaton BFS pair distinguishability shortest witness, quotient equivalence/minimality, every refinement partition and language product proof, 4 invalid cases')
