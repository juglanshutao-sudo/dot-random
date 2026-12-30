import sys,os,heapq
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
def oracle(seed,n,k):
 def rand():
  nonlocal seed;seed=(1664525*seed+1013904223)%2**32;return seed/2**32
 q=[];ident=0;out=[]
 for i in range(n):
  if not q or (i%40<30 if k=='burst' else rand()<.55):
   priority=int(rand()*(5 if k=='ties' else 1000));heapq.heappush(q,(priority,ident));ident+=1
  else:out.append(heapq.heappop(q))
 while q:out.append(heapq.heappop(q))
 return out
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  def run(n,seed,k):
   page.locator('#n').fill(str(n));page.locator('#seed').fill(str(seed));page.locator('#type').select_option(k)
   assert page.locator('#step').is_disabled();page.locator('#run').click();assert page.locator('#step').is_enabled()
  run(3000,0,'ties')
  got=page.locator('#table tbody tr').evaluate_all('r=>r.map(x=>Array.from(x.cells,c=>+c.textContent))')
  assert [(r[2],r[1]) for r in got]==oracle(0,3000,'ties')
  assert all(r[1]==r[3] and r[2]==r[4] for r in got)
  page.locator('#step').fill('0');assert page.locator('#table tbody tr').count()==0
  page.locator('#step').fill('1');assert '队列大小 1' in page.locator('#op').inner_text()
  run(1,0,'burst');assert page.locator('#table tbody tr').count()==1
  for k,v in [('seed',''),('n','0'),('n','3001')]:
   page.locator('#'+k).fill(v);page.locator('#run').click();assert page.locator('#step').is_disabled() and not page.locator('#verify').inner_text();run(1,0,'burst')
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'stable priority order independently verified all DOM rows, actual step/reset, bounds blank/zero, no errors/network/overflow')
 b.close()
