from pathlib import Path
import json, math, numpy as np, hashlib, os
from scipy.integrate import solve_ivp
from playwright.sync_api import sync_playwright
p=next(Path(__file__).resolve().parents[4].glob('p321-*'))
data=json.loads((p/'evidence/experiment.json').read_text())
oracle=json.loads((p/'evidence/oracle.json').read_text())
assert len(data)==40
max_inv=0;max_step=0;max_ref=0;errs=[]
for c in range(4):
 d=next(x for x in data if x['case']==c)
 I=np.array(d['I']);w0=np.array(d['initial']);e0=np.dot(I,w0*w0)/2;l0=np.sum((I*w0)**2)
 def f(t,w):return np.cross(I*w,w)/I
 ref=solve_ivp(f,(0,10),w0,method='DOP853',rtol=2.3e-14,atol=1e-15)
 assert ref.success
 err=np.max(np.abs(ref.y[:,-1]-np.array([float(x) for x in oracle[c]['reference']])))
 max_ref=max(max_ref,err);assert err<1e-10
 for a in (x for x in data if x['case']==c):
  rows=a['rows'];h=10/a['N']
  assert len(rows)==a['N']+1 if a['status']=='complete' else len(rows)<=a['N']
  ep=[];lp=[]
  for i,row in enumerate(rows):
   w=np.array(row['w']);e=(np.dot(I,w*w)/2-e0)/e0;l=(np.sum((I*w)**2)-l0)/l0
   max_inv=max(max_inv,abs(e-row['de']),abs(l-row['dl']));assert np.isclose(row['t'],i*h,atol=1e-12)
   assert np.isclose(row['de'],e,rtol=1e-9,atol=1e-12) and np.isclose(row['dl'],l,rtol=1e-9,atol=1e-12)
   ep.append(abs(e));lp.append(abs(l))
   if i+1<len(rows):
    k1=f(0,w)
    if a['m']=='Euler':expect=w+h*k1
    else:
     k2=f(0,w+h*k1/2);k3=f(0,w+h*k2/2);k4=f(0,w+h*k3);expect=w+h*(k1+2*k2+2*k3+k4)/6
    actual=np.array(rows[i+1]['w']);dlt=np.max(abs(actual-expect)/(1+abs(expect)));max_step=max(max_step,dlt);assert dlt<1e-9
  assert np.isclose(a['maxE'],max(ep),rtol=1e-9,atol=1e-12) and np.isclose(a['maxL'],max(lp),rtol=1e-9,atol=1e-12)
  if a['status']=='complete':errs.append((c,a['m'],a['N'],float(np.max(np.abs(np.array(a['last'])-ref.y[:,-1])))))
print('40 traces, independently recomputed every Euler/RK4 step and invariants; max step relative discrepancy',max_step,'max invariant discrepancy',max_inv,'DOP853 vs Taylor endpoint',max_ref)
print('endpoint errors',errs)
if (p/'index.html').exists():
 with sync_playwright() as q:
  b=q.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
  for width in [320,1440]:
   page=b.new_page(viewport={'width':width,'height':850},offline=True);errors=[];requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('https:','http:')) else None);page.goto((p/'index.html').as_uri());assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');print(width,'buttons',page.locator('button').all_text_contents(),'inputs',page.locator('input').evaluate_all("(es)=>es.map(e=>({id:e.id,value:e.value,type:e.type}))"));page.locator('#axis').click(); assert '0.000' in page.locator('#table').inner_text() or page.locator('#table').count()==1; page.locator('#N').fill(''); assert not page.locator('#table').inner_text().strip(); page.locator('#solve').click(); assert '必填' in page.locator('#status').inner_text();page.locator('#N').fill('200');page.locator('#solve').click();assert 'complete' in page.locator('#table').inner_text();assert not errors and not requests;page.close()
  b.close()
 print('Entry SHA256',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
