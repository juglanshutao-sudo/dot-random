from pathlib import Path
import numpy as np,json,csv,collections,math,subprocess,random
raw=json.loads(Path('evidence/experiment.json').read_text());R=raw['data'];assert len(R)==30
x=(np.arange(2048)+.5)/2048-.5
maxdelta=0;metrics=collections.defaultdict(collections.Counter);overs=[[],[]]
for v in R:
 d,n=v['d'],v['n'];k=np.arange(-n,n+1);coef=d*np.sinc(k*d)
 z=np.exp(2j*np.pi*x[:,None]*k[None,:]);s=(z@coef).real;f=(z@(coef*(1-abs(k)/(n+1)))).real
 dist=np.abs(x)-d/2;y=np.where(abs(dist)<1e-12,.5,np.where(dist<0,1.,0.));near=abs(dist)<=.05;far=~near
 assert [v['nearCount'],v['farCount']]==[int(near.sum()),int(far.sum())]
 vals=[]
 for j,a in enumerate([s,f]):
  r={'min':float(a.min()),'max':float(a.max()),'near':float(abs(a-y)[near].mean()),'far':float(abs(a-y)[far].mean()),'overshoot':max(0.,float(a.max()-1),float(-a.min()))}
  for key,b in r.items():
   delta=abs(v['rows'][j][key]-b);maxdelta=max(maxdelta,delta);assert delta<2e-12
  overs[j].append(r['overshoot']);vals.append(r)
 for key in ('near','far','overshoot'):
  z=vals[0][key]-vals[1][key];metrics[key]['ties' if abs(z)<=1e-12 else 'partialBetter' if z<0 else 'fejerBetter']+=1
 for probe,i in zip(v['probes'],range(0,2048,257)):
  assert abs(probe['x']-x[i])<1e-15 and probe['y']==y[i] and abs(probe['s']-s[i])<1e-12 and abs(probe['f']-f[i])<1e-12
 assert len(v['probes'])==len(range(0,2048,257))
 for a in [f]:assert a.min()>-2e-13 and a.max()<1+2e-13
for key,c in metrics.items():assert all(raw['summary'][key][k]==c[k]for k in ('ties','partialBetter','fejerBetter'))
assert raw['summary']['samples']==30 and abs(raw['summary']['maxPartial']-max(overs[0]))<1e-12 and abs(raw['summary']['maxFejer']-max(overs[1]))<1e-12
print('PASS 30 full 2048-point paired series via independent complex Fourier coefficients and vectorized Fejer weighting; extrema, near/far MAE, probes and summary counts; max delta',maxdelta)
print(dict(metrics))
