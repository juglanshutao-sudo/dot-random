import sys,os,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  page.click('#zero');assert '零主元中止' in page.locator('#result tr').first.inner_text();assert '返回数值解' in page.locator('#result tr').last.inner_text()
  for n,k,e,s in [(14,'hilbert',0,0),(14,'random',0,4294967295),(2,'tiny',1,0),(2,'tiny',1e-20,1)]:
   for id,v in [('n',n),('eps',e),('seed',s)]:page.fill('#'+id,str(v))
   page.select_option('#kind',k);assert page.locator('#result tr').count()==0 and page.locator('#matrix tr').count()==0
   page.click('#solve');assert page.locator('#result tr').count()==2 and page.locator('#matrix tr').count()==n and page.locator('#solutions tr').count()==n
   if k=='tiny' and e==1:assert all('零主元中止' in x for x in page.locator('#result tr').all_inner_texts())
   if k=='random':assert '返回数值解' in page.locator('#result tr').last.inner_text()
   assert page.locator('#plot polyline').count()==2 and page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  for id,v in [('n','8'),('eps','1e-4'),('seed','999'),('kind','hilbert')]:
   page.click('#reset')
   if id=='kind':page.select_option('#kind',v)
   else:page.fill('#'+id,v)
   assert '待重算' in page.locator('#status').inner_text() and page.locator('#matrix tr').count()==0 and page.locator('#plot polyline').count()==0
  page.fill('#eps','');page.click('#solve');assert '必填' in page.locator('#status').inner_text()
  assert not err and not net
  page.close();print(w,'zero pivot, singular eps1, max14 Hilbert/random, tiny pivot, matrix/plot, all4 stale and blank')
 b.close()
