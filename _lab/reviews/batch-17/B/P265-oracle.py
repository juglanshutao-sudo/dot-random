import os
from playwright.sync_api import sync_playwright
from pathlib import Path
from itertools import product
cases=[]
for ty,vals in [('text',['','abc','12','123','a1','你好']),('email',['','a@b','x@@y','a+b@x.io']),('url',['','https://a','a','mailto:a@b'])]:
 for required in [False,True]:
  for pattern,value in product(['none','digits','letters','alnum'],vals):cases.append([ty,required,pattern,'','','',value])
for required in [False,True]:
 for value in ['','-1','0','0.5','2.2','3','5','11']:
  for step in ['any','0.5','2','']:cases.append(['number',required,'none','0','10',step,value])
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 q=b.new_page(offline=True,viewport={'width':1440,'height':900});q.goto(Path('index.html').resolve().as_uri())
 flags=['valueMissing','typeMismatch','patternMismatch','tooLong','tooShort','rangeUnderflow','rangeOverflow','stepMismatch','badInput','customError','valid']
 result=q.evaluate("""([cases,flags])=>cases.map(([ty,req,pat,mi,ma,step,val])=>{
 let set=(id,v)=>{let x=document.getElementById(id);if(x.type==='checkbox')x.checked=v;else x.value=v;x.dispatchEvent(new Event('input',{bubbles:true}))};
 set('type',ty);set('required',req);set('min',mi);set('max',ma);set('step',step);set('pattern',pat);
 document.querySelector('#apply').click();set('value',val);document.querySelector('#try').click();
 let x=document.createElement('input');x.type=ty;x.required=req;let pats={digits:'[0-9]{3}',letters:'[A-Za-z]{2,8}',alnum:'[A-Za-z0-9]{3,6}'};
 if(ty==='number'){if(mi)x.min=mi;if(ma)x.max=ma;if(step)x.step=step}else if(pats[pat])x.pattern=pats[pat];
 x.value=val;
 return [Array.from(document.querySelectorAll('#flags .row'),x=>x.textContent),flags.map(k=>k+' = '+x.validity[k])]
 })""",[cases,flags])
 assert all(a==b for a,b in result)
 b.close()
print('PASS',len(cases),'independent native input configurations and all 11 validity flags actual DOM input event and click dispatch')
