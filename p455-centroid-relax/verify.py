import json,numpy as np
r=json.load(open('evidence/raw.json'));xy=np.array([(x+.5,y+.5) for y in range(48) for x in range(48)])
for row in r:
 k=row['k'];old=None
 for s in row['steps']:
  c=np.array(s['centers']);d=((xy[:,None,:]-c[None,:,:])**2).sum(axis=2);labels=(d<=d.min(axis=1)[:,None]+1e-10).argmax(axis=1);cts=np.bincount(labels,minlength=k)
  assert c.shape==(k,2) and np.all(c>=.5) and np.all(c<=47.5)
  np.testing.assert_array_equal(cts,s['counts'])
  assert abs(np.sqrt(np.var(cts))/np.mean(cts)-s['cv'])<1e-12
  assert abs(d[np.arange(len(xy)),labels].mean()/48**2-s['mse'])<1e-12
  if old is not None:np.testing.assert_allclose(c,old,atol=2e-12,rtol=0)
  old=np.array([xy[labels==i].mean(axis=0) if cts[i] else c[i] for i in range(k)])
 for a,b in zip(row['steps'],row['steps'][1:]):assert b['mse']<=a['mse']+1e-12
for metric in ['mse','cv']:
 d=[x['steps'][-1][metric]-x['steps'][0][metric] for x in r]
 print(metric,'decreased/equal/increased',sum(x< -1e-12 for x in d),sum(abs(x)<=1e-12 for x in d),sum(x>1e-12 for x in d),'mean initial',np.mean([x['steps'][0][metric] for x in r]),'final',np.mean([x['steps'][-1][metric] for x in r]))
cvup=sum(b['cv']>a['cv']+1e-12 for x in r for a,b in zip(x['steps'],x['steps'][1:]));print('CV individual step increases',cvup);print('PASS 216 states, independent NumPy vectorized nearest-center/raster area and centroid replay')
