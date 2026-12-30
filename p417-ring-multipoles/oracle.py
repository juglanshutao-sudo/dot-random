import json,mpmath as mp
from pathlib import Path
mp.mp.dps=55
raw=json.loads((Path(__file__).resolve().parent/'evidence/experiment.json').read_text());refs={};err=mp.mpf(0);err_num=mp.mpf(0)
for z in raw:
 key=(z['r'],z['deg']);r,d=map(lambda x:mp.mpf(str(x)),key);q=d*mp.pi/180
 if key not in refs:refs[key]=mp.quad(lambda a:1/mp.sqrt(r*r+1-2*r*mp.sin(q)*mp.cos(a)),[0,mp.pi/2,mp.pi,3*mp.pi/2,2*mp.pi])/(2*mp.pi)
 ref=refs[key];err=max(err,abs(mp.mpf(str(z['ref']))/ref-1))
 N=z['N'];mid=sum(1/mp.sqrt(r*r+1-2*r*mp.sin(q)*mp.cos(2*mp.pi*(mp.mpf(i)+mp.mpf('.5'))/N)) for i in range(N))/N;err_num=max(err_num,abs(mp.mpf(str(z['numeric']))/mid-1))
print('55-digit independent adaptive integration:',len(refs),'geometries; reference relative max',err,'midpoint max',err_num)
assert err<mp.mpf('1e-12') and err_num<mp.mpf('1e-12')
