import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':940});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  q.click('[data-i="21"]');q.click('[data-i="6"]');assert '封锁格' in q.locator('#status').inner_text();q.click('#cancel');assert '移动目标' in q.locator('#status').inner_text() and q.locator('[data-i="21"] .piece').count()==1
  q.click('[data-i="21"]');q.click('[data-i="6"]');q.click('[data-i="21"]');assert q.locator('.stone').count()==1 and q.locator('#log li').count()==1;q.click('#undo');assert q.locator('.stone').count()==0
  def arr():return [1 if '浅绿' in x else -1 if '深蓝' in x else 2 if '封锁' in x else 0 for x in q.locator('.cell').evaluate_all('(els)=>els.map(e=>e.getAttribute("aria-label"))')]
  def targets(b,i):
   out=[]
   for j,v in enumerate(b):
    if v:continue
    dx=j%5-i%5;dy=j//5-i//5
    if dx and dy and abs(dx)!=abs(dy):continue
    d=max(abs(dx),abs(dy));s=int(dx>0)-int(dx<0)+5*(int(dy>0)-int(dy<0))
    if all(b[i+s*k]==0 for k in range(1,d+1)):out.append(j)
   return out
  for k in range(22):
   status=q.locator('#status').inner_text()
   if '获胜' in status:break
   t=1 if '浅绿' in status else -1;m=arr()
   i=next(i for i,v in enumerate(m) if v==t and targets(m,i));j=targets(m,i)[0];q.click(f'[data-i="{i}"]');assert q.locator(f'[data-i="{j}"]').evaluate('(e)=>e.classList.contains("legal")');q.click(f'[data-i="{j}"]');m=arr();a=targets(m,j)[0];assert q.locator(f'[data-i="{a}"]').evaluate('(e)=>e.classList.contains("legal")');q.click(f'[data-i="{a}"]');assert q.locator('.stone').count()==k+1
  assert '获胜' in q.locator('#status').inner_text();q.click('#undo');assert '获胜' not in q.locator('#status').inner_text();q.click('#reset');q.click('[data-i="21"]');q.click('[data-i="6"]')
  assert not err and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'complete game',k,'turns, pending cancel, origin block, full turn undo, no overflow/errors')
 b.close()
