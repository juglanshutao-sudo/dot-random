from pathlib import Path
import json,hashlib,os,sys,subprocess,math,random
from playwright.sync_api import sync_playwright
r=Path(sys.argv[1]);sha=hashlib.sha256((r/'index.html').read_bytes()).hexdigest();rng=random.Random(932)
cases=[]
for _ in range(225):
 ig=rng.randint(1,1000);rg=rng.randint(10,1000);g=ig/1e6;v0=g*rg;I=g+(0.1-g)*rng.random();V=v0+(5-v0)*rng.random();pct=rng.randint(0,100)
 cases.append([ig,rg,I*1000,V,pct])
cases.extend([[1,10,.001,.00001,100],[1000,1000,1,1,0],[100,500,10,2,25]])
src="const m=require(process.argv[1]);const x=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(x.map(z=>m.solve(...z))))"
out=json.loads(subprocess.check_output(['node','-e',src,str(r/'model.js')],input=json.dumps(cases),text=True))
for args,z in zip(cases,out):
 ig,rg,I,V,pct=args;g=ig/1e6;I/=1000;p=pct/100
 # independently reconstruct using resistor conductance ratio and voltage divider
 ra=rg if z['Rsh'] is None else 1/(1/rg+1/z['Rsh']);rv=rg+z['Rs']
 assert math.isclose(ra,z['Ra'],rel_tol=1e-11) and math.isclose(rv,z['Rv'],rel_tol=1e-11)
 assert abs(I*p*ra/rg-g*p)<1e-12 and abs(V*p/rv-g*p)<1e-12
 assert abs(z['ia']-z['headA']-z['sh'])<1e-12 and abs(z['va']-z['dropHead']-z['dropSeries'])<1e-12
print('sha',sha,len(cases),'independent conductance/voltage divider and KCL/KVL cases PASS')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':820},offline=True);err=[];q.on('pageerror',lambda e:err.append(str(e)));q.goto((r/'index.html').as_uri())
  for args in [cases[-1],cases[-2]]:
   for k,v in zip(['ig','rg','Ia','V','pct'],args):q.locator('#'+k).fill(str(v))
   assert q.locator('#metrics b').count()==0;q.locator('#solve').click()
   assert q.locator('#metrics b').count()==4 and q.locator('#rows tr').count()==6
   if args==cases[-1]:
    a=q.locator('#metrics b');assert abs(float(a.nth(0).inner_text())-(.05/.0099))<.0001;assert float(a.nth(2).inner_text())==19500
   else:assert '不需分流' in q.locator('#metrics b').nth(0).inner_text()
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  q.close();print(w,'real offline custom and bare-range controls PASS')
 b.close()
