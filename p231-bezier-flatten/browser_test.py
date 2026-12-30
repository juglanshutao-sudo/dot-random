from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json,math,gzip
p=Path(__file__).parent;rows=[]
for i in range(1,11):rows.extend(json.loads(gzip.decompress((p/'evidence'/f'raw-{i}.json.gz').read_bytes())))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for i in [0,6,12,15,18,21,29]:
   a.locator('#case').select_option(str(i+1));r=rows[i]
   for id,k in [('fm','Fixed'),('am','Adaptive')]:
    for f in ['max','rms']:assert math.isclose(float(a.locator(f'#{id} [data-k="{f}"]').inner_text()),r[f+k],rel_tol=6e-6,abs_tol=1e-12)
    assert int(a.locator(f'#{id} [data-k=segments]').inner_text())==len(r[k.lower()])-1
  with a.expect_download() as dl:a.locator('#export').click()
  assert Path(dl.value.path()).read_bytes()==(p/'evidence/experiment.csv').read_bytes()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS degenerate/curved samples, exact stats export, actual geometry')
 b.close()
