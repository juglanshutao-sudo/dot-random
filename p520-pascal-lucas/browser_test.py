import os,math
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':960},accept_downloads=True);err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for prime in [2,3,5,7,11]:
   q.select_option('#prime',str(prime));mx=q.locator('#depth option').count()
   for d in [1,mx]:
    q.select_option('#depth',str(d));N=prime**d;assert q.locator('#canvas').evaluate('(e)=>e.height')==N and str((prime*(prime+1)//2)**d) in q.locator('#summary').inner_text()
    n=N-1;k=n//2;q.fill('#n',str(n));q.fill('#k',str(k));assert not q.locator('#result').inner_text();q.click('#check');assert f'= {math.comb(n,k)%prime} ·' in q.locator('#status').inner_text() and '吻合' in q.locator('#status').inner_text()
    assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.fill('#k','999');q.click('#check');assert not q.locator('#result').inner_text();q.select_option('#prime','3')
  with q.expect_download() as got:q.click('#png')
  assert Path(got.value.path()).read_bytes()[:8]==b'\x89PNG\r\n\x1a\n' and not err
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'5 primes and depths, exact selected residues/counts, stale/invalid/PNG download, no overflow/errors')
 b.close()
