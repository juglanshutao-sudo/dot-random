import os,sys,math,re
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  def run(n,seed,kind,x,y):
   page.locator('#n').fill(str(n));page.locator('#seed').fill(str(seed));page.locator('#type').select_option(kind)
   page.locator('#x').fill(str(x));page.locator('#y').fill(str(y));assert not page.locator('#metrics').inner_text();page.locator('#generate').click()
  def check(n,x,y):
   a=page.locator('#plot circle').evaluate_all('els=>els.map(e=>[+e.getAttribute("cx"),+e.getAttribute("cy")])')
   assert len(a)==n+1 and a[-1]==[x,y]
   i=min(range(n),key=lambda i:((a[i][0]-x)**2+(a[i][1]-y)**2,i));d=(a[i][0]-x)**2+(a[i][1]-y)**2
   cards=page.locator('#metrics .card b').all_inner_texts()
   assert int(cards[0].split(' · ')[0])==i and int(cards[1])==d and cards[3]=='是'
  run(1000,0,'line',0,100);check(1000,0,100)
  # Actual pointer click using SVG CTM, query coordinates recovered.
  box=page.locator('#plot').bounding_box()
  actual=page.locator('#plot').evaluate('e=>{let p=new DOMPoint(42,51).matrixTransform(e.getScreenCTM());return {x:p.x,y:p.y}}')
  page.mouse.click(actual['x'],actual['y']);assert page.locator('#x').input_value()=='42' and page.locator('#y').input_value()=='51';check(1000,42,51)
  page.locator('#x').fill('');page.locator('#query').click();assert not page.locator('#metrics').inner_text()
  run(1,0,'uniform',0,0);check(1,0,0)
  page.locator('#seed').fill('');page.locator('#generate').click();assert not page.locator('#metrics').inner_text()
  page.locator('#query').click();assert '先新建' in page.locator('#err').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'1000 points, exact DOM nearest/tie, actual SVG pointer query, singleton, invalid clear, no overflow/errors/network')
 b.close()
