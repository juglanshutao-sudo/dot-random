import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for gap,kind,coeff,cap,tol in [(.001,'diagonal',[0,1,0],1,1e-14),(.8,'rotated',[0,0,1],40,1e-14),(.01,'diagonal',[1,1,1],1,1e-14)]:
   for id,v in [('gap',gap),('cap',cap),('tol',tol), *[(f'c{i+1}',v) for i,v in enumerate(coeff)]]:
    if id=='tol':page.select_option('#tol',str(v))
    else:page.fill('#'+id,str(v))
   page.select_option('#kind',kind);assert not page.locator('#result tr').count()
   page.click('#solve');assert page.locator('#result tr').count()==2 and page.locator('#plot polyline').count()==2 and page.locator('#components rect').count()==6
   rows=[r.split('\t') for r in page.locator('#result tr').all_inner_texts()]
   if coeff in ([0,1,0],[0,0,1]):
    lam=1-gap if coeff[1] else .1;assert all('收敛' in r[0] and r[1]=='0' and abs(float(r[2])-lam)<1e-7 for r in rows)
   else:assert '达到上限' in rows[0][0]
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  for id,v in [('gap','.2'),('c1','2'),('c2','2'),('c3','2'),('cap','100'),('tol','1e-8'),('kind','diagonal')]:
   page.click('#reset');assert page.locator('#result tr').count()==2
   if id in ('kind','tol'):page.select_option('#'+id,v)
   else:page.fill('#'+id,v)
   assert '待重算' in page.locator('#status').inner_text() and page.locator('#result tr').count()==0 and page.locator('#plot polyline').count()==0 and page.locator('#components rect').count()==0 and not page.locator('#matrix').inner_text()
  for id in ['c1','c2','c3']:page.fill('#'+id,'0')
  page.click('#solve');assert '零向量' in page.locator('#status').inner_text() and page.locator('#result tr').count()==0
  page.click('#reset');page.fill('#gap','');page.click('#solve');assert '必填' in page.locator('#status').inner_text()
  assert not err and not net
  page.close();print(w,'exact non-dominant eigenvector zero-step, cap, all seven stale clear, zero/blank invalid')
 b.close()
