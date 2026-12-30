import sys,os,xml.etree.ElementTree as ET,re,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);ns='{http://www.w3.org/2000/svg}'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  for i in range(3):
   page.locator('[data-preset="'+str(i)+'"]').click();assert page.locator('#preview path').count()>0 and page.locator('#export').is_enabled()
  for k,v in [('axiom','F[+F]F[-F]'),('rules',''),('iter','0'),('angle','90'),('step','10'),('width','2')]:page.locator('#'+k).fill(v)
  assert page.locator('#export').is_disabled();page.locator('#run').click();assert page.locator('#preview path').count()==4
  with page.expect_download() as d:page.locator('#export').click()
  tree=ET.parse(d.value.path()).getroot();paths=tree.findall(ns+'path')
  got=[list(map(float,re.findall(r'[-+]?[\d.]+',x.get('d')))) for x in paths]
  assert all(all(abs(x-y)<1e-4 for x,y in zip(a,c)) for a,c in zip(got,[[0,0,0,-10],[0,-10,10,-10],[0,-10,0,-20],[0,-20,-10,-20]]))
  page.locator('#axiom').fill('F[');page.locator('#run').click();assert page.locator('#export').is_disabled() and not page.locator('#preview').inner_html()
  page.locator('#axiom').fill('F');page.locator('#rules').fill('F=FFFFFFFF');page.locator('#iter').fill('8');page.locator('#run').click();assert page.locator('#export').is_disabled() and '40000' in page.locator('#status').inner_text()
  page.locator('[data-preset="0"]').click();page.locator('#angle').fill('');page.locator('#run').click();assert page.locator('#export').is_disabled()
  page.locator('[data-preset="0"]').click();assert page.locator('#export').is_enabled()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'actual 3 presets, manual four segments exact SVG coordinates, invalid brackets/growth/blank and recovery, no errors/network/overflow')
 b.close()
