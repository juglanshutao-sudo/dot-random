import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import random,sys,math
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
   if id==426:
    rng=random.Random(87);cases=[]
    for i in range(100):
     a=rng.uniform(15,165);ratio=1/math.sin(math.radians(a)/2);limit=rng.uniform(1,10);wd=rng.uniform(4,30)
     if abs(ratio-limit)>.001:cases.append([a,limit,wd,ratio<=limit])
    z=q.evaluate("""arr=>arr.map(([a,l,w,expected])=>{let v=Model.calc(a,l,w);return nativeTest(v,w,l)===expected})""",cases);assert all(z)
    fill('angle',15);fill('limit',10);fill('width',30)
   elif id==427:
    a=['W'*497+str(i).zfill(3) for i in range(119,-1,-1)];fill('list','\n'.join(a));click('run');assert q.locator('#collator li').count()==120 and q.locator('#lex li').count()==120
   elif id==431:
    n=100;last=math.comb(2*n,n)//(n+1)-1;fill('n',n);fill('r',last);click('unrank');assert '()'*100 in t('result')
   elif id==432:
    fill('n',40);rows=[''.join(str(int(i==j)) for j in range(40))+'1' for i in range(40)]+['0'*40+'0']*19+['0'*40+'1'];fill('rows','\n'.join(rows));click('go');assert '无解' in t('result')
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth'),(id,w,q.evaluate('document.documentElement.scrollWidth'))
   assert not err and all(x.startswith(('file:','blob:','about:')) for x in req)
   print(id,w,'maximum input actual UI PASS',flush=True);lines.append(f'{id} {w} maximum input actual UI PASS');q.close()
  (B/f'P{id}-long.log').write_text('\n'.join(lines)+'\n')
 b.close()
