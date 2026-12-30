import sys,os,json,math
from pathlib import Path
from playwright.sync_api import sync_playwright
ns={};exec(Path(__file__).with_name('P251-independent.py').read_text().split('archive=json.loads')[0].replace('p=Path(sys.argv[1]).resolve();',''),ns)
p=Path(sys.argv[1]);archive=json.loads((p/'evidence/experiment.json').read_text())
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True,accept_downloads=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for s,p0,m in [('1.005',2,'away'),('-2.5',0,'positive'),('-2.5',0,'away'),('2.5',0,'even'),('0.49999999999999994',0,'positive'),('-0.00000000005',10,'even'),('999999999999999999999999999999.999999999999999999999999999999',10,'ceil'),('-999999999999999999999999999999.999999999999999999999999999999',10,'floor'),('9007199254740993',0,'away')]:
   page.fill('#source',s);page.fill('#places',str(p0));page.select_option('#mode',m);assert page.locator('#result').is_hidden();page.click('#run');assert page.locator('#result').is_visible()
   v=ns['Fraction'](s)*10**p0;exact=ns['nearest'](v,m);fp=int(float(ns['nearest'](ns['Fraction'].from_float(float(s)*float(10**p0)),m)))
   assert page.locator('#exact').inner_text()==ns['fmt'](exact,p0) and page.locator('#approx').inner_text()==ns['fmt'](fp,p0)
   assert str(fp-exact)+' 个末位单位' in page.locator('#status').inner_text()
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(w,s,page.evaluate('document.documentElement.scrollWidth'))
  # each parameter change clears independent past data
  for id,v in [('source','1.5'),('places','2'),('mode','even')]:
   if id=='mode':page.select_option('#mode',v)
   else:page.fill('#'+id,v)
   assert page.locator('#result').is_hidden();page.click('#run');assert page.locator('#result').is_visible()
  for s,p0 in [('1e3','2'),('','2'),('1.1','11')]:
   page.fill('#source',s);page.fill('#places',p0);page.click('#run');assert page.locator('#result').is_hidden() and page.locator('#error').inner_text()
  with page.expect_download() as d:page.click('#export')
  assert json.loads(Path(d.value.path()).read_text())==archive
  assert not err and not net
  page.close();print(w,'actual signs, halfway/float boundary, 30+30 digit long p10, stale and illegal, full1200 JSON')
 b.close()
