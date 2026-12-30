import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
ns={};exec(Path(__file__).with_name('P206-independent.py').read_text().split('archive=json.loads')[0].replace('p=Path(sys.argv[1]).resolve()',''),ns)
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for n,pr,s,k in [(0,4,0,'unique'),(10000,10,4294967295,'unique'),(10000,8,0,'repeat'),(1000,6,123,'skew')]:
   for id,v in [('n',n),('seed',s)]:page.fill('#'+id,str(v))
   page.select_option('#p',str(pr));page.select_option('#type',k)
   assert not page.locator('#metrics').inner_text() and not page.locator('#registers .reg').count()
   page.click('#run');r=ns['oracle'](ns['generate'](s,n,k),pr,s)
   vals=page.locator('#metrics .card b').all_inner_texts();assert int(vals[0])==r['exact'] and abs(float(vals[1])-r['estimate'])<=.005000001 and int(vals[-1])==2**pr
   if not n:assert vals[2]=='无定义'
   assert list(map(int,page.locator('#registers .reg b').all_inner_texts()))==r['registers']
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  # each input changed independently must clear stale state
  for id,v in [('n','128'),('seed','4'),('p','4'),('type','repeat')]:
   page.click('#run');assert page.locator('#metrics .card').count()==6
   if id in ('n','seed'):page.fill('#'+id,v)
   else:page.select_option('#'+id,v)
   assert not page.locator('#metrics').inner_text() and not page.locator('#registers .reg').count()
  for val in ('','10001','-1'):
   page.fill('#n',val);page.click('#run');assert not page.locator('#metrics').inner_text() and page.locator('#err').inner_text()
  assert not err and not net
  page.close();print(width,'actual empty/max10000, full register DOM independent, all four stale invalidations, bad count')
 b.close()
