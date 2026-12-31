import json,subprocess,random,gzip
from collections import Counter
def ref(seq,k):
 f=Counter(seq);est=[None]*32;err=[None]*32;mg=[0]*32;used=0;dec=0
 for x in seq:
  if est[x] is not None:est[x]+=1
  elif used<k:est[x]=1;err[x]=0;used+=1
  else:
   j=min((j for j in range(32)if est[j]is not None),key=lambda j:(est[j],j));v=est[j];est[j]=err[j]=None;est[x]=v+1;err[x]=v
  if mg[x]:mg[x]+=1
  elif sum(v>0 for v in mg)<k:mg[x]=1
  else:mg=[max(0,v-1)for v in mg];dec+=1
 bound=0 if used<k else min(v for v in est if v is not None);heavy=[i for i in range(32)if f[i]*k>len(seq)]
 rows=[dict(x=x,truth=f[x],ss=est[x],error=err[x],mg=mg[x])for x in range(32)]
 assert sum(v or 0 for v in est)==len(seq) and sum(mg)+(k+1)*dec==len(seq)
 assert all((f[x]<=bound if est[x]is None else est[x]-err[x]<=f[x]<=est[x])and mg[x]<=f[x]<=mg[x]+dec for x in range(32))
 return dict(rows=rows,absentBound=bound,decrements=dec,heavy=len(heavy),ssHeavy=sum(est[i]is not None for i in heavy),mgHeavy=sum(mg[i]>0 for i in heavy),ssRetained=used,mgRetained=sum(v>0 for v in mg),ssError=sum(est[i]-f[i]for i in range(32)if est[i]is not None),mgError=len(seq)-sum(mg))
if __name__=='__main__':
 from pathlib import Path
 q=Path('evidence/experiment.json');rs=json.load(open(q))if q.exists()else json.loads(gzip.open(q.with_suffix('.json.gz'),'rb').read());assert len(rs)==144
 for r in rs:assert all(r[k]==v for k,v in ref(r['seq'],r['k']).items())
 rng=random.Random(685);cases=[[[],1],[[0,0,0,1],1],[list(range(32)),32]]+[[[rng.randrange(32)for _ in range(rng.randrange(501))],rng.randrange(1,33)]for _ in range(98)]
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(...v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for a,r in zip(cases,out):assert ref(*a)==r
 print('PASS 144 archived +101 fresh streams independent dense slot replacement and decrement, mass identities, error intervals and heavy-hitter counts')
