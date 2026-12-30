import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  q=b.new_page(viewport={'width':w,'height':920});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  assert q.locator('.piece').count()==20;q.click('[data-i="15"]');assert q.locator('.legal').count()==2;q.click('[data-i="14"]');assert q.locator('#log li').count()==0
  q.click('[data-i="10"]');assert q.locator('#log li').count()==1;q.click('#undo');assert q.locator('#log li').count()==0
  # independent move generation via visible button aria labels, play deterministic first legal increasingly forward 
  for k in range(60):
   status=q.locator('#status').inner_text()
   if '获胜' in status:break
   turn=1 if '碧绿方行动' in status else -1
   labels=q.locator('.cell').evaluate_all('(els)=>els.map(e=>e.getAttribute("aria-label"))');board=[1 if '碧绿' in s else -1 if '深灰' in s else 0 for s in labels];moves=[]
   for i,pawn in enumerate(board):
    if pawn!=turn:continue
    for j,occ in enumerate(board):
     if j//5==i//5-turn and abs(j%5-i%5)<=1 and occ!=turn and (j%5!=i%5 or occ==0):moves.append((i,j))
   assert moves
   i,j=sorted(moves,key=lambda ij:(board[ij[1]]!=-turn,ij[1]*turn))[0]
   # toggle selected if necessary
   if q.locator(f'[data-i="{i}"]').evaluate('(e)=>e.classList.contains("selected")')==False:q.click(f'[data-i="{i}"]')
   assert q.locator(f'[data-i="{j}"]').evaluate('(e)=>e.classList.contains("legal")');q.click(f'[data-i="{j}"]')
  assert '获胜' in q.locator('#status').inner_text();assert k<60;before=q.locator('#log li').count();q.click('#undo');assert '行动' in q.locator('#status').inner_text() and q.locator('#log li').count()==before-1
  q.click('#reset');q.click('[data-i="17"]');assert q.locator('.legal').count()==3
  assert not errs and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'full game',k,'plies, legal highlight, invalid rejected, terminal undo, reset, zero overflow')
 b.close()
