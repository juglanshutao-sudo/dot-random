import heapq,json,subprocess, pathlib,gzip
p=pathlib.Path('evidence/experiment.json');R=json.loads(p.read_text() if p.exists() else gzip.decompress(pathlib.Path(str(p)+'.gz').read_bytes()))
assert len(R)==288
Q=[r['shards'] for r in R]+[[[]],[[1,1],[],[1]] ,[[0]*100]*16]
O=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.run(x))))"],input=json.dumps(Q).encode()))
N=0
for i,(q,o) in enumerate(zip(Q,O)):
 ref=list(heapq.merge(*[[(t,j,k) for k,t in enumerate(a)] for j,a in enumerate(q)]))
 assert list(map(tuple,o['heap']['out']))==ref==list(map(tuple,o['pair']['out']))
 assert o['heap']['maxActive']==sum(bool(a) for a in q)
 lists=[[(t,j,k) for k,t in enumerate(a)] for j,a in enumerate(q)]
 passes=writes=comp=0
 while len(lists)>1:
  new=[]
  for j in range(0,len(lists)-1,2):
   a,b=lists[j:j+2]
   res=list(heapq.merge(a,b));writes+=len(res);new.append(res)
   if a and b:
    comp+=min(res.index(a[-1]),res.index(b[-1]))+1
  if len(lists)%2:new.append(lists[-1])
  passes+=1;lists=new
 assert [o['pair'][k] for k in ['passes','writes','comparisons']]==[passes,writes,comp]
 if i<len(R):
  r=R[i];s=r['seed'];expected=[]
  for j in range(r['k']):
   ar=[]
   for k in range(max(1,r['n']//8) if r['kind']=='uneven' and j else r['n']):
    s=(1664525*s+1013904223)%2**32
    ar.append((1000*j if r['kind']=='disjoint' else 0)+s*(8 if r['kind']=='ties' else 500)//2**32)
   expected.append(sorted(ar))
  assert expected==q and r['count']==len(ref)
  for k in ['heap','pair']:
   assert all(o[k][kk]==vv for kk,vv in r[k].items())
  N+=len(ref)
print('PASS all 288 seeded full shards,',N,'output tuples, independent heapq merge and per-layer pair counts; empty/ties/max')
