import sys,json,os
from pathlib import Path
from functools import lru_cache
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);levels=json.loads((p/'a-levels.json').read_text())
def legal(s,t):return [(a,a+(4 if t=='V' else 1)) for a in range(16) if (a//4<3 if t=='V' else a%4<3) and a not in s and a+(4 if t=='V' else 1) not in s]
@lru_cache(None)
def winning(s,t):return any(not winning(s|frozenset(move),'H' if t=='V' else 'V') for move in legal(s,t))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True)
  pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for i,mask in enumerate(levels):
   pg.locator('#level').select_option(index=i)
   s=frozenset(j for j in range(16) if mask&(1<<j));t='V'
   first=legal(s,t)[0];pg.locator(f'[data-i="{first[0]}"]').click();pg.locator('#undo').click()
   while True:
    m=legal(s,t)
    dom=list(map(int,pg.locator('[data-i].legal').evaluate_all('(xs)=>xs.map(e=>e.dataset.i)')))
    assert dom==[x[0] for x in m]
    if not m:
     assert ('横方' if t=='V' else '竖方')+'获胜' in pg.locator('#status').inner_text();break
    invalid=next(j for j in range(16) if j not in dom);pg.locator(f'[data-i="{invalid}"]').click();assert '不能' in pg.locator('#status').inner_text()
    pg.locator('#hint').click()
    good=[x for x in m if not winning(s|frozenset(x),'H' if t=='V' else 'V')]
    move=(good or m)[0]
    assert int(pg.locator('[data-i].hint').get_attribute('data-i'))==move[0]
    assert ('理论可胜' if good else '理论必败') in pg.locator('#analysis').inner_text()
    pg.locator(f'[data-i="{move[0]}"]').click();s=s|frozenset(move);t='H' if t=='V' else 'V'
    assert pg.evaluate('document.documentElement.scrollWidth')<=w
  assert not errors and not net;print('Chrome',w,'all 4 actual complete minimax games, every legal move, invalid, hint, undo, wins, offline PASS')
  ctx.close()
 b.close()
