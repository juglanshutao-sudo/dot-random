import os,pathlib,itertools,json,math
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
def expected(mode,fill,stroke,x,y):
 d=math.hypot(x-170,y-105);f=d<=60;s=52<=d<=68;b=abs(x-170)<=60 and abs(y-105)<=60
 return {'visiblePainted':(f and fill) or (s and stroke),'painted':(f and fill) or (s and stroke),'fill':f,'stroke':s,'bounding-box':b,'all':f or s,'none':False}[mode]
with sync_playwright() as p:
 br=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);rows=[]
 for w in [1440,320]:
  page=br.new_page(viewport={'width':w,'height':900},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((root/'index.html').as_uri())
  for mode,f,s in itertools.product(['visiblePainted','painted','fill','stroke','bounding-box','all','none'],[False,True],[False,True]):
   page.evaluate('a=>preset(...a)',[mode,f,s])
   for x,y in [(170,105),(170,150),(224,105),(233,105),(243,105),(225,160),(115,50),(110,105),(170,38),(80,105)]:
    z=page.evaluate('a=>setPoint(...a)',[x,y]);e=expected(mode,f,s,x,y)
    assert z['id']==('target' if e else 'background'),(mode,f,s,x,y,z,e)
    if w==1440:rows.append({'mode':mode,'fill':f,'stroke':s,'point':[x,y],'hit':z['id']})
  # Real pointer dispatch, not merely elementFromPoint.
  for mode,f,s,x,y in [('fill',False,False,170,105),('stroke',False,False,233,105),('bounding-box',False,False,225,160),('none',True,True,170,105)]:
   page.evaluate('a=>preset(...a)',[mode,f,s]);page.locator('#scene').scroll_into_view_if_needed();q=page.evaluate('a=>screen(...a)',[x,y]);page.mouse.click(q['x'],q['y']);e=expected(mode,f,s,x,y);assert '原生 click event' in page.locator('#clickInfo').inner_text();assert ('target' if e else 'background') in page.locator('#clickInfo').inner_text()
  page.locator('#x').fill('0');assert '待探测' in page.locator('#hit').inner_text();page.locator('#probe').click();assert '探点x' in page.locator('#hit').inner_text()
  page.locator('#mode').select_option('bounding-box');page.locator('#fill').uncheck();page.locator('#stroke').uncheck();page.locator('#corner').click();assert '命中圆形' in page.locator('#hit').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/hits.json').write_text(json.dumps({'browser':br.version,'cases':rows},indent=2));br.close()
print('560 actual elementFromPoint native hits, eight physical click event dispatches, analytic circle and bbox checks; invalid/stale/no overflow PASS')
