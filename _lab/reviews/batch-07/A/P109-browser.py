import sys,os,re
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  def run(k,n):
   page.locator('#f').select_option(k);page.locator('#n').fill(str(n));assert not page.locator('#metrics').inner_text();page.locator('#run').click()
  run('square',2)
  assert page.locator('#plot polygon').count()==2
  cards=page.locator('#metrics .card b').all_inner_texts();assert float(cards[1].split(' / ')[0])==.375
  assert abs(float(cards[2].split(' / ')[0])-1/3)<1e-7
  assert cards[3]=='3'
  assert '—' in page.locator('#table tbody tr').nth(3).inner_text()
  run('kink',4096);assert page.locator('#plot polygon').count()==0 and page.locator('#metrics .card b').last.inner_text()=='4097'
  assert page.locator('#table tbody tr').count()==9
  for v in ['','0','3','4098']:
   run('exp',v);assert not page.locator('#metrics').inner_text() and page.locator('#err').inner_text()
  run('sin',64);assert page.locator('#plot polygon').count()==64
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'hand x² values, exact-order no divide by zero, max grid, invalid odd/empty/oversize, no error/network/overflow')
 b.close()
