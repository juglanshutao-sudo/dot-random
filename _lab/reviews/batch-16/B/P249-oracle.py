import json,random,subprocess
from fractions import Fraction
from playwright.sync_api import sync_playwright
rng=random.Random(249);cases=[]
for _ in range(100):
 a=rng.randrange(240,3840);b=rng.randrange(a+1,3841);c=rng.randrange(1,513);d=rng.randrange(1,513);cases.append([a,c,b,d])
cases += [[240,1,241,512],[3839,512,3840,1],[240,512,3840,512]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(c=>{let r=M.solve(...c);return [r.css,[240,c[0],Math.round((c[0]+c[2])/2),c[2],3840].map(w=>r.at(w))]})))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 pg=b.new_page(offline=True)
 errs=[]
 for (a,c,z,d),(css,vals) in zip(cases,out):
  slope=Fraction(d-c,z-a)
  ws=[240,a,(a+z+1)//2,z,3840];exact=[float(max(min(c,d),min(max(c,d),Fraction(c)+slope*(w-a)))) for w in ws]
  assert max(abs(x-y) for x,y in zip(exact,vals))<1e-9
  result=pg.evaluate("""([css,ws])=>{let f=document.createElement('iframe');document.body.append(f);let x=f.contentDocument.createElement('p');f.contentDocument.body.append(x);x.style.fontSize=css;let values=ws.map(w=>{f.style.width=w+'px';void f.offsetWidth;return parseFloat(f.contentWindow.getComputedStyle(x).fontSize)});f.remove();return values}""",[css,ws])
  err=max(abs(x-y) for x,y in zip(exact,result));errs.append(err);assert err<.002,(a,c,z,d,css,err,result,exact)
 b.close()
print('PASS 103 exact rational line models, 515 independently constructed actual CSS iframe font sizes max delta',max(errs))
