import sys,os,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for E,eps in [(50,.01),(2000,1),(300,.8)]:
   page.fill('#env',str(E));page.fill('#eps',str(eps));assert not page.locator('#result tr').count();page.click('#negative');assert '0K数学极限' in page.locator('#status').inner_text();assert float(page.locator('#stats .stat b').first.inner_text())==0
   page.fill('#q','-10000000');assert not page.locator('#stats .stat').count();page.click('#solve')
   assert '无非负温度解' in page.locator('#status').inner_text() and page.locator('#stats .stat b').first.inner_text()=='—'
   page.click('#small');assert '精确平衡' in page.locator('#status').inner_text();delta=float(page.locator('#result tr').nth(2).locator('td').nth(1).inner_text());assert delta>0
   page.fill('#q','10000000');page.click('#solve');actual=float(page.locator('#stats .stat b').first.inner_text());T=(E**4+1e7/(5.670374419e-8*eps))**.25;assert abs(actual-T)<1e-7*T
   assert page.locator('#plot polyline').count()==1 and len(page.locator('#plot polyline').get_attribute('points').split())==301
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  for id,v in [('env','400'),('eps','.9'),('q','0')]:
   page.click('#reset');page.fill('#'+id,v);assert '待重算' in page.locator('#status').inner_text() and not page.locator('#result tr').count() and not page.locator('#plot polyline').count()
  for bad in ('','49','2001'):
   page.fill('#env',bad);page.click('#solve');assert not page.locator('#result tr').count()
  assert not err and not net
  page.close();print(w,'actual zeroK/impossible/tiny q/max heat and quartic check, 3 stale/invalid, SVG301 points')
 b.close()
