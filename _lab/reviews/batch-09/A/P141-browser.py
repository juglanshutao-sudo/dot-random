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
  def run(n,seed,k):
   page.locator('#n').select_option(str(n));page.locator('#seed').fill(str(seed));page.locator('#type').select_option(k)
   assert not page.locator('#linear').inner_text();page.locator('#run').click()
  run(32,0,'collision')
  assert page.locator('#linear .slot').count()==page.locator('#chain .slot').count()==32
  assert '线性 528/528/1024；拉链 496/528/1024' in page.locator('#metrics').inner_text()
  page.locator('#key').fill('-1');page.locator('#find').click()
  assert '未中 32次' in page.locator('#op').inner_text()
  assert page.locator('#linear .highlight').count()==32
  page.locator('#insert').click();assert '满表失败 32次' in page.locator('#op').inner_text() and '新插入' in page.locator('#op').inner_text()
  page.locator('#find').click();assert '线性 未中' in page.locator('#op').inner_text() and '拉链 命中' in page.locator('#op').inner_text()
  page.locator('#insert').click();assert '重复' in page.locator('#op').inner_text()
  run(8,0,'spread');page.locator('#key').fill('');page.locator('#find').click();assert '请输入整数' in page.locator('#err').inner_text()
  for k,v in [('seed',''),('seed','-1'),('seed','4294967296')]:
   page.locator('#'+k).fill(v);page.locator('#run').click();assert not page.locator('#linear').inner_text();run(8,0,'spread')
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'full collision actual 32 buckets, exact aggregate, failed linear insert vs chain succeeds, duplicates/negative/empty, no network/errors/overflow')
 b.close()
