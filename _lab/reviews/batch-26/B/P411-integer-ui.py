import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import random
p=next(Path(__file__).resolve().parents[4].glob('p411-*'))
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':844});err=[];req=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((p/'index.html').as_uri())
  rng=random.Random(71);vals=[[48,10,2.5],[10,48,2.5],[10,48,.75]]
  vals += [[rng.randint(10,48),rng.randint(10,48),round(rng.uniform(.75,2.5),4)] for i in range(160)]
  z=q.evaluate("""arr=>arr.map(v=>{for(let [i,k] of ['p','c','k'].entries())document.getElementById(k).value=v[i];document.getElementById('run').click();return window.measurement})""",vals)
  delta=0
  for row in z:
   for m in row['measures']:
    a=row['p']*row['k'];c=(row['c'] if m['mode']=='number' else row['p'])*row['k'];error=max(abs(m['parent']-a),abs(m['child']-c),abs(m['height']-3*c));delta=max(delta,error);assert error<=.08,(row,m)
  q.locator('#p').fill('20.583');q.locator('#c').fill('27.756');q.locator('#k').fill('2.264');q.locator('#run').click();assert q.locator('#results').is_hidden() and '整数' in q.locator('#status').inner_text()
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(w,'PASS 163 independent integer-font random factors ×3; max delta',delta,'old fractional failure now explicitly rejected');q.close()
 b.close()
