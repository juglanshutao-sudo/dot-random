from pathlib import Path
import sys,json,subprocess,numpy as np,os,hashlib
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p577-heat-implicit-modes'
err=0.;total=0
def chk(d):
 global err,total
 n,m,r=d['N'],d['m'],d['r'];L=np.diag(np.full(n,-2.))+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
 eig,V=np.linalg.eigh(L);u=np.sin(np.arange(1,n+1)*m*np.pi/(n+1));coef=V.T@u
 for s in d['data']:
  k=s['step'];eb=V@(coef*(1-r*eig)**(-k));ec=V@(coef*((1+r*eig/2)/(1-r*eig/2))**k);ee=V@(coef*np.exp(r*eig*k))
  for v,z in zip([eb,ec,ee],[s['be'],s['cn'],s['exact']]):err=max(err,np.max(np.abs(v-z)));assert np.max(np.abs(v-z))<2e-10
  total+=1
for d in json.loads((p/'evidence/experiment.json').read_text()):chk(d)
cases=[[n,m,r,k] for n in [15,31,63] for m in [1,n//2,n] for r in [.05,1.1,19.7] for k in [1,9,24]]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>M.calc(...c))))"],cwd=p,input=json.dumps(cases),text=True))
for d in out:chk(d)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);tab=c.new_page();errors=[];tab.on('pageerror',lambda e:errors.append(str(e)));tab.goto((p/'index.html').as_uri());tab.locator('#N').select_option('15');tab.locator('#m').fill('15');tab.locator('#r').fill('20');tab.locator('#steps').fill('3');assert '等待' in tab.locator('#status').inner_text();tab.locator('#solve').click();assert '是' in tab.locator('#metrics').inner_text();tab.locator('#m').fill('16');tab.locator('#solve').click();assert '超范围' in tab.locator('#status').inner_text();assert not errors;assert tab.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print('independent orthogonal spectral matrix, 20 recorded +',len(cases),'new;',total,'time-step states; max abs error',err,'dual viewport PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
