import sys,hashlib,json,itertools,random,subprocess,statistics
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def oracle(keys,m,robin,q):
 t=[None]*m;r=[]
 for key in keys:
  if key in t:r.append(dict(key=key,status='重复',probes=0,swaps=0));continue
  if None not in t:r.append(dict(key=key,status='满表',probes=0,swaps=0));continue
  i=key%m;probes=swaps=0;carry=key
  while True:
   probes+=1
   if t[i] is None:t[i]=carry;break
   if robin and (i-carry%m)%m>(i-t[i]%m)%m:carry,t[i]=t[i],carry;swaps+=1
   i=(i+1)%m
  r.append(dict(key=key,status='插入',probes=probes,swaps=swaps))
 d=[None if x is None else dict(key=x,d=(i-x%m)%m) for i,x in enumerate(t)]
 results=[]
 for key in q:
  for attempt in range(m):
   idx=(key%m+attempt)%m
   if t[idx] is None:result=(False,attempt+1,'空槽');break
   if t[idx]==key:result=(True,attempt+1,'命中');break
   if robin and (idx-t[idx]%m)%m<attempt:result=(False,attempt+1,'提前终止');break
  else:result=(False,m,'整表')
  found,probes,stop=result;assert found==(key in t)
  results.append(dict(found=found,probes=probes,stop=stop))
 st=[]
 for accepted in (True,False):
  z=[r['probes'] for r in results if r['found']==accepted]
  st.append(dict(mean=statistics.mean(z) if z else 0,max=max(z) if z else 0,variance=statistics.pvariance(z) if z else 0))
 return dict(t=d,rows=r,count=sum(x is not None for x in t)),results,st
cases=[]
for l in range(5):
 for keys in itertools.product([-4,0,1,4,9],repeat=l):cases.append([list(keys),4, list(range(-6,11))])
rng=random.Random(733)
for m in [4,7,12,31,64]:
 for i in range(12):
  keys=[rng.randint(-4*m,4*m) for _ in range(rng.randint(0,100))];q=keys[:30]+[rng.randint(-5*m,5*m) for _ in range(30)]
  cases.append([keys,m,q])
nquery=0;early=0
for i in range(0,len(cases),40):
 cs=cases[i:i+40]
 js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([a,n,q])=>[false,true].map(r=>{const v=m.build(a,n,r),s=q.map(k=>m.search(v.t,k,r));return [v,s,[true,false].map(f=>m.stats(s.filter(x=>x.found===f).map(x=>x.probes)))]}))));"
 out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(cs)]))
 for (a,m,q),pair in zip(cs,out):
  for r,(t,s,stats) in zip((False,True),pair):
   u,v,w=oracle(a,m,r,q);assert t==u and s==v
   nquery+=len(s);early+=sum(x['stop']=='提前终止' for x in s)
   for x,y in zip(stats,w):
    for k in x:assert abs(x[k]-y[k])<1e-11
print(len(cases)*2,'table builds;',nquery,'query rows plus online-set truth and independent direct displacement; early stops',early)
seed=12345
def rng(n):
 global seed
 seed=(seed*1664525+1013904223)&0xffffffff
 return (seed>>8)%n
rows=[json.loads(x) for x in (p/'evidence/experiment.log').read_text().splitlines() if x.startswith('{')]
for a in rows:
 s=[[],[]];f=[[],[]];sw=0
 for trial in range(a['samples']):
  keys=[]
  while len(keys)<a['size']:
   v=rng(2048)*{'uniform':1,'two-homes':16,'one-home':32}[a['mode']]
   if v not in keys:keys.append(v)
  for r in (False,True):
   tab,qs,_=oracle(keys,32,r,keys+list(range(100000,100032)))
   s[int(r)]+=[z['probes'] for z in qs[:len(keys)]];f[int(r)]+=[z['probes'] for z in qs[len(keys):]]
   if r:sw+=sum(z['swaps'] for z in tab['rows'])
 assert a['swaps']==sw
 for label,series in [('success',s),('miss',f)]:
  for d,z in zip(a[label],series):
   assert abs(d['mean']-statistics.mean(z))<1e-11 and d['max']==max(z) and abs(d['variance']-statistics.pvariance(z))<1e-11
assert len(rows)==9
print('all nine archived workload distributions ×20 seeded trials independently reconstructed')
