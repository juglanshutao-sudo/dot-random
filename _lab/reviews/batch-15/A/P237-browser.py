import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
ns={};exec(Path(__file__).with_name('P237-independent.py').read_text().split('archive=json.loads')[0].replace('p=Path(sys.argv[1]).resolve()',''),ns)
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  def compare(a):
   page.fill('#data',','.join(map(str,a)));assert not page.locator('#result').inner_text();page.click('#run');z=ns['reference'](a)
   for k in ['merge','quick']:assert page.locator('#'+k+' .chip').all_text_contents()==[f"{x['key']}#{x['id']}" for x in z[k]['items']]
   rows=[line.split('\t') for line in page.locator('#table tr').all_inner_texts()[1:]]
   assert rows==[[k,*[str(z[k][f]) for f in ['comparisons','swaps','writes']]] for k in ['merge','quick']]
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  for a in [[],[2,2,1],[-1000000,1000000,0,-1000000],list(range(512)),[0]*512]:compare(a)
  for bad in ['1,2.5','1,','1000001']:
   page.fill('#data',bad);page.click('#run');assert not page.locator('#result').inner_text() and page.locator('#err').inner_text()
  page.fill('#n','512');page.fill('#seed','4294967295');page.select_option('#type','few');page.click('#gen')
  want=ns['generate'](512,'few',4294967295);assert page.locator('#data').input_value()==','.join(map(str,want))
  assert page.locator('#merge .chip').all_text_contents()==[f"{x['key']}#{x['id']}" for x in ns['reference'](want)['merge']['items']]
  page.fill('#seed','0');assert not page.locator('#result').inner_text() and not page.locator('#data').input_value()
  assert not err and not net and page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  page.close();print(w,'actual empty/max512 monotone/all-equal, IDs and counters exact, generator/invalid/stale')
 b.close()
