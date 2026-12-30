import os,sys,re
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  def run(n,seed,kind):
   page.locator('#n').fill(str(n));page.locator('#seed').fill(str(seed));page.locator('#type').select_option(kind)
   assert page.locator('#step').is_disabled();page.locator('#run').click();assert page.locator('#step').is_enabled()
  run(6,0,'ties')
  assert page.locator('#kg line[stroke-width="4"]').count()==5
  assert page.locator('#pg line[stroke-width="4"]').count()==5
  assert re.search('总权 (-?\d+)',page.locator('#km').inner_text()).group(1)==re.search('总权 (-?\d+)',page.locator('#pm').inner_text()).group(1)
  page.locator('#step').fill('0')
  assert not page.locator('#kg line[stroke-width="4"]').count()
  page.locator('#step').fill('1')
  assert page.locator('#pg line[stroke-width="4"]').count()==1
  run(1,0,'sparse')
  assert page.locator('#kg circle').count()==1 and '总权 0' in page.locator('#km').inner_text()
  for k,v in [('seed',''),('n',''),('n','19')]:
   page.locator('#'+k).fill(v);page.locator('#run').click();assert page.locator('#step').is_disabled() and not page.locator('#km').inner_text()
   run(4,0,'dense')
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'actual SVG accepted edges and steps, singleton, invalid clear, no errors/network/overflow')
 b.close()
