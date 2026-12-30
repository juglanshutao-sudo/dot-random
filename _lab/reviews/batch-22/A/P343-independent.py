import json,sys,gzip,hashlib,math,csv,subprocess
from pathlib import Path
import numpy as np
from scipy.ndimage import median_filter,uniform_filter
p=Path(sys.argv[1]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];rows=json.loads(raw)
def check(r):
 y,x=np.indices((16,16));kind=r['kind'];clean=np.full((16,16),128) if kind=='flat' else np.where(x<8,35,220) if kind=='step' else np.where((x==7)|(y==8),235,45) if kind=='line' else 30+6*(x+y)
 assert clean.flatten().tolist()==r['clean'];s=r['seed'];mask=[];noisy=clean.flatten().tolist()
 for i in range(256):
  s=(s*1664525+1013904223)%2**32;u=s/2**32;s=(s*1664525+1013904223)%2**32;v=s/2**32
  if u<r['rate']:mask.append(i);noisy[i]=0 if v<.5 else 255
 assert mask==r['mask'] and noisy==r['noisy']
 noisy=np.array(noisy).reshape(16,16)
 med=median_filter(noisy,size=3,mode='nearest')
 # exact integer window sum via separable nearest edge pad and sliding windows
 n=np.pad(noisy,1,mode='edge');mean=np.lib.stride_tricks.sliding_window_view(n,(3,3)).sum(axis=(2,3))/9
 assert np.array_equal(med.flatten(),r['median']) and np.array_equal(mean.flatten(),r['mean'])
 for k,a in [('noisy',noisy),('median',med),('mean',mean)]:
  m=r['metrics'][k];mse=np.mean((a-clean)**2)
  assert abs(mse-m['mse'])<1e-9
  errors=[]
  for axis in [0,1]:
   true=np.diff(clean,axis=axis);est=np.diff(a,axis=axis);errors.extend(((est-true)[abs(true)>=40]**2).flatten())
  assert m['edgePairs']==len(errors)
  assert (m['edgeMSE'] is None) if not errors else abs(np.mean(errors)-m['edgeMSE'])<1e-9
for r in rows:check(r)
assert len(rows)==48
for a,r in zip(csv.DictReader((p/'evidence/experiment.csv').open()),rows):
 assert a['kind']==r['kind'] and float(a['rate'])==r['rate'] and int(a['seed'])==r['seed'] and int(a['noiseCount'])==len(r['mask'])
 for k in ['noisy','median','mean']:assert abs(float(a[k+'MSE'])-r['metrics'][k]['mse'])<5.1e-10
 assert int(a['edgePairs'])==r['metrics']['median']['edgePairs']
 for k in ['median','mean']:
  v=r['metrics'][k]['edgeMSE'];assert a[k+'EdgeMSE']=='' if v is None else abs(float(a[k+'EdgeMSE'])-v)<5.1e-10
extra=[[0]*256,[255]*256,[i%256 for i in range(256)],[0,255]*128,[255 if i in [0,15,240,255] else 0 for i in range(256)]]
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(x=>M.filter(x))))",json.dumps(extra)],cwd=p))
for flat,r in zip(extra,data):
 x=np.array(flat).reshape(16,16);assert np.array_equal(median_filter(x,size=3,mode='nearest').ravel(),r['median'])
 mean=np.lib.stride_tricks.sliding_window_view(np.pad(x,1,mode='edge'),(3,3)).sum(axis=(2,3))/9
 assert np.array_equal(mean.ravel(),r['mean'])
print(len(rows),'raw +',len(extra),'extra,',len(rows)*256*4,'raw pixel values all exact; median lower',sum(r['metrics']['median']['mse']<r['metrics']['mean']['mse']-1e-10 for r in rows),'higher',sum(r['metrics']['median']['mse']>r['metrics']['mean']['mse']+1e-10 for r in rows),'PASS')
