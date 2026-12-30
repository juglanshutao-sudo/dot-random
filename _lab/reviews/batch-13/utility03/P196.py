from pathlib import Path
import os,math,json,subprocess,hashlib
from decimal import Decimal,getcontext
from playwright.sync_api import sync_playwright
getcontext().prec=70
p=(Path(__file__).resolve().parents[4]/'p196-heat-exchanger')
sha='d0c59a4bd85930d320bbfb01c65d73270edc7af4f7100774a1bf195b269d170b'
assert hashlib.sha256((p/'index.html').read_bytes()).hexdigest()==sha
assert json.loads((p/'project.json').read_text())['version']=='0.1.0'
def oracle(case):
 mode,th,tc,ch,cc,ua=case
 th,tc,ch,cc,ua=map(lambda x:Decimal(str(x)),[th,tc,ch,cc,ua])
 # Integrate heat transfer and energy conservation in conductance coordinate.
 # parallel: inlet delta decays by exp(-UA*(1/Ch+1/Cc)).
 # counter: local difference delta at hot inlet is Th_in - Tc_out = inlet_delta - Q/Cc;
 # its derivative is (1/Cc - 1/Ch)*delta; integrate to K, Q=K*(inlet_delta-Q/Cc).
 delta=th-tc
 if mode=='parallel':
  k=1/ch+1/cc
  q=delta*(1-(-ua*k).exp())/k
  eps=(1-(-ua*k).exp())/(k*min(ch,cc))
 else:
  k=1/cc-1/ch
  integral=ua if k==0 else ((ua*k).exp()-1)/k
  q=delta*integral/(1+integral/cc)
  eps=integral/(1+integral/cc)/min(ch,cc)
 return dict(Q=float(q),hot=float(th-q/ch),cold=float(tc+q/cc),epsilon=float(eps),ntu=float(ua/min(ch,cc)),cr=float(min(ch,cc)/max(ch,cc)))
cases=[(mode,th,tc,ch,cc,ua) for mode in ['parallel','counter'] for th,tc in [(80,20),(0,0),(500,-100)] for ch,cc in [(1,1),(2,1),(1,2),(.01,1000),(1000,.01),(2,2.0000000001)] for ua in [0,.000001,3,1000]]
js="const M=require("+json.dumps(str(p/'model.js'))+");let cases=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(cases.map(c=>M.solve(...c))));"
got=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for case,r in zip(cases,got):
 o=oracle(case)
 for key,v in o.items():assert math.isclose(r[key],v,rel_tol=2e-10,abs_tol=1e-9),(case,key,r[key],v)
 assert 0<=r['epsilon']<=1+1e-12
 assert math.isclose(r['hotQ'],r['Q'],rel_tol=1e-7,abs_tol=1e-8) and math.isclose(r['coldQ'],r['Q'],rel_tol=1e-7,abs_tol=1e-8)
 assert case[2]-1e-8<=r['hot']<=case[1]+1e-8 and case[2]-1e-8<=r['cold']<=case[1]+1e-8
 if case[0]=='parallel':assert r['hot']>=r['cold']-1e-9
print('PASS',len(cases),'independent 70-digit Decimal ODE/energy balance cases')
with sync_playwright() as play:
 b=play.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];req=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:req.append(r.url));page.goto((p/'index.html').as_uri())
  for case in [('parallel',70,15,2,7,4),('counter',70,15,2,7,4),('counter',70,15,2,2,4),('parallel',70,15,2,2,0),('counter',20,20,.01,1000,1000)]:
   mode,*params=case;o=oracle(case)
   page.locator('#mode').select_option(mode)
   for n,v in zip(['Th','Tc','Ch','Cc','UA'],params):page.locator('#'+n).fill(str(v))
   assert page.locator('#result tr').count()==0
   page.locator('#solve').click()
   vals=[float(v.inner_text()) for v in page.locator('#stats b').all()]
   for a,k in zip(vals,['ntu','cr','epsilon']):assert math.isclose(a,o[k],rel_tol=2e-6,abs_tol=1e-9),(case,k,a,o[k])
   actual=float(page.locator('#result tr').first.locator('td').nth(1).inner_text());assert math.isclose(actual,o['Q'],rel_tol=2e-6,abs_tol=1e-7)
  page.locator('#Ch').fill('0');page.locator('#solve').click();assert page.locator('#result tr').count()==0 and '热容流率' in page.locator('#status').inner_text()
  page.locator('#reset').click();assert page.locator('#curve polyline').count()==2
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith(('file:','blob:','data:')) for x in req)
  page.screenshot(path=str(Path(__file__).parent/f'P196-{width}.png'),full_page=True);page.close();print(width,'PASS independent ODE UI, reset/invalid/stale, offline')
 b.close()
