import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for seed,kind,budget in [(0,'en',0),(4294967295,'mixed',48),(0,'zh',48),(3,'en',24)]:
   for id,v in [('seed',seed),('budget',budget)]:pg.locator('#'+id).fill(str(v));assert pg.locator('#result').is_hidden() and pg.locator('#download').is_disabled()
   pg.locator('#profile').select_option(kind);pg.locator('#run').click()
   with pg.expect_download() as d:pg.locator('#download').click()
   z=json.loads(Path(d.value.path()).read_text());assert z['seed']==seed and z['budget']==budget and z['profile']==kind
   vocab={i:bytes([i])for i in range(256)}
   for a,b,i,_ in z['merges']:vocab[i]=vocab[a]+vocab[b]
   for side in ['train','heldout']:
    assert [b''.join(vocab[i]for i in q).decode()for q in z[side+'Tokens']]==z[side]
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#budget').fill('');pg.locator('#run').click();assert pg.locator('#result').is_hidden() and pg.locator('#download').is_disabled()
  assert not errors and not net;print('Chrome',w,'4 actual exports, seedmax/budget48/0/multilingual, all tokens independently decode, stale/invalid/offline PASS')
  ctx.close()
 browser.close()
