import sys,os,re,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  for btn,ninf in [('one',2),('two',1),('three',0)]:
   page.locator('#'+btn).click();assert page.locator('#info').inner_text().count('无穷远')==ninf
   assert page.locator('#scene polygon').count()>=1
   assert 'NaN' not in page.locator('#scene').inner_html()
  # Require at least two visible groups of horizontal-axis guide colors at two-point preset.
  page.locator('#two').click()
  assert page.locator('#scene line[stroke="#ae6c43"][stroke-dasharray="5 5"]').count()>0
  assert page.locator('#scene line[stroke="#438789"][stroke-dasharray="5 5"]').count()>0
  before=page.locator('#info').inner_text().split(' · ')[0]
  page.locator('#height').fill('-1');assert page.locator('#info').inner_text().split(' · ')[0]==before
  page.locator('#pitch').fill('15');assert page.locator('#info').inner_text().split(' · ')[0]!=before
  a=page.locator('#scene line').count();page.locator('#hidden').check();assert page.locator('#scene line').count()>=a
  page.locator('#guides').uncheck();assert page.locator('#scene line[stroke-dasharray="5 5"]').count()==0
  for k,v in [('yaw','-35'),('pitch','-15'),('distance','7'),('focal','380'),('width','5'),('boxHeight','4'),('height','4')]:page.locator('#'+k).fill(v)
  assert page.locator('#scene polygon').count() and 'NaN' not in page.locator('#scene').inner_html()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'one/two/three VPs, two directional guides, horizon vs eye-height/pitch, hidden/guide toggle/extreme bounds, no errors/network/overflow')
 b.close()
