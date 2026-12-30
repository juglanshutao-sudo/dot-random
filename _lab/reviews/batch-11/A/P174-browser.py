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
  def run(n,k,key):
   page.locator('#n').fill(str(n));page.locator('#seed').fill('0');page.locator('#type').select_option(k);page.locator('#key').fill(str(key))
   assert not page.locator('#check').inner_text();page.locator('#generate').click()
  run(1024,'extreme',512)
  assert '成员判断一致：是' in page.locator('#check').inner_text()
  assert '退化切换 是' in page.locator('#ip').inner_text()
  for id,t in [('bi','bt'),('ip','it')]:
   text=page.locator('#'+id).inner_text();n=int(re.search(r'(\d+) 次元素读取',text).group(1))
   rows=page.locator('#'+t+' tr').evaluate_all('els=>els.slice(1).map(e=>Array.from(e.cells,c=>c.textContent))');assert len(rows)==n
   for kind,i,v in rows:assert int(v)==(1000000000 if int(i)==1023 else int(i))
   idx=int(re.search(r'命中索引 (\d+)',text).group(1));assert idx==512
  page.locator('#key').fill('-1');page.locator('#run').click();assert '未命中' in page.locator('#ip').inner_text()
  run(5,'duplicates',0);assert '2 次元素读取' in page.locator('#ip').inner_text()
  run(1,'uniform',2);page.locator('#median').click();assert '命中索引 0' in page.locator('#ip').inner_text()
  for k,v in [('n','1025'),('seed',''),('n','0')]:
   page.locator('#'+k).fill(v);page.locator('#generate').click();assert not page.locator('#check').inner_text();run(5,'duplicates',0)
  page.locator('#key').fill('');page.locator('#run').click();assert not page.locator('#check').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'extreme fallback actual trace and hit, missing/duplicates/one item, invalid clear, no errors/network/overflow')
 b.close()
