import random,json,subprocess
from playwright.sync_api import sync_playwright
rng=random.Random(297);cases=[]
for _ in range(180):cases.append([rng.randrange(40,1201),rng.randrange(20,401),rng.randrange(0,81),rng.randrange(0,61)])
cases += [[40,400,80,0],[40,400,80,1],[1200,20,0,60],[1200,20,0,0]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.calc(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 q=b.new_page(offline=True)
 actual=q.evaluate("""cases=>cases.map(([w,m,g,k])=>['auto-fill','auto-fit'].map(mode=>{let e=document.createElement('div');e.style.cssText='display:grid;width:'+w+'px;gap:'+g+'px;grid-template-columns:repeat('+mode+',minmax('+m+'px,1fr))';for(let i=0;i<k;i++)e.append(document.createElement('div'));document.body.append(e);let cols=getComputedStyle(e).gridTemplateColumns.split(' ').map(parseFloat);e.remove();return cols}))""",cases)
 b.close()
 maxerr=0
 for r,pair in zip(out,actual):
  for key,a in zip(['fill','fit'],pair):
   exp=[r[key]['width'] if i<r[key]['active'] else 0 for i in range(r['n'])]
   assert len(a)==len(exp),(r,a)
   err=max(abs(x-y) for x,y in zip(exp,a));maxerr=max(maxerr,err);assert err<.04
print('PASS 184 independent actual native Grid fill/fit sets, max rounding px',maxerr)
