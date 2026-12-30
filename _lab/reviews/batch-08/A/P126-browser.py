import os,sys,heapq
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
def oracle(vals,n):
 q=[(0,0)];d={0:0}
 while q:
  c,i=heapq.heappop(q)
  if c!=d[i]:continue
  if i==n*n-1:return c
  x,y=i%n,i//n
  for u,v in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
   j=v*n+u
   if 0<=u<n and 0<=v<n and vals[j] is not None:
    a=c+vals[j]
    if a<d.get(j,float('inf')):d[j]=a;heapq.heappush(q,(a,j))
 return None
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  def run(n,seed,k):
   page.locator('#n').fill(str(n));page.locator('#seed').fill(str(seed));page.locator('#type').select_option(k)
   assert page.locator('#step').is_disabled();page.locator('#run').click();assert page.locator('#step').is_enabled()
  for n,k in [(2,'open'),(30,'weighted'),(12,'blocks')]:
   run(n,0,k);txt=page.locator('#d text').evaluate_all('els=>els.map(e=>e.textContent)');vals=[1 if x in ['S','G'] else None if x=='×' else int(x) for x in txt];assert len(vals)==n*n
   v=oracle(vals,n);target='不可达' if v is None else str(v)
   for id in ['dm','am']:assert page.locator('#'+id).inner_text().endswith('最短代价 '+target)
   assert page.locator('#summary').inner_text().startswith('两法总代价一致：是')
   if v is not None:
    assert page.locator('#d rect[fill="#68c79b"]').count()>=2
    assert page.locator('#a rect[fill="#68c79b"]').count()>=2
   page.locator('#step').fill('0');assert not page.locator('#d rect[fill="#68c79b"]').count() and not page.locator('#a rect[fill="#e2bd60"]').count()
  for k,v in [('seed',''),('n',''),('n','31')]:
   page.locator('#'+k).fill(v);page.locator('#run').click();assert page.locator('#step').is_disabled() and not page.locator('#summary').inner_text();run(2,0,'open')
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'DOM-grid independent oracle open/weighted/blocks, SVG paths and step, max size and invalid clearance, no errors/network/overflow')
 b.close()
