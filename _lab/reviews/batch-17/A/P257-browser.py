import sys,os,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for n,k,s,init,cap in [(2,1,'linear','zero',1),(24,10000,'cluster','exact',2000),(24,10000,'linear','zero',1),(8,100,'cluster','warm',500)]:
   for id,v in [('n',n),('kappa',k),('cap',cap)]:page.fill('#'+id,str(v))
   page.select_option('#spectrum',s);page.select_option('#initial',init);page.select_option('#tol','1e-10')
   assert not page.locator('#result tr').count();page.click('#solve');rows=[a.split('\t') for a in page.locator('#result tr').all_inner_texts()];assert len(rows)==2 and page.locator('#resid polyline').count()==2 and page.locator('#error polyline').count()==2
   if init=='exact':assert all('收敛' in r[0] and r[1]=='0' and float(r[2])==0 and int(r[4])==1 for r in rows)
   if n==2 and k==1:assert all('收敛' in r[0] and int(r[1])<=1 for r in rows)
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  for id,v in [('n','9'),('kappa','1000'),('cap','100'),('spectrum','cluster'),('initial','warm'),('tol','1e-8')]:
   page.click('#reset')
   if id in ['spectrum','initial','tol']:page.select_option('#'+id,v)
   else:page.fill('#'+id,v)
   assert '待重算' in page.locator('#status').inner_text() and not page.locator('#resid polyline').count() and not page.locator('#result tr').count()
  for bad in ('','1','25'):
   page.fill('#n',bad);page.click('#solve');assert not page.locator('#result tr').count()
  assert not err and not net
  page.close();print(w,'actual exact init zero-step, kappa1 and max n24/k10000, cap, six stale and invalid')
 b.close()
