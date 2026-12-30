from pathlib import Path
import json,gzip,statistics,math
p=Path(__file__).parent;f=p/'evidence/raw.json';rows=json.loads(f.read_text() if f.exists() else gzip.decompress((p/'evidence/raw.json.gz').read_bytes()))
for r in rows:
 clean=r['clean'];noisy=r['noisy'];assert len(r['mask'])==len(set(r['mask']));assert all(noisy[i] in (0,255) if i in r['mask'] else noisy[i]==v for i,v in enumerate(clean))
 # independent neighborhood coordinate comprehension + stdlib statistics
 med=[];mean=[]
 for i in range(256):
  y,x=divmod(i,16);v=[noisy[min(15,max(0,y+j))*16+min(15,max(0,x+k))] for j in [-1,0,1] for k in [-1,0,1]]
  med.append(statistics.median(v));mean.append(statistics.mean(v))
 assert med==r['median'];assert all(abs(x-y)<1e-12 for x,y in zip(mean,r['mean']))
 edges=[(i,j) for i in range(256) for j in [i+1,i+16] if j<256 and (j==i+16 or j//16==i//16) and abs(clean[j]-clean[i])>=40]
 for k in ['median','mean','noisy']:
  v=r[k];M=r['metrics'][k];assert M['edgePairs']==len(edges);assert abs(statistics.mean((a-b)**2 for a,b in zip(v,clean))-M['mse'])<1e-10
  if edges:assert abs(statistics.mean((v[j]-v[i]-clean[j]+clean[i])**2 for i,j in edges)-M['edgeMSE'])<1e-10
  else:assert M['edgeMSE'] is None
print('PASS independent Python median/mean, 48×256 pixels and gradient metrics')
