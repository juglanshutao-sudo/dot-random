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
  def run(t,s):
   page.locator('#text').fill(t);page.locator('#pattern').fill(s)
   assert not page.locator('#metrics').inner_text()
   page.locator('#run').click()
  run('🐱a🐱a🐱','🐱a🐱')
  assert page.locator('#positions').inner_text()=='0, 2'
  assert page.locator('#marked span.hit').count()==5
  assert page.locator('#prefix').inner_text()=='🐱:0 | a:0 | 🐱:1'
  run('abc','');assert not page.locator('#positions').inner_text() and page.locator('#err').inner_text()
  run('','x');assert page.locator('#positions').inner_text()=='无匹配'
  run('a'*20000,'a'*500)
  assert len(page.locator('#positions').inner_text().split(', '))==19501
  assert page.locator('#marked span').count()==2000
  page.locator('#seed').fill('0');page.locator('#type').select_option('repeat');page.locator('#generate').click()
  assert page.locator('#text').input_value()=='a'*1000
  assert page.locator('#positions').inner_text()=='无匹配'
  page.locator('#seed').fill('');page.locator('#generate').click();assert not page.locator('#metrics').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'Unicode overlap, empty text/pattern, max bounds, seeded generation, no network/error/overflow')
 b.close()
