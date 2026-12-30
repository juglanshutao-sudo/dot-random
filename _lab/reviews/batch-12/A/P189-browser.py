import sys,os,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for a,c in [(0,0),(-2**700,2**690),(10**255-1,10**255-1)]:
   page.fill('#a',str(a));page.fill('#b',str(c));assert page.locator('#result').inner_text()=='';page.click('#run');assert page.locator('#result').inner_text()==f'GCD {math.gcd(a,c)}；两法一致：是';assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  page.fill('#a','1e3');page.click('#run');assert page.locator('#result').inner_text()=='' and page.locator('#err').inner_text()
  page.fill('#seed','0');page.select_option('#type','fib');page.click('#generate');assert page.locator('#result').inner_text()=='GCD 1；两法一致：是';assert page.locator('#et tr').count()>20
  page.fill('#seed','');page.click('#generate');assert page.locator('#result').inner_text()=='' and page.locator('#err').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth') and not err and not net,(err,net)
  page.close();print(width,'actual 256 digit/negative/zero, stale clear, invalid, generator and real trace table, offline no error/overflow')
 b.close()
