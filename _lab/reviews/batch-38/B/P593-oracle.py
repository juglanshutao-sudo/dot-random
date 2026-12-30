import json,math
import numpy as np
def calc(mode,a,p,N):
 # vectorized extended precision direct midpoint rule independently of author's compensation loop
 t=(np.arange(N,dtype=np.longdouble)+np.longdouble('.5'))/N
 x=t**p
 if mode=='sqrt':
  exact=2+2*a/3;d=(1+a*t)/np.sqrt(t);v=p*t**(np.longdouble(p)/2-1)*(1+a*x)
 else:
  exact=-1-a/4;d=(1+a*t)*np.log(t);v=p*t**(p-1)*(1+a*x)*np.log(x)
 return float(exact),float(d.mean()),float(v.mean())
if __name__=='__main__':
 r=json.load(open('evidence/experiment.json'))
 for q in r:
  E,D,T=calc(*(q[k]for k in ['mode','a','p','N']))
  assert np.allclose([E,D,T],[q['exact'],q['dir'],q['tr']],rtol=3e-14,atol=3e-15)
  assert abs(q['errD']-abs(D-E))<5e-14 and abs(q['errT']-abs(T-E))<5e-14
  if q['mode']=='sqrt' and q['p']==2 and q['a']==0:assert T==2
 print('PASS',len(r),'archived endpoint midpoint sums via extended-precision vectorized evaluation, analytic exact values/errors')
