import sys,json,gzip,hashlib,subprocess
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().split()[0]
rows=json.loads(raw)
def rng(seed):
 s=seed
 while True:
  s=(s+0x9e3779b9)%2**32
  x=((s^(s>>16))*0x21f0aaad)%2**32;x=((x^(x>>15))*0x735a2d97)%2**32;yield (x^(x>>15))%2**32
def choose(g,n):
 for x in g:
  if x<2**32-2**32%n:return x%n
def check(r):
 x=r['x'];k=r['k'];truth=sorted(x)[k]
 for result in r['results']:
  a=np.asarray(x,dtype=np.int64);rank=k;g=rng(r['seed']);total=0;done=False
  for z in result['trace']:
   policy=result['p'];pivot=int(a[0] if policy=='first' else a[choose(g,len(a))] if policy=='random' else sorted([a[0],a[len(a)//2],a[-1]])[1])
   l=a<pivot;e=a==pivot;gmask=a>pivot
   L,E,G=map(lambda b:int(np.count_nonzero(b)),[l,e,gmask]);pc=3 if policy=='median3' else 0
   assert z==dict(n=len(a),k=rank,pivot=pivot,pivotComparisons=pc,less=L,equal=E,greater=G)
   total+=len(a)+pc
   if rank<L:a=a[l]
   elif rank>=L+E:a=a[gmask];rank-=L+E
   else:
    assert pivot==truth and result['value']==pivot and result['comparisons']==total;done=True;break
  assert done and total==sum(z['n']+z['pivotComparisons'] for z in result['trace'])
for r in rows:
 g=rng(r['seed']);x=[choose(g,5 if r['type']=='duplicate' else 100000) for _ in range(r['n'])]
 if r['type'] in ('sorted','reverse'):x.sort(reverse=r['type']=='reverse')
 assert x==r['x'];check(r)
assert len(rows)==192
cases=[dict(x=x,k=k,seed=s) for x in [[0],[0]*12,list(range(128)),list(range(128))[::-1],[-9007199254740991,0,9007199254740991,-1,1,1],list(range(2048))] for k in sorted({0,len(x)//2,len(x)-1}) for s in [0,4294967295]]
extra=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(r=>({...r,results:['first','random','median3'].map(p=>({p,...M.select(r.x,r.k,p,r.seed)}))}))))",json.dumps(cases)],cwd=p))
for r in extra:check(r)
print(len(rows),'raw +',len(extra),'boundary; full generation, stable partitions, all rank & counts, trace states',sum(len(z['trace']) for r in rows+extra for z in r['results']),'PASS')
