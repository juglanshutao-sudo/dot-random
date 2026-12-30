import json,subprocess,random
from playwright.sync_api import sync_playwright
rng=random.Random(313);cases=[[a,b] for a in [-80,-20,-1,0,1,20,80] for b in [-80,-20,-1,0,1,20,80]]
cases += [[rng.randrange(-80,81),rng.randrange(-80,81)] for i in range(100)]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.calc(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);q=b.new_page(offline=True)
 rt=q.evaluate("""cases=>cases.map(([a,b])=>['collapse','directBfc','separate','border'].map(mode=>{
 let c=document.createElement('div');c.style.cssText='display:flow-root; padding:20px; border:1px solid;';let x=document.createElement('div'),y=document.createElement('div');x.style.cssText='height:100px;margin-bottom:'+a+'px';y.style.cssText='height:100px;margin-top:'+b+'px';
 if(mode==='directBfc')x.style.display=y.style.display='flow-root';
 if(mode==='separate'){for(let node of [x,y]){let z=document.createElement('div');z.style.display='flow-root';z.append(node);c.append(z)}}else{c.append(x);if(mode==='border'){let z=document.createElement('div');z.style.cssText='height:2px;box-sizing:border-box;border-top:2px solid';c.append(z)}c.append(y)}
 document.body.append(c);let d=y.getBoundingClientRect().top-x.getBoundingClientRect().bottom;c.remove();return d
 }))""",cases);b.close()
for a,r in zip(rt,out):assert a==[r[k] for k in ['collapse','directBfc','separate','border']]
print('PASS 149 independent signed margin combinations and 596 actual native DOM box distances exact')
