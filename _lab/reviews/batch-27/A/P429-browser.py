import sys,os,json,gzip
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);rows=json.loads(gzip.decompress((p/'evidence/experiment.json.gz').read_bytes()))
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for g in [rows[i] for i in range(0,len(rows),9)]:
   for id,v in [('n',g['n']),('w',g['w']),('seed',g['seed'])]:pg.locator('#'+id).fill(str(v))
   pg.locator('#mode').select_option(g['m']);pg.locator('#go').click()
   s=pg.locator('#result').inner_text();assert 'Greedy '+str(len(g['greedy']['bytes']))+' B，'+str(g['greedy']['scans']) in s
   assert 'Lazy '+str(len(g['lazy']['bytes']))+' B，'+str(g['lazy']['scans']) in s
   for j,k in enumerate(('greedy','lazy')):
    got=pg.locator('#table table').nth(j).locator('tr').all_text_contents()[1:]
    expected=[str(t['i'])+('引用' if t['type'] else ('延后字面' if t['lazy'] else '字面'))+str(t['d'] if t['type'] else t['v'])+str(t['len'] if t['type'] else 1) for t in g[k]['tokens']]
    assert got==expected
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  for id,v in [('n',2048),('w',255),('seed',4294967295)]:pg.locator('#'+id).fill(str(v))
  pg.locator('#go').click();assert '回环通过' in pg.locator('#result').inner_text()
  assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#n').fill('');assert not pg.locator('#result').inner_text();pg.locator('#go').click();assert '不能为空' in pg.locator('#err').inner_text()
  pg.locator('#n').fill('0');pg.locator('#go').click();assert '原始 0 B' in pg.locator('#result').inner_text()
  assert not errors and not net;print('Chrome',w,'18 representative whole token tables, max n/w/seed, zero and stale/blank reject, no overflow/offline PASS');ctx.close()
 browser.close()
