import sys,os,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  for m in [8,64]:
   page.locator('#m').select_option(str(m));page.locator('#seed').fill('0');assert not page.locator('#u').inner_text();page.locator('#run').click()
   for mode,id in [('uniform','u'),('stratified','s')]:
    pts=page.locator('#'+mode+' circle').evaluate_all('els=>els.map(e=>[+e.getAttribute("cx")/100,1-+e.getAttribute("cy")/100,e.getAttribute("fill")])')
    assert len(pts)==m*m
    hits=0
    for x,y,c in pts:
     assert 0<=x<=1 and 0<=y<=1
     inside=x*x+y*y<=1;assert inside==(c=='#247e72');hits+=inside
    assert '命中 '+str(hits)+' / '+str(m*m) in page.locator('#'+id).inner_text()
    assert abs(float(page.locator('#'+id+' b').inner_text())-4*hits/(m*m))<1e-7
    if mode=='stratified':assert len(set((int(x*m),int(y*m)) for x,y,_ in pts))==m*m
   assert '每法 '+str(m*m) in page.locator('#budget').inner_text()
  for v in ['', '-1', '4294967296']:
   page.locator('#seed').fill(v);page.locator('#run').click();assert not page.locator('#u').inner_text() and page.locator('#err').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'64/4096 SVG points per method, actual geometry and hit count, strata occupancy, seed0 and invalid, no network/error/overflow')
 b.close()
