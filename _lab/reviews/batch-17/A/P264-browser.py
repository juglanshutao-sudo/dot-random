import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
ns={};exec(Path(__file__).with_name('P264-independent.py').read_text().split('js="const')[0].replace('p=Path(sys.argv[1]);',''),ns)
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for btn in ['penta','compound','max']:
   if btn=='max':
    page.locator('#n').focus();page.keyboard.press('End');page.locator('#k').focus();page.keyboard.press('End')
   else:page.click('#'+btn)
   n=int(page.locator('#n').input_value());k=int(page.locator('#k').input_value())
   for labeled in [True,False]:
    page.locator('#labels').set_checked(labeled)
    for key in ['Home','End']:
     page.locator('#steps').focus();page.keyboard.press(key);steps=int(page.locator('#steps').input_value());assert page.locator('#plot line.edge').count()==steps
     with page.expect_download() as d:page.click('#export')
     ns['checksvg'](Path(d.value.path()).read_text(),n,k,steps,labeled)
     if labeled:
      boxes=page.locator('#plot text').evaluate_all('(els)=>els.map(e=>{let b=e.getBBox();return [b.x,b.y,b.x+b.width,b.y+b.height]})');assert len(boxes)==n and all(0<=a<=c<=500 and 0<=b<=d<=500 for a,b,c,d in boxes)
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  page.click('#play');page.wait_for_timeout(700);page.click('#play');s=page.locator('#steps').input_value();assert 0<int(s)<48;page.wait_for_timeout(300);assert page.locator('#steps').input_value()==s
  assert not err and not net
  page.close();print(w,'actual pentagram/compound/max48, label bbox, empty/full SVG and playback pause')
 b.close()
