"""Independent native SVG screen-transform oracle for 135 combinations."""
import json,os,subprocess,math
from playwright.sync_api import sync_playwright
cases=[]
for u,w,h in [('px',275,163),('mm',61.25,32.5),('cm',4.3,8.7),('in',2.7,1.0),('pt',98,223)]:
 for mode in ['meet','slice','none']:
  for x in ['Min','Mid','Max']:
   for y in ['Min','Mid','Max']:
    cases.append(dict(w=w,h=h,unit=u,x=-12.7,y=4.2,vw=120,vh=98,mode=mode,align='x'+x+'Y'+y,px=-10,py=38.5))
rs=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(o=>({r:M.map(o),svg:M.generate(o)}))))"],input=json.dumps(cases).encode()))
worst=0
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN',os.environ.get('CHROME_BIN','/usr/bin/chromium')),args=['--no-sandbox']);page=b.new_page(viewport={'width':1280,'height':900});page.context.set_offline(True)
 for c,r in zip(cases,rs):
  page.set_content('<!doctype html><style>body{margin:0}svg{display:block}</style>'+r['svg']);actual=page.evaluate('''() => {const s=document.querySelector('svg'),m=s.getScreenCTM(),rect=s.getBoundingClientRect(),p=new DOMPoint(Number(s.querySelector('#marker').getAttribute('cx')),Number(s.querySelector('#marker').getAttribute('cy'))).matrixTransform(m);return [m.a,m.d,m.e,m.f,rect.width,rect.height,p.x,p.y]}''')
  exp=[r['r'][k] for k in ['sx','sy','tx','ty','W','H','outX','outY']];err=max(abs(x-y) for x,y in zip(actual,exp));worst=max(worst,err);assert err<.08,(c,actual,exp,err)
 b.close()
print(len(cases),'native generated SVGs independent getScreenCTM incl 9 alignments, 3 modes, 5 units, nonzero minX/minY; max browser rounding error',worst)
