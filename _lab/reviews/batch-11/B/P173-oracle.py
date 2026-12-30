import json,random,subprocess,itertools
from pathlib import Path
import numpy as np
rows=json.loads(Path('evidence/experiment.json').read_text());assert len(rows)==27
def oracle(A,B,b,cap,mode,record=False):
 n=len(A);cache=[];hits=miss=0;trace=[];per=dict(A=0,B=0,C=0)
 if mode=='naive':seq=itertools.product(range(n),repeat=3)
 else:seq=((I+i,J+j,K+k)for I,J,K in itertools.product(range(0,n,b),repeat=3)for i,j,k in itertools.product(range(min(b,n-I)),range(min(b,n-J)),range(min(b,n-K))))
 for i,j,k in seq:
  for name,x,y,op in [('A',i,k,'R'),('B',k,j,'R'),('C',i,j,'R'),('C',i,j,'W')]:
   key=f'{name}:{(x*n+y)//4}';hit=key in cache
   if hit:hits+=1;cache.remove(key)
   else:
    miss+=1;per[name]+=1
    if len(cache)==cap:cache.pop(0)
   cache.append(key)
   if record:trace.append(dict(line=key,hit=hit,op=op,i=x,j=y))
 return dict(C=(np.array(A,dtype=np.int64)@np.array(B,dtype=np.int64)).tolist(),hits=hits,misses=miss,accesses=hits+miss,per=per,trace=trace)
wins=losses=0
for r in rows:
 for mode in ['naive','blocked']:assert oracle(r['A'],r['B'],r['b'],r['cap'],mode)==r[mode]
 wins+=r['blocked']['misses']<r['naive']['misses'];losses+=r['blocked']['misses']>r['naive']['misses']
r=json.loads(Path('evidence/trace-example.json').read_text())
for mode in ['naive','blocked']:assert oracle(r['A'],r['B'],2,4,mode,True)==r[mode]
rng=random.Random(52);C=[]
for i in range(30):
 n=rng.randrange(1,11);A=[[rng.randrange(-5,6)for _ in range(n)]for _ in range(n)];B=[[rng.randrange(-5,6)for _ in range(n)]for _ in range(n)];C.append([A,B,rng.randrange(1,12),rng.randrange(1,50)])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(x=>['naive','blocked'].map(k=>M.multiply(...x,k,true)))))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(C),text=True,check=True,capture_output=True).stdout)
for x,z in zip(C,o):
 for mode,r in zip(['naive','blocked'],z):assert r==oracle(*x,mode,True)
print(len(rows),'raw workloads plus 30 random matrices/nondivisible tile and full trace, Python list LRU oracle and NumPy integer matmul, wins/losses',wins,losses)
