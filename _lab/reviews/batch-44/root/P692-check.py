from pathlib import Path
import os,sys,json,hashlib,random,subprocess,math
from decimal import Decimal as D,getcontext
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p692-ice-water-enthalpy-equilibrium'
rng=random.Random(692);cases=[[rng.uniform(.05,5),rng.uniform(.05,5),rng.uniform(-50,0),rng.uniform(0,95)] for _ in range(160)]+[[mi,mw,ti,tw] for mi in [.05,5] for mw in [.05,5] for ti in [-50,0] for tw in [0,95]]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>M.calc(...c))))"],cwd=p,input=json.dumps(cases),text=True))
getcontext().prec=45;states={}
for a,r in zip(cases,out):
 mi,mw,ti,tw=map(lambda x:D(str(x)),a);L=D(334);ci=D('2.1');cw=D('4.18');M=mi+mw
 # Independently allocate heat from liquid cooling to warming ice, then net melt/freeze budget.
 qhot=mw*cw*tw;qcold=-mi*ci*ti;net=qhot-qcold;dm=net/L
 if dm<=-mw: water=D(0);T=(net+mw*L)/(ci*M);state='全冰'
 elif dm>=mi:water=M;T=(net-mi*L)/(cw*M);state='全水'
 else:water=mw+dm;T=D(0);state='冰水共存'
 assert r['state']==state and abs(r['water']-float(water))<1e-10 and abs(r['ice']-float(M-water))<1e-10 and abs(r['T']-float(T))<1e-10
 states[state]=states.get(state,0)+1
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errs=[];t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#mi').fill('5');t.locator('#mw').fill('0.05');t.locator('#ti').fill('-50');t.locator('#tw').fill('0');assert not t.locator('#metrics b').count();t.locator('#solve').click();assert '全冰' in t.locator('#metrics').inner_text();t.locator('#tw').fill('100');t.locator('#solve').click();assert not t.locator('#metrics b').count();t.locator('#reset').click();assert t.locator('#metrics b').count()==4 and not errs and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'fresh high precision independent net heat allocation and latent state cases',states,'dual actual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
