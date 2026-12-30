import sys,json,subprocess
from pathlib import Path
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text())
def source(r):
 state=r['seed'];out=[]
 for i in range(r['k']):
  n=max(1,r['n']//8) if r['kind']=='uneven' and i else r['n'];x=[]
  for j in range(n):
   state=(1664525*state+1013904223)%2**32;u=state/2**32
   x.append(i*1000+int(500*u) if r['kind']=='disjoint' else int(u*(8 if r['kind']=='ties' else 500)))
  out.append(sorted(x))
 assert out==r['shards']
def paircounts(s):
 lists=[[(t,i,j)for j,t in enumerate(z)] for i,z in enumerate(s)];q=0;w=0;r=0
 while len(lists)>1:
  next=[]
  for i in range(0,len(lists),2):
   if i+1==len(lists):next.append(lists[i]);continue
   L,R=lists[i:i+2];z=sorted(L+R)
   if L and R:q+=min(z.index(L[-1]),z.index(R[-1]))+1
   w+=len(z);next.append(z)
  lists=next;r+=1
 return q,w,r
def heapcounts(s):
 # independent rank keys and path insertion/deletion shifts without swaps
 L=[[(t,i,j)for j,t in enumerate(z)] for i,z in enumerate(s)]
 heap=[];c=0;peak=0
 def insert(v):
  nonlocal c,peak
  heap.append(v);i=len(heap)-1;peak=max(peak,len(heap))
  while i>0:
   pr=(i-1)//2;c+=1
   if heap[pr]<=v:break
   heap[i]=heap[pr];i=pr
  heap[i]=v
 def remove():
  nonlocal c
  res=heap[0];v=heap.pop()
  if heap:
   i=0
   while 2*i+1<len(heap):
    cand=[2*i+1,2*i+2] if 2*i+2<len(heap) else [2*i+1]
    j=min(cand,key=heap.__getitem__);c+=len(cand)
    if v<=heap[j]:break
    heap[i]=heap[j];i=j
   heap[i]=v
  return res
 for z in L:
  if z:insert(z[0])
 out=[]
 while heap:
  v=remove();out.append(v);_,i,j=v
  if j+1<len(L[i]):insert(L[i][j+1])
 return c,peak,out
def check(r,z):
 s=r['shards'];expected=sorted([t,i,j]for i,a in enumerate(s)for j,t in enumerate(a))
 assert z['heap']['out']==expected and z['pair']['out']==expected
 c,w,t=paircounts(s);h,a,out=heapcounts(s)
 assert z['pair']['comparisons']==c and z['pair']['writes']==w and z['pair']['passes']==t
 assert z['heap']['comparisons']==h and z['heap']['maxActive']==a and list(map(list,out))==expected
 if 'count'in r:
  assert len(expected)==r['count']
  for k in ['pair','heap']:assert {a:v for a,v in z[k].items() if a!='out'}==r[k]
for r in rows:source(r)
extra=[dict(shards=s) for s in [[[]],[[0]],[[],[],[2,2,2],[]],[[1000000],[0]],[[0]*100]*16,[list(range(100)),[],[5],[1,1,1]],[[i] for i in range(15,-1,-1)]]]
(p/'a-inputs.json').write_text(json.dumps(rows+extra))
out=subprocess.check_output(['node','-e',"const M=require('./model');for(const z of require('./a-inputs.json'))console.log(JSON.stringify(M.run(z.shards)));"],cwd=p).splitlines()
assert len(out)==len(rows)+len(extra)
for r,z in zip(rows+extra,out):check(r,json.loads(z))
print(len(rows),'raw+',len(extra),'edge cases; full stable records',sum(r['count'] for r in rows),'and all counters exact; pair wins',sum(r['pair']['comparisons']<r['heap']['comparisons'] for r in rows),'ties',sum(r['pair']['comparisons']==r['heap']['comparisons'] for r in rows),'PASS')
