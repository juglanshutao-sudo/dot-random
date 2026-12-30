import os,sys,json,gzip,itertools
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);d=json.loads(gzip.decompress((p/'evidence/experiment.json.gz').read_bytes()))
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  nr=0;npairs=0
  for g in [g for g in d['rows'] if g['w']==w]:
   a=g['items'];n=len(a)
   m=pg.evaluate('''g=>{const c=new Intl.Collator(g.loc,{numeric:g.numeric,sensitivity:g.sensitivity,usage:'sort'});return g.items.map(a=>g.items.map(b=>Math.sign(c.compare(a,b))))}''',g)
   assert m==g['pairs']
   pg.locator('#list').fill('\n'.join(a));pg.locator('#locale').select_option(g['loc']);pg.locator('#numeric').set_checked(g['numeric']);pg.locator('#sensitivity').select_option(g['sensitivity']);pg.locator('#run').click()
   for k,o in [('lex',g['lex']),('collator',g['order'])]:assert pg.locator('#'+k+' li').all_text_contents()==[a[i]+'  (#'+str(i+1)+')' for i in o]
   assert '逆序对 '+str(g['inversions'])+' · 相等对 '+str(g['equal']) in pg.locator('#status').inner_text()
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
   nr+=1;npairs+=n*n
  a=['x'*495+str(i).zfill(5) for i in range(120)];pg.locator('#list').fill('\n'.join(a));pg.locator('#run').click();assert pg.locator('#collator li').count()==120
  assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#list').fill('x'*501);assert pg.locator('#results').is_hidden();pg.locator('#run').click();assert pg.locator('#results').is_hidden()
  assert not errors and not net
  print('Chrome',w,'all',nr,'groups',npairs,'independent actual Intl comparisons and actual UI lists, max input/no overflow, invalid/stale/offline PASS');ctx.close()
 browser.close()
