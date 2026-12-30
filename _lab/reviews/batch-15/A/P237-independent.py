import sys,json,subprocess,gzip,itertools
from pathlib import Path
p=Path(sys.argv[1]).resolve()
def generate(n,kind,s):
 out=[]
 for i in range(n):
  s=(1664525*s+1013904223)%2**32;out.append(s*(5 if kind=='few' else 1000)//2**32)
 return sorted(out,reverse=kind=='reverse') if kind in ('sorted','reverse') else out
def reference(keys):
 ids=list(range(len(keys)));mc=mw=qc=sw=0
 def merge(v):
  nonlocal mc,mw
  if len(v)<2:return v
  a=merge(v[:len(v)//2]);b=merge(v[len(v)//2:]);i=j=0;out=[]
  while i<len(a) and j<len(b):
   mc+=1
   if keys[a[i]]<=keys[b[j]]:out.append(a[i]);i+=1
   else:out.append(b[j]);j+=1
  out+=a[i:]+b[j:];mw+=2*len(v);return out
 a=merge(ids);stack=[(0,len(ids)-1)];b=ids.copy()
 while stack:
  l,r=stack.pop()
  if l>=r:continue
  p=keys[b[r]]
  # independent partition via mask scanning; update original indices as partition swaps occur
  good=[j for j in range(l,r) if keys[b[j]]<=p];qc+=r-l
  # keys encountered in scan never change until visited, since earlier swaps only involve visited positions
  dst=l
  for j in good:
   if j!=dst:b[dst],b[j]=b[j],b[dst];sw+=1
   dst+=1
  if dst!=r:b[dst],b[r]=b[r],b[dst];sw+=1
  stack.extend([(l,dst-1),(dst+1,r)])
 stable=sorted(ids,key=lambda i:keys[i]);assert a==stable and sorted(b)==ids and [keys[i] for i in b]==[keys[i] for i in a]
 def encode(v,c,w,s):return dict(items=[dict(key=keys[i],id=i) for i in v],comparisons=c,writes=w,swaps=s,stable=v==stable)
 return dict(merge=encode(a,mc,mw,0),quick=encode(b,qc,2*sw,sw))
archive=json.loads(gzip.decompress((p/'evidence/experiment.json.gz').read_bytes()));assert len(archive)==480
for r in archive:
 assert r['keys']==generate(r['n'],r['type'],r['seed']);v=reference(r['keys']);assert all(r[k]==v[k] for k in v)
cases=[[],[1],[2,2,1],list(range(512)),list(range(511,-1,-1)),[0]*512,[-1000000,1000000,0,-1000000]]+[[i for i in seq] for n in range(1,7) for seq in itertools.product(range(3),repeat=n)]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.sort(a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for a,r in zip(cases,out):assert r==reference(a)
print('480 archived +',len(cases),'extra arrays; stable oracle, list merge and independent mask/iterative Lomuto, exact permutations/counters')
