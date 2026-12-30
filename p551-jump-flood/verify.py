import gzip,json,hashlib,numpy as np
from pathlib import Path
from scipy.ndimage import distance_transform_edt
raw=gzip.decompress(Path('evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/raw-sha256.txt').read_text().strip()
rs=json.loads(raw); maxima={0:[],1:[]}; mismatches={0:[],1:[]};nall=0
for r in rs:
 n=r['n'];m=np.array(r['mask']).reshape(n,n).astype(bool);e=distance_transform_edt(~m)-distance_transform_edt(m);assert np.allclose(e.ravel(),r['exact'],rtol=0,atol=1e-12)
 # independent explicit seed enumeration with NumPy tie to lowest row-major index
 z=np.arange(n*n);X=z%n;Y=z//n
 for t in [0,1]:
  pts=z[m.ravel()==t];target=z[m.ravel()!=t];dist=(X[target,None]-X[pts])**2+(Y[target,None]-Y[pts])**2
  assert np.array_equal(pts[np.argmin(dist,axis=1)],np.array(r['truth'])[target])
  labels=np.array(r['labels'])[target];assert np.all(m.ravel()[labels]==t)
  a=np.sqrt((X[target]-X[labels])**2+(Y[target]-Y[labels])**2)
  assert np.allclose(a,np.abs(np.array(r['approx'])[target]),rtol=0,atol=1e-12)
 err=abs(np.array(r['approx'])-e.ravel());assert abs(err.max()-r['max'])<1e-12 and (err>1e-12).sum()==r['mismatch']
 assert (np.array(r['labels'])!=np.array(r['truth'])).sum()==r['labelMismatch']
 maxima[r['extra']].append(err.max());mismatches[r['extra']].append(r['mismatch']);nall+=n*n
print('cases',len(rs),'pixels',nall)
for t in [0,1]:print('extra',t,'max error',max(maxima[t]),'total magnitude mismatches',sum(mismatches[t]))
print('largest cases',[(r['n'],r['seed'],r['type'],r['extra'],r['max'],r['mismatch'])for r in sorted(rs,key=lambda r:r['max'],reverse=True)[:5]])
