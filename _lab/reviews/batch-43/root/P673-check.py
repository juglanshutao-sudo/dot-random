from pathlib import Path
import os,sys,json,hashlib,math,random,subprocess,mpmath as mp
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p673-gravity-wave-depth-limits'
mp.mp.dps=65
def exact(x):
 t=mp.mpf(str(x));z=mp.sqrt(t*mp.tanh(t))
 # Independent complex-step derivative, not the closed-form group velocity.
 h=mp.mpf('1e-30');cg=mp.im(mp.sqrt((t+1j*h)*mp.tanh(t+1j*h)))/h;cp=z/t;dp=1/mp.sqrt(t)
 return dict(w=float(z),cp=float(cp),cg=float(cg),sh=1.,deep=float(dp),shP=float(abs(1-cp)/cp),shG=float(abs(1-cg)/cg),dpP=float(abs(dp-cp)/cp),dpG=float(abs(dp/2-cg)/cg))
def verify(r):
 z=exact(r['x']);d=max(abs(r[k]-v) for k,v in z.items());assert d<2e-13,(r,d);assert 0<r['cg']<=r['cp'] and r['cg']>=.5*r['cp'];return d
data=json.loads((p/'evidence/experiment.json').read_text());maxd=max(verify(r) for r in data)
rng=random.Random(673);xs=[.01,20]+[.01*2000**rng.random() for _ in range(100)]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.calc(x))))"],cwd=p,input=json.dumps(xs),text=True));maxd=max(maxd,max(verify(r) for r in out))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();errs=[];t.on('pageerror',lambda e:errs.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#x').fill('8');t.locator('#tol').fill('2');assert not t.locator('#rows tr').count();t.locator('#solve').click();z=exact(8);assert abs(float(t.locator('#metrics b').nth(2).inner_text())-z['cg'])<5e-6
  assert f"浅水 {sum(max(exact(r['x'])['shP'],exact(r['x'])['shG'])<=.02 for r in data)}/81" in t.locator('#summary').inner_text()
  t.locator('#x').fill('21');t.locator('#solve').click();assert not t.locator('#metrics b').count() and not errs and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archived +',len(out),'fresh 65dps complex-step dispersion derivative max',maxd,'actual dual width criterion/stale/invalid PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
