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
  def bbox(k):
   assert q.locator('#'+k).evaluate("""s=>{let b=s.getBBox(),v=s.viewBox.baseVal;return b.x>=v.x-1&&b.y>=v.y-1&&b.x+b.width<=v.x+v.width+1&&b.y+b.height<=v.y+v.height+1}""")
  if id==289:
   fill('N',512);q.locator('#initial').select_option('ramp');fill('cap',200);click('solve');assert q.locator('#result tr').count()==2;bbox('shape');bbox('plot')
  if id==297:
   for k,v in [('w',1200),('m',20),('g',0),('k',60)]:fill(k,v)
   click('run');assert '吻合' in q.locator('#fill').inner_text() and '吻合' in q.locator('#fit').inner_text()
  if id==298:
   fill('names','\n'.join(['a'*4096]*12));click('run');assert q.locator('#cards .card').count()==12 and q.locator('#results').is_visible();assert q.locator('#cards .card').evaluate_all('es=>es.every(e=>e.scrollWidth<=e.clientWidth+1)')
  if id==301:
   fill('n',20000);fill('b',256);fill('seed','4294967295');q.locator('#type').select_option('boundary');click('run');assert q.locator('#plot rect').count()==256 and '20000' in q.locator('#result').inner_text();bbox('plot')
  if id==302:
   fill('coins','1');fill('n',10000);click('run');assert q.locator('#table tr').count()==10002 and 'DP 10000' in q.locator('#result').inner_text()
  if id==303:
   fill('x',','.join(['1000000']*512));fill('h',','.join(['-1000000','1000000']*256));click('run');assert q.locator('#table tr').count()==1024 and q.locator('#plot rect').count()==1023;bbox('plot')
  if id==304:
   fill('data','+'.join(['1']*1024));click('run');assert '结果 1024' in q.locator('#result').inner_text() and q.locator('#table tr').count()==2048
  if id==299:
   fill('n',4096);fill('seed','4294967295');q.locator('#type').select_option('mixture');click('run');assert q.locator('#results').is_visible();bbox('stplot');bbox('fdplot')
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith(('file:','blob:','data:','about:')) for x in req)
  print(id,w,'PASS max legal')
  q.close()
 b.close()
