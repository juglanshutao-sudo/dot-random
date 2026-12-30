import sys,gzip,hashlib,json,subprocess,math
from pathlib import Path
import numpy as np
from scipy.ndimage import label,generate_binary_structure
p=Path(sys.argv[1]);raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().split()[0];rows=json.loads(raw)
def generate(r):
 w=r.get('w',r.get('n'));h=r.get('h',r.get('n'));s=r['seed'];out=[]
 for y in range(h):
  for x in range(w):
   s=(1664525*s+1013904223)%2**32;u=s/2**32;t=r['type']
   out.append(int(u<.15 if t=='sparse' else u<.75 if t=='dense' else (x+y)%2==0 if t=='checker' else u<(.85 if math.sin(x*.5)*math.cos(y*.5)>.1 else .1)))
 return out
def check(r):
 w=r.get('w',r.get('n'));h=r.get('h',r.get('n'));mode=r['mode'];g=np.array(r['g']).reshape(h,w);f=int(g.sum());N=w*h
 labels,n=label(g,generate_binary_structure(2,1 if mode==4 else 2))
 # SciPy independent exact components; normalize by first encounter.
 rem={0:0};canon=[]
 for i in labels.ravel():
  if i not in rem:rem[i]=len(rem)
  canon.append(rem[i])
 for k in ['bfs','uf']:
  assert r[k]['labels']==canon and r[k]['count']==n
 assert r['bfs']==dict(labels=canon,count=n,neighbors=f*mode,pops=f,scan=N)
 q=r['uf'];assert q['scan']==2*N and q['neighbors']==f*(mode//2)
 # independent exact count from previous-neighbor incidence; no provisional label needed for these metrics.
 counts=[]
 for y,x in zip(*np.nonzero(g)):
  prev=[(y-1,x),(y,x-1)]+([(y-1,x-1),(y-1,x+1)] if mode==8 else [])
  counts.append(sum(0<=a<h and 0<=b<w and g[a,b] for a,b in prev))
 pro=counts.count(0);u=sum(max(0,c-1) for c in counts)
 assert q['provisional']==pro and q['unionCalls']==u and q['findCalls']==2*u+f and q['merges']==pro-n
 # independent dictionary parent path-halving replay to count only actual parent jumps.
 parents={};sizes={};labs={};hops=0
 def find(z):
  nonlocal hops
  while parents[z]!=z:
   parents[z]=parents[parents[z]];z=parents[z];hops+=1
  return z
 for y,x in zip(*np.nonzero(g)):
  prev=[(y-1,x),(y,x-1)]+([(y-1,x-1),(y-1,x+1)] if mode==8 else [])
  L=[labs[a,b] for a,b in prev if (a,b) in labs]
  if not L:
   z=len(parents)+1;parents[z]=z;sizes[z]=1
  else:
   z=L[0]
   for a in L[1:]:
    c,d=find(z),find(a)
    if c==d:continue
    if sizes[d]>sizes[c]:c,d=d,c
    parents[d]=c;sizes[c]+=sizes[d]
  labs[y,x]=z
 for z in labs.values():find(z)
 assert hops==q['hops']
for r in rows:assert generate(r)==r['g'];check(r)
assert len(rows)==160
cases=[dict(w=w,h=h,g=g,mode=m) for w,h,g in [(1,1,[0]),(1,1,[1]),(1,80,[i%2 for i in range(80)]),(80,1,[1]*80),(80,80,[1]*6400),(80,80,[int((i//80+i%80)%2==0) for i in range(6400)])] for m in [4,8]]
(p/'a-inputs.json').write_text(json.dumps(cases))
extra=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(require('./a-inputs.json').map(z=>({...z,...M.solve(z.g,z.w,z.h,z.mode)}))));"],cwd=p))
for r in extra:check(r)
print(len(rows),'raw +',len(extra),'edges, independent SciPy all labels',sum(len(r['g']) for r in rows+extra),'pixels, all counters including path hops PASS')
