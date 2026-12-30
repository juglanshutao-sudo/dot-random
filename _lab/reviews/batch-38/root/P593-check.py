from pathlib import Path
import sys,json,subprocess,math,os,hashlib
import mpmath as mp
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p593-endpoint-singular-quadrature'
mp.mp.dps=50
def check(d):
 mode,a,k,n=d['mode'],mp.mpf(str(d['a'])),d['p'],d['N']
 # Powers via finite Hurwitz-zeta sums; differentiated power sum gives logarithm.
 def S(s):return (mp.zeta(-s,mp.mpf('.5'))-mp.zeta(-s,n+mp.mpf('.5')))/mp.power(n,s+1)
 def L(s):
  # Finite log power sum, stable independently via high precision direct fsum
  return mp.fsum((mp.mpf(2*i+1)/(2*n))**s*mp.log(mp.mpf(2*i+1)/(2*n)) for i in range(n))/n
 if mode=='sqrt':
  direct=S(mp.mpf('-.5'))+a*S(mp.mpf('.5'));trans=k*(S(mp.mpf(k)/2-1)+a*S(mp.mpf(3*k)/2-1));ex=2+2*a/3
 else:
  direct=L(0)+a*L(1);trans=k*k*(L(k-1)+a*L(2*k-1));ex=-1-a/4
 vals=[float(direct),float(trans),float(ex)];ref=[d['dir'],d['tr'],d['exact']]
 for x,y in zip(vals,ref):assert abs(x-y)<3e-12,(d,x,y)
 return max(abs(x-y) for x,y in zip(vals,ref))
data=json.loads((p/'evidence/experiment.json').read_text());cases=[[m,a,k,n] for m in ['sqrt','log'] for a in [.127,2.73] for k in [2,4] for n in [16,256]]
out=json.loads(subprocess.check_output(['node','-e',"const m=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>m.calc(...c))))"],cwd=p,input=json.dumps(cases),text=True))
mx=max(check(d) for d in data+out)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];t.on('pageerror',lambda e:err.append(str(e)));t.goto((p/'index.html').as_uri());t.locator('#mode').select_option('log');t.locator('#a').fill('2');assert '等待' in t.locator('#status').inner_text();t.locator('#solve').click();assert math.isclose(float(t.locator('#metrics b').first.inner_text()),-1.5);t.locator('#a').fill('4');t.locator('#solve').click();assert '超范围' in t.locator('#status').inner_text();assert not err and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(data),'archived +',len(out),'new over mp50 zeta/power and direct log references, max absolute',mx,'dual offline PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
