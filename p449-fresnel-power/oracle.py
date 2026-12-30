
import json,mpmath as mp
from pathlib import Path
mp.mp.dps=60
data=json.loads((Path(__file__).parent/'evidence/experiment.json').read_text())['data']
errors=[]
for d in data:
 n,m=mp.mpf(str(d['n1'])),mp.mpf(str(d['n2']))
 a=mp.mpf(str(d['t']))*mp.pi/180
 st=n*mp.sin(a)/m
 if n==m: rs=rp=0
 elif a==0: rs=rp=((n-m)/(n+m))**2
 elif st>=1: rs=rp=1
 else:
  b=mp.asin(st)
  # Angle form; no impedance implementation shared with JS.
  rs=(mp.sin(a-b)/mp.sin(a+b))**2
  rp=(mp.sin(a-b)*mp.cos(a+b)/(mp.sin(a+b)*mp.cos(a-b)))**2
 e=max(abs(mp.mpf(d['Rs'])-rs),abs(mp.mpf(d['Rp'])-rp),abs(mp.mpf(d['Ts'])-(1-rs)),abs(mp.mpf(d['Tp'])-(1-rp)))
 assert e<mp.mpf('1e-6') if d['state']=='临界' else e<mp.mpf('1e-11'),(d,e)
 errors.append((d['state'],e))
print('PASS',len(errors),'independent 60-digit angle-form reference power checks; maximum off-critical',mp.nstr(max(v for s,v in errors if s!='临界'),10),'critical',mp.nstr(max(v for s,v in errors if s=='临界'),10))
