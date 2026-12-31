import numpy as np,gzip,json
from scipy.ndimage import convolve
cs=json.loads(gzip.open('evidence/raw.json.gz').read());k=np.array([1,4,6,4,1]);g=np.outer(k,k)/256;lap=np.array([[0,1,0],[1,0,1],[0,1,0]])/4
worst=0;loss=0;better=0
for d in cs:
 n=d['n'];a=np.array(d['input']).reshape(n,n);ideal=np.array(d['ideal'],dtype=float).reshape(n,n)
 clean=convolve(ideal,g,mode='nearest');assert np.max(np.abs(clean-np.array(d['clean']).reshape(n,n)))<1e-10
 for j,(name,k) in enumerate([('u',g),('l',lap)]):
  v=a+d['gain']*(a-convolve(a,k,mode='nearest'));err=np.max(np.abs(v-np.array(d[name]).reshape(n,n)));worst=max(worst,err);assert err<1e-10
  m=d['metrics'][j+1];mask=abs(clean-ideal)<1e-9
  assert abs(m['mse']-np.mean((v-ideal)**2))<1e-8
  assert abs(m['rms']-np.sqrt(np.mean((v[mask]-ideal[mask])**2)))<1e-8
  assert m['clip']==int(np.sum((v<0)|(v>255)))
  if m['mse']>d['metrics'][0]['mse']+1e-8:loss+=1
  if m['mse']<d['metrics'][0]['mse']-1e-8:better+=1
print(len(cs),'cases, max abs error',worst,'sharpen worsens MSE',loss,'improves',better)
