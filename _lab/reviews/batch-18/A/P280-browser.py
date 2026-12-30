import sys,os,math,xml.etree.ElementTree as ET
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);ns='{http://www.w3.org/2000/svg}'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  def setr(id,value):
   # Browser range control set with its native setter and input event; keyboard used at extrema.
   page.locator('#'+id).evaluate("(e,v)=>{e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))}",str(value))
  for d,r,t in [(.5,.2,0),(10,5,180),(4,.99,0),(4,1.01,0),(4,1,90),(10,.99,90),(.5,1.01,270)]:
   setr('d',d);setr('r',r);setr('t',t);ratio=float(page.locator('#ratio').inner_text().split('比值=')[1]);assert abs(ratio-r)<1e-5
   with page.expect_download() as f:page.click('#download')
   tree=ET.parse(f.value.path()).getroot();assert tree.get('viewBox')=='0 0 600 420'
   if r==1:assert tree.find('.//'+ns+'line') is not None
   else:
    el=next(e for e in tree.findall('.//'+ns+'circle') if e.get('stroke')=='#c16e35')
    center=d*(1+r*r)/(2*(r*r-1));R=d*r/abs(r*r-1);assert abs(float(el.get('cx'))-(300+center*84/d))<1e-8 and abs(float(el.get('r'))-R*84/d)<1e-8
   assert tree.find('.//'+ns+'clipPath/'+ns+'rect').get('width')=='564'
   boxes=page.locator('#diagram text').evaluate_all('(els)=>els.map(e=>{let b=e.getBBox();return [b.x,b.y,b.x+b.width,b.y+b.height]})');assert all(0<=x<=X<=600 and 0<=y<=Y<=420 for x,y,X,Y in boxes)
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  page.click('#one');assert '垂直平分线' in page.locator('#info').inner_text()
  page.locator('#r').focus();page.keyboard.press('End');assert float(page.locator('#r').input_value())==5;page.click('#recip');assert abs(float(page.locator('#r').input_value())-.2)<1e-12
  assert not err and not net
  page.close();print(w,'actual near-one/limits/line/out-of-window, SVG clip+all-label bbox, reciprocal preset')
 b.close()
