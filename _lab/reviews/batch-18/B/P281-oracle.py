import random,json,subprocess
from fractions import Fraction
from playwright.sync_api import sync_playwright
rng=random.Random(281);cases=[]
for _ in range(80):
 w,h=rng.randrange(40,601),rng.randrange(40,601);r=[[rng.randrange(1,1001),rng.randrange(1,1001)] if rng.random()>.15 else [0,0] for i in range(4)];cases.append([w,h,r])
cases += [[40,40,[[1000,1000]]*4],[100,100,[[100,100],[0,0],[100,100],[0,0]]],[100,100,[[100,20],[0,0],[100,100],[0,0]]]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':710,'height':710})
 checked=0;modelcases=[];modeltruth=[]
 for (w,h,r),a in zip(cases,out):
  factor=min([Fraction(1)]+[Fraction(l,s) for l,s in zip([w,h,w,h],[r[0][0]+r[1][0],r[1][1]+r[2][1],r[2][0]+r[3][0],r[3][1]+r[0][1]]) if s])
  assert abs(a['factor']-float(factor))<1e-14
  used=[[float(factor*x) for x in z] for z in r]
  assert all(abs(x-y)<1e-12 for z,v in zip(used,a['used']) for x,y in zip(z,v))
  # Create independent native div on parent document, force layout, then hit-test.
  samples=[];expected=[]
  for i in range(10):
   for j in range(10):
    x=(i+.5)*w/10;y=(j+.5)*h/10;inside=True;skip=False
    for (rx,ry),(u,v) in zip(used,[(x,y),(w-x,y),(w-x,h-y),(x,h-y)]):
     if rx and ry and u<rx and v<ry:
      e=((rx-u)/rx)**2+((ry-v)/ry)**2
      if abs(e-1)<.15 or min(u,v)<1:skip=True
      inside &= e<=1
    if not skip:samples.append([x,y]);expected.append(inside)
  actual=q.evaluate("""([w,h,r,pts])=>{document.body.style.cssText='margin:0;overflow:hidden';let e=document.createElement('div');e.style.cssText='width:'+w+'px;height:'+h+'px;background:red;border-radius:'+r.map(x=>x[0]+'px').join(' ')+' / '+r.map(x=>x[1]+'px').join(' ');document.body.replaceChildren(e);void e.offsetWidth;return pts.map(([x,y])=>document.elementFromPoint(x,y)===e)}""",[w,h,r,samples])
  assert actual==expected,((w,h,r),[(p,x,y) for p,x,y in zip(samples,actual,expected) if x!=y][:3])
  checked+=len(samples)
  modelcases.extend([[w,h,used,x,y] for x,y in samples]);modeltruth.extend(expected)
 b.close()
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.classify(...x).inside)))"
actual=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(modelcases).encode()));assert actual==modeltruth,[(c,x,y) for c,x,y in zip(modelcases,actual,modeltruth) if x!=y][:5]
print('PASS',len(cases),'independent Fraction corner normalization and',checked,'actual native border-radius hit points')
