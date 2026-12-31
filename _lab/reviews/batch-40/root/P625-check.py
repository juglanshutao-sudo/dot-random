from pathlib import Path
import sys,json,subprocess,os,hashlib,mpmath as mp,numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p625-steady-convection-diffusion'
mp.mp.dps=65;mx=0
def check(d):
 global mx
 Pe=mp.mpf(str(d['Pe']));N=d['N'];h=Pe/N
 def sol(r):return [mp.mpf(i)/N if r==1 else (r**i-1)/(r**N-1) for i in range(N+1)]
 # Characteristic roots 1 and r; p=2 degenerates to upstream-only recurrence with right discontinuity.
 c=([mp.mpf(0)]*N+[mp.mpf(1)]) if h==2 else sol((1+h/2)/(1-h/2))
 u=sol(1+h);e=[mp.mpf(i)/N if not Pe else mp.expm1(Pe*i/N)/mp.expm1(Pe) for i in range(N+1)]
 for key,z in [('ce',c),('up',u),('ex',e)]:
  v=np.array([float(x) for x in z]);a=np.array(d[key]);delta=np.max(np.abs(a-v));mx=max(mx,delta);assert delta<2e-10,(d['Pe'],N,key,delta)
  if key!='ex':assert np.isclose(np.max(np.abs(v-np.array([float(x) for x in e]))),d['errC' if key=='ce' else 'errU'],atol=2e-10)
data=json.loads((p/'evidence/experiment.json').read_text())
cases=[[Pe,n] for Pe in [0,.001,3.7,16,16.001,31.9999,32,62.5,99.999] for n in [8,16,32,64,128,256]]
out=json.loads(subprocess.check_output(['node','-e',"const m=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>m.calc(...c))))"],cwd=p,input=json.dumps(cases),text=True))
for d in data+out:check(d)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];t.on('pageerror',lambda e:err.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#Pe').fill('40');t.locator('#N').select_option('8');assert '等待' in t.locator('#status').inner_text();t.locator('#solve').click();assert '是' in t.locator('#metrics').inner_text();t.locator('#Pe').fill('0');t.locator('#solve').click();assert '否' in t.locator('#metrics').inner_text();t.locator('#Pe').fill('101');t.locator('#solve').click();assert '超范围' in t.locator('#status').inner_text();assert not err and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archive +',len(out),'fresh high precision characteristic roots incl grid Pe=2, maximum node difference',mx,'dual offline PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
