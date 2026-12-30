import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  def run(a,b,k):
   for key,v in [('a',a),('b',b),('k',k)]:page.locator('#'+key).fill(str(v))
   assert not page.locator('#fullinfo').inner_text()
   page.locator('#run').click()
  run('kitten','sitting',2);assert '精确距离 3' in page.locator('#fullinfo').inner_text() and '阈值结果 >2' in page.locator('#bandinfo').inner_text()
  assert page.locator('#full td').count()==56
  run('🐱a🐱','🐱🐱',1);assert '精确距离 1' in page.locator('#fullinfo').inner_text() and '阈值结果 1' in page.locator('#bandinfo').inner_text()
  run('','abc',2);assert '计算 0 格' in page.locator('#bandinfo').inner_text() and page.locator('#band td.skip').count()==4
  run('a'*32,'b'*32,0);assert '计算 33 格' in page.locator('#bandinfo').inner_text() and page.locator('#band td.band').count()==33
  run('a'*33,'a',2);assert '最多32' in page.locator('#err').inner_text() and not page.locator('#fullinfo').inner_text()
  for v in ['', '-1','501','1.5']:
   run('abc','abc',v);assert page.locator('#err').inner_text() and not page.locator('#bandinfo').inner_text()
  run('','',0);assert '精确距离 0' in page.locator('#fullinfo').inner_text() and '阈值结果 0' in page.locator('#bandinfo').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'known Levenshtein, emoji, length-gap no cells, max 32 UI band grid/threshold0, invalid clear, no errors/network/overflow')
 b.close()
