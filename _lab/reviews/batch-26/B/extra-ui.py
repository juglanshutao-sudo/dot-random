import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import random,sys
B=Path(__file__).resolve().parent;R=Path(__file__).resolve().parents[4]
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for id in map(int,sys.argv[1:]):
  p=next(R.glob(f'p{id}-*'));lines=[]
  for w in [1440,320]:
   q=b.new_page(offline=True,viewport={'width':w,'height':844});err=[];req=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((p/'index.html').as_uri())
   def fill(k,v):q.locator('#'+k).fill(str(v))
   def click(k):q.locator('#'+k).click()
   def t(k):return q.locator('#'+k).inner_text()
   if id==411:
    rng=random.Random(71);vals=[[48,10,2.5],[10,48,2.5],[10,48,.75]]
    vals += [[round(rng.uniform(10,48),3),round(rng.uniform(10,48),3),round(rng.uniform(.75,2.5),3)] for i in range(60)]
    z=q.evaluate("""arr=>arr.map(v=>{for(let [i,k] of ['p','c','k'].entries())document.getElementById(k).value=v[i];document.getElementById('run').click();return window.measurement})""",vals)
    for row in z:
     for m in row['measures']:
      a=row['p']*row['k'];c=(row['c'] if m['mode']=='number' else row['p'])*row['k'];assert max(abs(m['parent']-a),abs(m['child']-c),abs(m['height']-3*c))<=.08,(row,m)
   elif id==414:
    fill('p','⟂'*100);fill('t','⟂'*500);click('go');assert q.locator('#table tr').count()==602
   elif id==415:
    # root is 99, reverse chain
    fill('p',','.join(map(str,[*range(1,100),-1])));fill('u',0);fill('v',40);click('go');assert 'LCA = 40' in t('result')
   elif id==416:
    fill('a','-'+'9'*30);fill('b','9'*29+'8');fill('c','9'*30);fill('t','-'+'9'*30);click('go');assert 'ax+by='+'9'*30 in t('verify')
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth'),(id,w,q.evaluate('document.documentElement.scrollWidth'))
   assert not err and all(x.startswith(('file:','blob:','about:')) for x in req)
   print(id,w,'maximum input actual UI PASS',flush=True);lines.append(f'{id} {w} maximum input actual UI PASS');q.close()
  (B/f'P{id}-long.log').write_text('\n'.join(lines)+'\n')
 b.close()
