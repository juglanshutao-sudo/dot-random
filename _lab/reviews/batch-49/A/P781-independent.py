import sys,hashlib,json,subprocess,random,itertools
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def oracle(keys,queries):
 word=list(dict.fromkeys(keys));prefix={''};child={'':[]}
 for s in word:
  for i in range(1,len(s)+1):
   x=s[:i]
   if x not in prefix:prefix.add(x);child[x]=[];child[x[:-1]].append(x)
 endpoints={x for x in prefix if not x or x in word or len(child[x])!=1}
 edges={}
 for x in endpoints:
  arr=[]
  for y in child[x]:
   while y not in endpoints:y=child[y][0]
   arr.append(y)
  edges[x]=arr
 def metric(G):
  labels=[len(q)-len(k) for k,arr in G.items() for q in arr]
  return dict(nodes=len(G),edges=len(labels),symbols=sum(labels),maxLabel=max(labels,default=0))
 def lookup(G,s):
  pos='';cmp=0;vis=1
  while len(pos)<len(s):
   i=len(pos);dest=None
   for k in G[pos]:
    cmp+=1
    if k[i]==s[i]:dest=k;break
   if dest is None:return dict(found=False,cmp=cmp,visits=vis)
   for j in range(i+1,len(dest)):
    if j>=len(s):return dict(found=False,cmp=cmp,visits=vis)
    cmp+=1
    if dest[j]!=s[j]:return dict(found=False,cmp=cmp,visits=vis)
   pos=dest;vis+=1
  return dict(found=(pos in word),cmp=cmp,visits=vis)
 def lab(G):
  return sorted((x,q[len(x):],q,q in word) for x,arr in G.items() for q in arr)
 return [metric(child),metric(edges),lab(child),lab(edges),[lookup(child,s) for s in queries],[lookup(edges,s) for s in queries]]
rng=random.Random(781);cases=[]
alphabet='ab汉😀';K=[''.join(a) for n in [1,2,3] for a in itertools.product('ab',repeat=n)];qs=K+['','abba','aababa','x','汉','😀']
for _ in range(100):
 words=rng.sample(K,rng.randrange(len(K)+1));rng.shuffle(words);cases.append([words,qs])
for _ in range(80):
 keys=[''.join(rng.choice(alphabet) for j in range(rng.randrange(1,12))) for k in range(rng.randrange(0,60))]
 queries=keys[:10]+[s[:rng.randrange(len(s)+1)] for s in keys[:20]]+['未','😀😀','a','']
 cases.append([keys,queries])
cases.extend([[['compression','compress','comp','😀汉','😀汉字','a<b','a&b'],['comp','com','compressi','😀','😀汉','😀汉字','a<b','a&b','not']],[[],['','x','😀']]])
js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([k,q])=>{let a=m.make(k),b=m.compress(a);return [m.stats(a),m.stats(b),m.labels(a),m.labels(b),q.map(s=>m.lookup(a,s)),q.map(s=>m.lookup(b,s))]})))"
NQ=0
for i in range(0,len(cases),15):
 cs=cases[i:i+15];out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(cs)]))
 for (keys,q),ans in zip(cs,out):
  a=oracle(keys,q)
  for j in (2,3):ans[j]=sorted((r['from'],r['label'],r['to'],r['term']) for r in ans[j])
  assert ans==a
  assert all(x['found']==(s in keys) and y['found']==x['found'] and x['cmp']==y['cmp'] and y['visits']<=x['visits'] for s,x,y in zip(q,a[4],a[5]));NQ+=len(q)
print(len(cases),'structures: independent prefix-set compression, edge labels, terminal membership and',NQ,'exact query rows including Unicode, prefix and mid-edge misses')
def base36(i):
 s='0123456789abcdefghijklmnopqrstuvwxyz';return s[i//36]+s[i%36]
rows=[json.loads(s) for s in (p/'evidence/experiment.log').read_text().splitlines() if s.startswith('{')]
for e in rows:
 sums=[dict(nodes=0,edges=0,symbols=0,cmp=0,visits=0) for _ in range(2)];count=found=0
 for t in range(1,41):
  seed=(t*2654435761)&0xffffffff
  def word(k):
   global seed
   a=[]
   for i in range(k):seed=(seed*1664525+1013904223)&0xffffffff;a.append(chr(97+(seed>>8)%26))
   return ''.join(a)
  pref=word(e['shared']);keys=[pref+word(5)+base36(i) for i in range(e['n'])];queries=keys+[x[:-1]+'_' for x in keys]
  a=oracle(keys,queries);count+=len(queries);found+=len(keys)
  for i,s in enumerate(sums):
   for k in ['nodes','edges','symbols']:s[k]+=a[i][k]
   for q in a[4+i]:
    s['cmp']+=q['cmp'];s['visits']+=q['visits']
 assert sums==[e['characterTrie'],e['radixTrie']] and count==e['queryCount'] and found==e['found']
assert len(rows)==9
print('all nine archived workload groups x40 seeds reconstructed: exact edge/node/symbol, comparisons and visits')
