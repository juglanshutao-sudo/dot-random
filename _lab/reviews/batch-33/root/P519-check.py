from pathlib import Path
import gzip,json,hashlib,os,sys,math
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]);sha=hashlib.sha256((r/'index.html').read_bytes()).hexdigest()
data=json.loads(gzip.decompress((r/'evidence/raw.json.gz').read_bytes()))
def seq(a,x,n):
 v=[x]
 for i in range(n):x=(a*x)*(1-x);v.append(x)
 return v
for z in data:
 a,x,d=z['r'],z['x0'],z['d'];s=seq(a,x,768);t=seq(a,x+d,768)
 assert s==z['x'] and t==z['y']
 v=[abs(a*(1-2*u)) for u in s[256:768]];zeros=v.count(0);lam=None if zeros else math.fsum(math.log(u) for u in v)/512
 assert zeros==z['zeros'] and (lam==z['lyap'] if lam is None else abs(lam-z['lyap'])<1e-12)
 dif=[abs(u-v) for u,v in zip(s,t)];assert next((i for i,u in enumerate(dif) if u>=.01),None)==z['first']
 period=next((p for p in range(1,33) if max(abs(s[i]-s[i-p]) for i in range(641,769))<=1e-8),None);assert period==z['period'];assert abs(math.fsum(dif[-128:])/128-z['tailDiff'])<1e-14
 if a==2.8:
  assert abs(s[-1]-(1-1/a))<1e-13 and abs(lam-math.log(abs(2-a)))<1e-12
 if a==3.2:
  assert abs(lam-math.log(abs(4+2*a-a*a))/2)<1e-10
print('SHA',sha,len(data),'full binary64 trajectories, independent fsum Lyapunov/period, fixed/2-cycle analytic checks PASS')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for width in [1440,320]:
  q=b.new_page(viewport={'width':width,'height':850},offline=True);errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.goto((r/'index.html').as_uri())
  for a,x in [(2.67,.21),(3.22,.39),(3.95,.31)]:
   q.locator('#r').fill(str(a));q.locator('#x').fill(str(x));assert q.locator('#grid svg').count()==0
   q.locator('#run').click();s=seq(a,x,768);v=[abs(a*(1-2*u)) for u in s[256:768]];lam=math.fsum(math.log(u) for u in v)/512;txt=q.locator('#metrics').inner_text()
   assert f'{lam:.6f}' in txt,(a,x,txt,lam)
   assert q.locator('#grid svg').count()==2 and q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.close();print(width,'real offline custom parameter trajectories and live Lyapunov PASS')
 b.close()
