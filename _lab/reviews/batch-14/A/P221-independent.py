import sys,json,subprocess,math,itertools,gzip
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]).resolve()
def random(seed):
 mask=2**32-1
 def draw(bound):
  nonlocal seed
  while 1:
   seed=(seed+0x9e3779b9)&mask;x=seed
   x=((x^(x>>16))*0x21f0aaad)&mask
   x=((x^(x>>15))*0x735a2d97)&mask
   x=x^(x>>15)
   # use quotient range rather than relying on modulo-biased draw
   q,r=divmod(2**32,bound)
   if x<q*bound:return divmod(x,bound)[1]
 return draw
def reference(n,k,kind,seed):
 d=n//k
 if kind=='ramp':data=list(range(n))
 elif kind=='periodic':data=[100*int(i%d==0) for i in range(n)]
 else:data=[100*int(2*i>=n) for i in range(n)]
 rand=random(seed);idx=list(range(k))
 for i in range(k,n):
  pos=rand(i+1)
  if pos<k:idx[pos]=i
 offset=random(seed^0xfedcba98)(d)
 ids=[idx,list(range(k)),list(range(0,n,d)),list(range(offset,n,d))]
 target=sum(data)/n
 names=['Algorithm R','固定前缀','固定系统抽样','随机起点系统抽样']
 methods=[]
 for name,seq in zip(names,ids):
  assert len(seq)==k and len(set(seq))==k
  mean=sum(data[i] for i in seq)/k;methods.append(dict(name=name,ids=seq,mean=mean,error=mean-target))
 return dict(n=n,k=k,type=kind,seed=seed,data=data,target=target,offset=offset,methods=methods)
arch=p/'evidence/experiment.json';archive=json.loads(arch.read_text() if arch.exists() else gzip.decompress((p/'evidence/experiment.json.gz').read_bytes()));assert len(archive)==1200
for a in archive:assert a==reference(a['n'],a['k'],a['type'],a['seed'])
cases=[[n,k,kind,s] for n,k in [(1,1),(2,1),(2,2),(3,1),(3,3),(2000,1),(2000,2000),(2000,1000)] for kind in ['ramp','periodic','step'] for s in [0,4294967295]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.run(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for args,a in zip(cases,out):assert a==reference(*args)
# Exhaustive ideal uniform choices for tiny n/k, independent of deterministic PRNG implementation.
for n,k in [(4,2),(5,2),(6,3),(7,1)]:
 counts={}
 for choices in itertools.product(*(range(i+1) for i in range(k,n))):
  idx=list(range(k))
  for i,j in zip(range(k,n),choices):
   if j<k:idx[j]=i
  key=tuple(sorted(idx));counts[key]=counts.get(key,0)+1
 assert len(counts)==math.comb(n,k) and len(set(counts.values()))==1
print('1200 archive +',len(cases),'boundary streams; data/seed/rejection-sampler/IDs and all mean errors exact; 4 tiny ideal-choice enumerations uniform')
