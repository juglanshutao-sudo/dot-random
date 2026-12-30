import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
from scipy.ndimage import label,generate_binary_structure
import numpy as np
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True)
  pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for x,y,s,t,m in [(1,1,0,'checker',4),(80,80,4294967295,'checker',8),(80,80,0,'checker',4),(80,1,3,'dense',8)]:
   for id,v in [('w',x),('h',y),('seed',s)]:
    pg.locator('#'+id).fill(str(v));assert not pg.locator('#result').inner_text()
   pg.locator('#type').select_option(t);pg.locator('#mode').select_option(str(m));pg.locator('#run').click()
   assert pg.locator('#plot rect').count()==x*y and '一致' in pg.locator('#result').inner_text()
   colors=pg.locator('#plot rect').evaluate_all('(xs)=>xs.map(e=>e.getAttribute("fill"))')
   arr=np.array([c!='#edf4f2' for c in colors]).reshape(y,x)
   labs,num=label(arr,generate_binary_structure(2,1 if m==4 else 2))
   assert 'BFS '+str(num)+' 组' in pg.locator('#result').inner_text()
   for z,c in zip(labs.flat,colors):
    if z:assert c.startswith('hsl(') and abs(float(c.split('(')[1].split()[0])-(z*137.508%360))<1e-8
   assert pg.locator('#table tr').count()==9 and pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#w').fill('');pg.locator('#run').click();assert '空' in pg.locator('#err').inner_text() and not pg.locator('#plot').inner_html()
  assert not errors and not net;print('Chrome',w,'1/80×80/80×1 actual, all cell labels/fills, 4/8 connectivity, stale/invalid/offline PASS')
  ctx.close()
 b.close()
