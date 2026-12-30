from pathlib import Path
import json,gzip,hashlib,math,os
import numpy as np
from playwright.sync_api import sync_playwright
p=next(Path(__file__).resolve().parents[4].glob('p337-*'))
raw_path=p/'evidence/experiment.json'
raw=raw_path.read_bytes() if raw_path.exists() else gzip.decompress((p/'evidence/experiment.json.gz').read_bytes())
if not raw_path.exists():assert hashlib.sha256(raw).hexdigest() in (p/'evidence/raw-sha256.txt').read_text()
data=json.loads(raw);assert len(data)==120
nd=0;max_d=0.;max_t=0.;max_step=0.
for z in data:
 H=z['h0'];N=z['N'];dt=1/N
 # normalize height u=h/H and time τ=t/T; du/dτ=-2sqrt(u).
 T=math.sqrt(2*H/9.81)/z['ratio'];assert abs(T-z['T'])<1e-8
 assert abs(z['dt']-T/N)<1e-8
 rows=z['rows'];errors=[];ev=None
 for i,row in enumerate(rows):
  nd+=1;u=row['h']/H;t=i*dt
  exact=max(1-t,0)**2;max_d=max(max_d,abs(row['exact']/H-exact));assert abs(row['exact']/H-exact)<1e-11
  errors.append(abs(row['h']-H*exact))
  if i+1<len(rows):
   v=math.sqrt(u)
   if z['m']=='Euler':
    nxt=u-2*dt*v
    if nxt<=0:ev=t+v/2;nxt=0
   else:
    tail=v
    if tail<=dt:ev=t+tail;nxt=0
    else:
     nxt=u-2*dt*math.sqrt(max(u-dt*v,0))
     if nxt<=0:ev=t+tail;nxt=0
   actual=rows[i+1]['h']/H;max_step=max(max_step,abs(nxt-actual));assert abs(nxt-actual)<2e-11,(z,i,nxt,actual)
 assert abs(max(errors)-z['maxError'])<1e-9
 assert ev is not None and z['event'] is not None
 max_t=max(max_t,abs(ev-z['event']/T));assert abs(ev-z['event']/T)<1e-9
 assert abs(z['relEvent']-(ev-1))<1e-9
print('120 traces',nd,'rows; normalized independent recurrence max difference',max_step,'analytic height difference',max_d,'event normalized difference',max_t)
pairs=[]
for i in range(0,len(data),2):
 a,b=data[i:i+2];assert a['m']=='Euler' and b['m']=='Midpoint';pairs.append((abs(a['relEvent']),abs(b['relEvent']),a['maxError'],b['maxError']))
print('midpoint better event',sum(b<a for a,b,c,d in pairs),'height error',sum(d<c for a,b,c,d in pairs),'total',len(pairs))
if (p/'index.html').exists():
 with sync_playwright() as w:
  b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
  for width in [320,1440]:
   q=b.new_page(offline=True,viewport={'width':width,'height':850});err=[];remote=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None);q.goto((p/'index.html').as_uri());print(width,q.locator('input').evaluate_all('(els)=>els.map(e=>[e.id,e.value])'),q.locator('button').all_text_contents());q.locator('#h').fill('.01');q.locator('#ratio').fill('.05');q.locator('#N').fill('5000');assert q.locator('#table tr').count()==0;q.locator('#solve').click();assert q.locator('#table tr').count()==2 and '均已捕获' in q.locator('#status').inner_text();q.locator('#N').fill('');q.locator('#solve').click();assert q.locator('#table tr').count()==0;assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and not err and not remote;q.close()
  b.close()
 print('SHA',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
