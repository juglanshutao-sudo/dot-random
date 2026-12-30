from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json,itertools
p=Path(__file__).parent
out=[]
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900})
  for v in itertools.product([12,20,32],[10,24,48],[.75,1.25,1.8,2.5]):
   row=q.evaluate('''v=>{for(let [i,k] of ['p','c','k'].entries())document.getElementById(k).value=v[i];document.getElementById('run').click();return window.measurement}''',v)
   assert row and all(m['error']<=.08 for m in row['measures']),row;row['viewport']=w;out.append(row)
  q.locator('#p').fill('16');q.locator('#c').fill('32');q.locator('#k').fill('1.5');q.locator('#run').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True,timeout=120000)
 q.locator('#p').fill('20.583');q.locator('#c').fill('27.756');q.locator('#k').fill('2.264');q.locator('#run').click();assert q.locator('#results').is_hidden() and '整数' in q.locator('#status').inner_text()
 q.locator('#p').fill('');assert q.locator('#results').is_hidden() and q.evaluate('window.measurement===null');q.locator('#run').click();assert q.locator('#results').is_hidden()
 assert not err and all(x.startswith('file:') for x in req);b.close()
(p/'evidence/experiment.json').write_text(json.dumps(out,separators=(',',':')))
print(f'PASS {len(out)} actual two-width UI groups ×3 CSS modes; measurements recorded; stale invalid')
