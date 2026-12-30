from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
id=int(sys.argv[1])
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];req=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto(Path('index.html').resolve().as_uri())
  def fill(k,v):q.locator('#'+k).fill(str(v))
  def click(k):q.locator('#'+k).click()
  if id==273:
   fill('n',14);fill('eps','1e-20');fill('seed','4294967295');click('solve');assert q.locator('#solutions tr').count()==14
   assert q.locator('#plot').evaluate("""s=>{let b=s.getBBox(),v=s.viewBox.baseVal;return b.x>=v.x-1&&b.y>=v.y-1&&b.x+b.width<=v.x+v.width+1&&b.y+b.height<=v.y+v.height+1}""")
  if id==282:
   for value in ['0001-01-02T23:59:59.999999999+23:59','9999-12-31T00:00:00.000000001Z']:
    fill('source',value);click('run');assert q.locator('#result').is_visible()
    assert q.locator('#ns').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
  if id==285:
   fill('n',1);fill('scale','1e-9');fill('seed','0');fill('offset','5.27864054311067e-10');click('run')
   assert '参照方差 0.000000000e+0' in q.locator('#result').inner_text()
   fill('n',4096);fill('offset','1000000000000');fill('scale','1000000');fill('seed','4294967295');click('run');assert q.locator('#table tr').count()==3
   assert q.locator('#fraction').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
  if id==286:
   fill('data',','.join(str(1000000 if i%2 else -1000000) for i in range(256)));click('build')
   fill('l',0);fill('r',255);click('run');assert '最小 -1000000；最大 1000000' in q.locator('#result').inner_text() and q.locator('#tree tr').count()==512
  if id==287:
   fill('n',40);fill('data','\n'.join(f'{i},{i}' for i in range(1,41))+'\n'+'\n'.join(['1,2']*260));click('run');assert q.locator('#edges tr').count()==601 and '可满足 SAT' in q.locator('#result').inner_text()
  if id==288:
   fill('n',100000);fill('x',100000);click('run');assert q.locator('#primes .chip').count()==9592 and '素数 9592' in q.locator('#result').inner_text()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith(('file:','blob:','data:','about:')) for x in req)
  print(id,w,'PASS extreme legal')
  q.close()
 b.close()
