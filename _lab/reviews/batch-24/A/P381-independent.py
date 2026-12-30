import json,sys,gzip,hashlib,subprocess,math
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().split()[0];rows=json.loads(raw)
def source(r):
 w=h=r['n'];s=r['seed'];kind=r['type'];area=r['area']
 def d(n):
  nonlocal s
  s=(s*1664525+1013904223)%2**32;return s*n//2**32
 g=[i%w-i//w if kind=='gradient' else (d(21)-10 if d(10)==0 else 0) if kind=='sparse' else d(21)-10 for i in range(w*h)]
 qs=[]
 for _ in range(r['q']):
  a=1+d(min(w,3)) if area=='small' else math.ceil(w/2)+d(w-math.ceil(w/2)+1) if area=='large' else 1+d(w)
  b=1+d(min(h,3)) if area=='small' else math.ceil(h/2)+d(h-math.ceil(h/2)+1) if area=='large' else 1+d(h)
  x,y=d(w-a+1),d(h-b+1);qs.append([x,y,x+a,y+b])
 assert r['g']==g and r['qs']==qs
def check(r):
 w=r.get('w',r.get('n'));h=r.get('h',r.get('n'));g=np.array(r['g'],dtype=np.int64).reshape(h,w)
 S=np.pad(g.cumsum(0).cumsum(1),((1,0),(1,0)))
 assert S.tolist()==r['S']
 counts=0
 for rect,z in zip(r['qs'],r['results']):
  x,y,u,v=rect;A=(u-x)*(v-y);s=int(g[y:v,x:u].sum());counts+=A;assert z==dict(rect=rect,area=A,sum=s,direct=s)
 assert len(r['results'])==len(r['qs']) and r['directOps']==counts and r['queryOps']==3*len(r['qs']) and r['buildOps']==2*w*h
for r in rows:source(r);check(r)
assert len(rows)==162
cases=[dict(w=w,h=h,g=g,qs=q)for w,h,g,q in [(1,1,[1],[]),(1,1,[-1000000],[[0,0,1,1]]),(64,64,[1000000]*4096,[[0,0,64,64]]*2000),(64,1,[-1000000]*64,[[0,0,64,1]]),(1,64,list(range(64)),[[0,1,1,64]]),(4,3,list(range(12)),[[0,0,4,3],[1,1,4,3]])]]
(p/'a-inputs.json').write_text(json.dumps(cases))
extra=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(require('./a-inputs.json').map(z=>({...z,...M.solve(z.g,z.w,z.h,z.qs)}))));"],cwd=p))
for r in extra:check(r)
print(len(rows),'raw+',len(extra),'extreme, independent NumPy int64 prefix/slice rectangle sums, actual',sum(len(r['qs'])for r in rows+extra),'queries and build/query/direct counts PASS')
