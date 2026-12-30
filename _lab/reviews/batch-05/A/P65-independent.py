import sys,subprocess,json,math,itertools,csv
import numpy as np
from scipy.signal import lfilter
from pathlib import Path
p=Path(sys.argv[1]); cases=[dict(N=N,seed=seed,sigma=sigma,freq=f) for N,seed,sigma,f in itertools.product([1,2,11,51,101],[0,123,4294967295],[0,.75,3],[.2,2.3,20])]
arc=list(csv.DictReader((p/'evidence/paired.csv').open()))
assert len(arc)==144 and len({(r['seed'],r['N'],r['freq']) for r in arc})==144
cases.extend(dict(seed=int(r['seed']),N=int(r['N']),sigma=.6,freq=float(r['freq'])) for r in arc)
# Node product data only, independent NumPy reference beneath.
script="const M=require(process.argv[1]);let p=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(p.map(x=>M.run(x))))"
raw=json.loads(subprocess.check_output(['node','-e',script,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
t=np.arange(1200);step=(t>=200).astype(float);worst=0
def close(a,b,atol=1e-9):
 global worst
 a=np.asarray(a);b=np.asarray(b)
 d=np.max(abs(a-b));worst=max(worst,float(d)); assert np.allclose(a,b,atol=atol,rtol=1e-9),(a,b,d)
def filter(x,N):
 alpha=2/(N+1)
 return np.convolve(x,np.ones(N),mode='full')[:len(x)]/np.minimum(t+1,N),lfilter([alpha],[1,alpha-1],x,zi=[(1-alpha)*x[0]])[0]
def rms(x,y,start):return np.sqrt(np.mean((x[start:]-y[start:])**2))
for params,data in zip(cases,raw):
 N,seed,sig,f=(params[k] for k in ['N','seed','sigma','freq'])
 s=seed;u=[]
 for _ in range(2400):
  s=(1664525*s+1013904223)%2**32;u.append((s+.5)/2**32)
 u=np.array(u);noise=sig*np.sqrt(-2*np.log(u[::2]))*np.cos(2*np.pi*u[1::2]);sw=np.sin(2*np.pi*f*t/100)
 close(data['noiseSample'],noise)
 flat=filter(noise,N);clean=filter(step,N);noisy=filter(step+noise,N);wave=filter(sw,N);sinnoisy=filter(sw+noise,N)
 for j,key in enumerate(['sma','ema']):
  for label,arr in [('flat',flat),('noisy',noisy),('wave',wave),('sinNoisy',sinnoisy)]:close(data[label][key],arr[j])
  for threshold in [.5,.9]:
   assert data['step'][key]['t'+str(int(threshold*100))]==int(np.flatnonzero(clean[j][200:]>=threshold-1e-12)[0])
  close(data['noise'][key],rms(flat[j],np.zeros_like(step),500))
  close(data['stepRMSE'][key],rms(noisy[j],step,100))
  design=np.column_stack([sw,np.cos(2*np.pi*f*t/100)])[500:]
  coef=np.linalg.lstsq(design,wave[j][500:],rcond=None)[0]; gain=np.hypot(*coef)
  close(data['sine'][key]['gain'],gain)
  # Nulls in boxcar response have undefined phase; finite residual can be implementation sensitive.
  if gain>1e-7:close(data['sine'][key]['phase'],np.rad2deg(np.arctan2(coef[1],coef[0])),1e-6)
  close(data['sine']['noisy'+key.upper()],rms(sinnoisy[j],sw,500))
 close(data['noise']['raw'],rms(noise,np.zeros_like(step),500))
for a,d in zip(arc,raw[-144:]):
 for k,m in [('noise_sma',d['noise']['sma']),('noise_ema',d['noise']['ema']),('step_sma',d['stepRMSE']['sma']),('step_ema',d['stepRMSE']['ema']),('sine_sma',d['sine']['noisySMA']),('sine_ema',d['sine']['noisyEMA']),('t90_sma',d['step']['sma']['t90']),('t90_ema',d['step']['ema']['t90']),('gain_sma',d['sine']['sma']['gain']),('gain_ema',d['sine']['ema']['gain'])]:close(float(a[k]),m)
for m in ['noise','step','sine']:
 a=np.array([float(r[m+'_sma']) for r in arc]);b=np.array([float(r[m+'_ema']) for r in arc]);print(m,'SMA/EMA/ties',sum(a<b),sum(a>b),sum(a==b),'means',a.mean(),b.mean())
print(f'{len(cases)} independent trajectories, max checked absolute error {worst:.3g}; compare RMS/phase except null')
