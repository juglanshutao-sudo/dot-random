import sys,json,subprocess,itertools,random
from pathlib import Path
from collections import OrderedDict,Counter
import numpy as np
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==27
def generate(n,seed):
 a=[]
 for _ in range(2*n*n):
  seed=(1664525*seed+1013904223)%2**32;a.append(seed*11//2**32-5)
 return np.array(a).reshape(2,n,n).tolist()
def ref(A,B,b,cap,mode,record=False):
 n=len(A);work=list(itertools.product(range(n),repeat=3))
 if mode=='blocked':work.sort(key=lambda t:tuple(x//b for x in t)+t)
 lru=OrderedDict();hits=misses=0;per=dict(A=0,B=0,C=0);trace=[]
 for i,j,k in work:
  for name,ii,jj,op in [('A',i,k,'R'),('B',k,j,'R'),('C',i,j,'R'),('C',i,j,'W')]:
   key=(name,(ii*n+jj)//4);hit=key in lru
   if hit:hits+=1;lru.move_to_end(key)
   else:
    misses+=1;per[name]+=1;lru[key]=True
    if len(lru)>cap:lru.popitem(last=False)
   if record:trace.append(dict(line=f'{name}:{key[1]}',hit=hit,op=op,i=ii,j=jj))
 return dict(C=(np.array(A,dtype=np.int64)@np.array(B,dtype=np.int64)).tolist(),hits=hits,misses=misses,accesses=hits+misses,per=per,trace=trace)
for row in rows:
 A,B=generate(row['n'],12);assert A==row['A'] and B==row['B']
 for mode in ['naive','blocked']:assert ref(A,B,row['b'],row['cap'],mode)==row[mode]
sample=json.loads((p/'evidence/trace-example.json').read_text())
for mode in ['naive','blocked']:assert ref(sample['A'],sample['B'],2,4,mode,True)==sample[mode]
r=random.Random(31);cases=[]
for n,b,c in [(1,1,1),(2,48,4096),(5,3,1),(7,4,17),(9,1,64),(13,6,16),(48,7,4096),(48,1,1)]:
 A=[[r.randint(-1000,1000) for _ in range(n)] for _ in range(n)];B=[[r.randint(-1000,1000) for _ in range(n)] for _ in range(n)]
 for mode in ['naive','blocked']:cases.append([A,B,b,c,mode,n<14])
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>m.multiply(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
for c,v in zip(cases,out):assert ref(*c)==v
print('27 archived paired experiments and actual trace, 16 extra modes incl cap1/4096 n48, independent NumPy matmul/OrderedDict LRU sorted iteration tuples exact')
print('blocked wins',sum(x['blocked']['misses']<x['naive']['misses'] for x in rows),'losses',sum(x['blocked']['misses']>x['naive']['misses'] for x in rows),'ties',sum(x['blocked']['misses']==x['naive']['misses'] for x in rows))
