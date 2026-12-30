import os,pathlib,json,gzip,hashlib,csv,io
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((root/'index.html').as_uri())
  assert page.locator('#out').is_visible()
  page.locator('#data').fill('[["a,b","汉字"],["a\\nb",""]]');assert page.locator('#out').is_hidden()
  page.locator('#compare').click();assert page.locator('#out').is_visible()
  assert page.locator('#csv').inner_text().startswith('"a,b",汉字')
  page.locator('#data').fill('[["=9"]]');page.locator('#compare').click();assert page.locator('#out').is_hidden()
  page.locator('#rows').fill('0');page.locator('#gen').click();assert page.locator('#out').is_hidden()
  page.locator('#rows').fill('10');page.locator('#gen').click();page.locator('#compare').click();assert page.locator('#out').is_visible()
  page.locator('#experiment').click();all_data=page.evaluate('experiment()');assert len(all_data)==108
  for r in all_data:
   assert r['csvBytes']==len(r['csv'].encode('utf8'));assert r['jsonBytes']==len(r['json'].encode('utf8'))
   assert list(csv.reader(io.StringIO(r['csv'],newline=''),strict=True))==r['table']
   assert json.loads(r['json'])==r['table']
  if w==1440:
   raw=json.dumps({'browser':b.version,'samples':all_data},ensure_ascii=False,separators=(',',':')).encode();(root/'evidence/experiment.json.gz').write_bytes(gzip.compress(raw,mtime=0));(root/'evidence/experiment.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors,errors
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 b.close()
print('Both widths: 216 native UTF-8 comparisons verified with independent Python csv/json decoders; no overflow, stale results cleared, valid/invalid input checks PASS')
