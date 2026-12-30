import itertools,random,json,subprocess,collections
rng=random.Random(462);cs=[];seen={}
for n in range(1,7):
 all_edges=list(itertools.combinations(range(n),2));degrees=set()
 for mask in range(1<<len(all_edges)):
  d=[0]*n
  for i,(u,v) in enumerate(all_edges):
   if mask>>i&1:d[u]+=1;d[v]+=1
  degrees.add(tuple(sorted(d)))
 seen[n]=degrees
 for d in itertools.combinations_with_replacement(range(n),n):
  d=list(d);rng.shuffle(d);cs.append(d)
small_count=len(cs)
for _ in range(120):
 n=rng.randrange(7,25)
 if rng.random()<.6:
  d=[0]*n
  for i,j in itertools.combinations(range(n),2):
   if rng.random()<.35:d[i]+=1;d[j]+=1
 else:d=[rng.randrange(n)for i in range(n)]
 cs.append(d)
cs += [[23]*24,[0]*24,[23]+[1]*23,[23]+[0]*23,[1]*23+[0]]
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>m.solve(a))))"
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cs).encode()))
for d,r in zip(cs,out):
 n=len(d);s=sorted(d,reverse=True);assert r['d']==d and r['s']==s and r['sum']==sum(d)
 inequality=[]
 for k in range(1,n+1):
  L=sum(s[:k]);R=k*(k-1)+sum(min(k,v) for v in s[k:]);inequality.append(L<=R)
  assert r['checks'][k-1]==dict(k=k,left=L,right=R,**{'pass':L<=R})
 expect=(sum(d)%2==0 and all(inequality))
 if n<=6:assert expect==(tuple(sorted(d)) in seen[n])
 assert r['graphical']==expect
 if expect:
  edges=[tuple(sorted(e))for e in r['edges']];assert len(edges)==len(set(edges)) and all(1<=u<v<=n for u,v in edges)
  counts=collections.Counter(v for e in edges for v in e);assert [counts[i] for i in range(1,n+1)]==d
 else:assert not r['edges']
 # Check complete reduction certificate against remaining degree multiset.
 rem={i+1:v for i,v in enumerate(d)}
 for t in r['trace']:
  b=sorted(rem.items(),key=lambda e:(-e[1],e[0]))
  assert t['before']==[{'id':i,'degree':v}for i,v in b]
  u,du=b[0];assert t['vertex']==u
  if t['state']=='fail':assert du>len(rem)-1 or any(v<=0 for i,v in b[1:du+1]);break
  if t['state']=='zero':assert du==0 and all(v==0 for v in rem.values());break
  assert t['state']=='reduce' and t['chosen']==[i for i,v in b[1:du+1]]
  del rem[u]
  for i in t['chosen']:rem[i]-=1
  assert {x['id']:x['degree'] for x in t['after']}==rem
print('PASS',small_count,'all sorted degree multisets n<=6 vs exhaustive simple graph enumeration; 125 larger/maximum stress cases, all EG inequalities, HH trace and exact witness degrees')
