import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  q=b.new_page(viewport={'width':w,'height':950});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  assert q.locator('.legal').count()==4;q.click('[data-i="1"]');assert q.locator('#log li').count()==0;q.click('[data-i="14"]');assert q.locator('.piece').count()==35 and q.locator('.legal').count()==4;q.click('#undo');assert q.locator('.piece').count()==36
  q.click('[data-i="14"]');q.click('[data-i="13"]');assert q.locator('.piece').count()==34
  for k in range(35):
   status=q.locator('#status').inner_text()
   if '获胜' in status:break
   turn=1 if '黑石行动' in status else -1
   labels=q.locator('.cell').evaluate_all('(es)=>es.map(e=>e.getAttribute("aria-label"))');arr=[1 if '黑石' in x else -1 if '白石' in x else 0 for x in labels]
   ref=[]
   for i,v in enumerate(arr):
    if v!=turn:continue
    for j,occ in enumerate(arr):
     dx=j%6-i%6;dy=j//6-i//6
     if dx and dy or not(dx or dy) or abs(dx+dy)%2:continue
     step=(int(dx>0)-int(dx<0))+6*(int(dy>0)-int(dy<0));d=abs(dx+dy)
     if all(arr[i+(k+1)*step]==(-turn if k%2==0 else 0) for k in range(d)):ref.append((i,j,d//2))
   assert ref
   i,j,d=max(ref,key=lambda x:x[2]);n=q.locator('.piece').count();q.click(f'[data-i="{i}"]');assert q.locator(f'[data-i="{j}"]').evaluate('(e)=>e.classList.contains("legal")');q.click(f'[data-i="{j}"]');assert q.locator('.piece').count()==n-d
  assert '获胜' in q.locator('#status').inner_text();q.click('#undo');assert '行动' in q.locator('#status').inner_text();q.click('#reset');q.click('[data-i="14"]');q.click('[data-i="13"]')
  assert not err and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'complete game',k,'capture turns, opening/undo/terminal, exact capture counts and no overflow/errors')
 b.close()
