import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
def press(b,n,i):
 return [v ^ (abs(j//n-i//n)+abs(j%n-i%n)<=1) for j,v in enumerate(b)]
def minimum(b,n):
 best=n*n+1
 for mask in range(1<<n):
  a=b[:];count=0
  for j in range(n):
   if mask>>j&1:a=press(a,n,j);count+=1
  for i in range(n*n-n):
   if a[i]:a=press(a,n,i+n);count+=1
  if not any(a):best=min(best,count)
 return best
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=browser.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  cells=page.locator('#board button')
  board=lambda: cells.evaluate_all("els=>els.map(e=>+(e.getAttribute('aria-pressed')==='true'))")
  for level,n in enumerate((3,4,5,6)):
   page.locator('#level').select_option(str(level))
   b0=board();before=minimum(b0,n)
   assert before in (3,5,8,13)
   cells.nth(0).click();assert board()==press(b0,n,0)
   page.locator('#undo').click();assert board()==b0
   while any(board()):
    old=board();steps=minimum(old,n)
    page.locator('#hint').click()
    h=page.locator('#board button.hint');j=int(h.get_attribute('data-i'))
    h.click();assert board()==press(old,n,j);assert minimum(board(),n)==steps-1
   assert '全灭' in page.locator('#status').inner_text()
   assert page.locator('#hint').is_disabled()
   page.locator('#reset').click();assert board()==b0
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'four real click/hint solutions + undo/reset, no errors/network/overflow')
 browser.close()
