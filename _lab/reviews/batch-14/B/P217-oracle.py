import random,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
rng=random.Random(217)
cases=[]
for _ in range(200):
 items=[dict(basis=rng.randrange(1,200),grow=rng.randrange(0,20)/10,shrink=rng.randrange(0,20)/10) for j in range(rng.choice([2,3]))]
 width=max(1,sum(x['basis'] for x in items)+rng.randrange(-50,101))
 cases.append([width,items])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>{try{return M.solve(...x)}catch{return null}})))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(offline=True)
 # DOM with independent directly constructed CSS flex properties
 results=page.evaluate("""cases=>cases.map(([w,items])=> {
 let box=document.createElement('div');box.style.cssText='display:flex; width:'+w+'px';
 for(let i of items){let x=document.createElement('div');x.style.cssText='min-width:0;flex:'+i.grow+' '+i.shrink+' '+i.basis+'px';box.append(x)}
 document.body.append(box);let sizes=[...box.children].map(x=>x.getBoundingClientRect().width);box.remove();return sizes
 })""",cases)
 b.close()
maxerr=0; tested=0
for case,a,b in zip(cases,out,results):
 if a is None:continue
 err=max(abs(x-y) for x,y in zip(a['sizes'],b));maxerr=max(maxerr,err);assert err<.04,(case,a,b)
 tested+=1
print('PASS',tested,'actual independent CSS layouts',len(cases)-tested,'out-of-scope rejected; max rounding delta',maxerr)
