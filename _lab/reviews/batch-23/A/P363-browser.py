import sys,os,json,codecs
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for s,size,tail,seed in [('中A🙂é',1,0,''),('\ufeff🙂',1,3,'0'),('🙂'*2000,32,1,'4294967295'),('A'*4000,1,0,'0')]:
   pg.locator('#text').evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new InputEvent("input",{bubbles:true,inputType:"insertFromPaste"}))}',s)
   assert pg.locator('#result').is_hidden() and pg.locator('#download').is_disabled()
   for id,v in [('size',size),('tail',tail),('seed',seed)]:pg.locator('#'+id).fill(str(v))
   pg.locator('#run').click()
   with pg.expect_download()as d:pg.locator('#download').click()
   z=json.loads(Path(d.value.path()).read_text());raw=s.encode();raw=raw[:-tail]if tail else raw
   chunks=list(map(bytes,z['chunks']));assert b''.join(chunks)==raw
   assert z['stream']==raw.decode('utf8','replace') and z['separate']==''.join(c.decode('utf8','replace')for c in chunks)
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#size').fill('');pg.locator('#run').click();assert pg.locator('#result').is_hidden() and pg.locator('#download').is_disabled()
  assert not errors and not net;print('Chrome',w,'4 actual exports incl 4000UTF16 max/long unbroken/BOM/fatal/tail, stale/invalid/offline PASS')
  ctx.close()
 browser.close()
