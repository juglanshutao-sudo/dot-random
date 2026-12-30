import sys,os,json,gzip,itertools
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);rows=json.loads(gzip.decompress((p/'evidence/experiment.json.gz').read_bytes()))
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000);mx=0
  cases=[(r['p'],r['c'],r['k'])for r in rows if r['viewport']==w]+[(10,48,2.5),(48,10,2.5),(48,48,.75),(10,10,.75),(20,28,2.264),(48,10,2.499999),(20,48,1.3333333)]
  for a,b,k in cases:
   # independent assignment event then actual user click; do not trust application window.measurement.
   pg.evaluate("""v=>{for(let [i,k]of ['p','c','k'].entries()){let el=document.getElementById(k);el.value=v[i];el.dispatchEvent(new Event('input',{bubbles:true}));}}""",[a,b,k]);assert pg.locator('#results').is_hidden()
   pg.locator('#run').click()
   for mode in ['number','em','px']:
    x=pg.evaluate("""mode=>{let p=document.getElementById('p-'+mode),c=document.getElementById('c-'+mode);return [+parseFloat(getComputedStyle(p).lineHeight),+parseFloat(getComputedStyle(c).lineHeight),c.getBoundingClientRect().height]}""",mode)
    y=[a*k,(b if mode=='number'else a)*k,3*(b if mode=='number'else a)*k]
    e=max(abs(u-v)for u,v in zip(x,y));mx=max(mx,e);assert e<=.08
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#p').fill('20.583');pg.locator('#c').fill('27.756');pg.locator('#k').fill('2.264');pg.locator('#run').click();assert pg.locator('#results').is_hidden() and '整数' in pg.locator('#status').inner_text()
  pg.locator('#p').fill('20');pg.locator('#c').fill('27.756');pg.locator('#run').click();assert pg.locator('#results').is_hidden() and '整数' in pg.locator('#status').inner_text()
  pg.locator('#p').fill('');pg.locator('#run').click();assert pg.locator('#results').is_hidden()
  assert not errors and not net;print('Chrome',w,len(cases),'actual input/click DOM groups ×3 measured independently incl extreme legal, max abs',mx,'px, stale/invalid/offline PASS')
  ctx.close()
 browser.close()
