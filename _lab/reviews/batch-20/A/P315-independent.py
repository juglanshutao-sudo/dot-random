import json,sys,subprocess
from pathlib import Path
from collections import Counter
import numpy as np
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text())
def sortcount(xs):
 n=len(xs)
 if n<2:return 0
 mid=n//2
 # number of comparisons to merge = first exhaustion of either origin's final entry in stable combined sort
 order=sorted(range(n),key=lambda i:xs[i])
 i=max(j for j,i in enumerate(order) if i<mid)
 j=max(j for j,i in enumerate(order) if i>=mid)
 return min(i,j)+1+sortcount(xs[:mid])+sortcount(xs[mid:])
def scancount(a,b):
 A=Counter(a);B=Counter(b);total=0;remain=[len(a),len(b)]
 for k in sorted(A.keys()|B.keys()):
  l,r=A[k],B[k]
  if not all(remain):break
  if l and r:total+=l+r-1+(remain[0]>l)+(remain[1]>r)
  else:total+=l+r
  remain[0]-=l;remain[1]-=r
 return total
def check(r,z):
 a,b=r['a'],r['b'];aa=np.array(a,dtype=np.int64);bb=np.array(b,dtype=np.int64)
 truth=np.argwhere(aa[:,None]==bb[None,:]).tolist()
 assert sorted(z['hash']['pairs'])==truth and sorted(z['merge']['pairs'])==truth
 if 'count'in r:assert len(truth)==r['count']
 h=z['hash'];m=z['merge']
 assert h['lookups']==len(a)+len(b) and h['inserts']==h['bucketCount']==len(set(b)) and h['retainedRefs']==len(b)
 assert m['retainedRefs']==len(a)+len(b) and m['sortComparisons']==sortcount(a)+sortcount(b) and m['scanComparisons']==scancount(a,b)
 for k in ['hash','merge']:
  if k in r:assert r[k]=={i:v for i,v in z[k].items() if i!='pairs'}
for r in rows:
 seed=r['seed'];a=[];b=[]
 for i in range(r['n']):
  seed=(1664525*seed+1013904223)%2**32;x=seed/2**32;seed=(1664525*seed+1013904223)%2**32;y=seed/2**32
  k=r['kind'];a.append(i if k=='unique' else 0 if k=='skew' and x<.8 else int(x*32));b.append(r['n']-1-i if k=='unique' else 100+int(y*32) if k=='disjoint' else 0 if k=='skew' and y<.8 else int(y*32))
 assert a==r['a'] and b==r['b']
extra=[dict(a=a,b=b) for a,b in [([],[]),([], [0]),([0],[]),([0]*200,[0]*200),([9007199254740991,-9007199254740991],[9007199254740991]),([2,2,1,1,0],[1,1,3]),(list(range(200)),list(range(199,-1,-1)))]]
inp=rows+extra;(p/'a-inputs.json').write_text(json.dumps(inp))
# use NDJSON to avoid oversized argument and avoid storing huge outputs persistently.
out=subprocess.check_output(['node','-e',"const M=require('./model');for(const r of require('./a-inputs.json'))console.log(JSON.stringify(M.compare(r.a,r.b)))"],cwd=p).splitlines()
for r,z in zip(inp,out):check(r,json.loads(z))
assert len(out)==len(inp);print(len(rows),'raw +',len(extra),'edge cases; complete index pairs',sum(r['count'] for r in rows),'and actual counts by independent exhaustion/group formula PASS')
