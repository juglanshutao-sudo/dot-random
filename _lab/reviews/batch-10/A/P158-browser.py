import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
def gen(seed,n,k):
 a=[]
 for i in range(n):
  seed=(1664525*seed+1013904223)%2**32;a.append(i+seed*3//2**32 if k=='ascending' else seed*(5 if k=='ties' else 100000)//2**32)
 return a
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  def run(n,k,t,s=0):
   for id,v in [('n',n),('k',k),('seed',s)]:page.locator('#'+id).fill(str(v))
   page.locator('#type').select_option(t);assert not page.locator('#table').inner_text();page.locator('#run').click()
  for n,k,t in [(10000,5000,'ties'),(5,10,'ascending'),(10,0,'uniform')]:
   run(n,k,t)
   got=page.locator('#table tbody tr').evaluate_all('els=>els.map(e=>Array.from(e.cells,c=>+c.textContent))')
   ref=sorted([(v,i) for i,v in enumerate(gen(0,n,t))],key=lambda z:(-z[0],z[1]))[:k]
   assert [(row[1],row[2]) for row in got]==ref and '输出一致：是' in page.locator('#check').inner_text()
   assert '保留 '+str(min(n,k)) in page.locator('#heap').inner_text()
  for k,v in [('seed',''),('n','0'),('k','-1'),('k','10001')]:
   page.locator('#'+k).fill(v);page.locator('#run').click();assert not page.locator('#table').inner_text();run(2,1,'uniform')
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'10000 ties all5000 actual DOM stable ranking, k>N/0, invalid clear, no network/errors/overflow')
 b.close()
