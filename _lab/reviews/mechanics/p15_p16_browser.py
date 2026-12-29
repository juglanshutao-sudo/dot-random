import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parents[3]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 t=b.new_page(viewport={'width':390,'height':844},accept_downloads=True);errs=[];t.on('pageerror',lambda e:errs.append(str(e)))
 t.goto((root/'p15-table-contract'/'index.html').as_uri());assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
 t.locator('#csv').fill('id,note\n01,"one"\n1,"duplicate"\n2,"=test"')
 t.locator('#schema').fill(json.dumps({"fields":[{"name":"id","type":"integer","unique":True},{"name":"note","type":"string"}],"allowExtra":False}))
 t.locator('#run').click()
 with t.expect_download() as d:t.locator('#report').click()
 data=json.loads(Path(d.value.path()).read_text());assert data['badRows']==2
 with t.expect_download() as d:t.locator('#clean').click()
 data2=Path(d.value.path()).read_text();assert "'=test" in data2 and 'duplicate' not in data2
 t.locator('#csv').fill('id,note\n2,x');assert t.locator('#report').is_disabled()
 t.locator('#run').click();assert not t.locator('#report').is_disabled()
 t.goto((root/'p16-text-trail'/'index.html').as_uri());assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
 source='# Test\n电机 motor速度\n\nNo match\n# Second\nMotor encoder'
 t.locator('#corpus').fill(source);t.locator('#query').fill('motor');t.locator('#build').click();assert t.locator('#results article').count()==2
 t.locator('#results input[type=checkbox]').first.check()
 with t.expect_download() as d:t.locator('#export').click()
 old=json.loads(Path(d.value.path()).read_text());assert old['query']=='motor';s=old['selected'][0];assert s['original']=='\n'.join(source.splitlines()[s['lines'][0]-1:s['lines'][1]])
 # Changing query text, before submission, old evidence is still exportable.
 t.locator('#query').fill('encoder')
 stale=not t.locator('#export').is_disabled()
 if stale:
  with t.expect_download() as d:t.locator('#export').click()
  staleQuery=json.loads(Path(d.value.path()).read_text())['query']
 else:staleQuery=None
 t.locator('#queryForm button[type=submit]').click();assert t.locator('#export').is_disabled()
 assert not errs,errs
 print(json.dumps({'p15':'PASS','p16':'PASS actual search, export, new submit clears selection','p16_pre_submit_query_changed_export_enabled':stale,'exported_previous_query':staleQuery,'mobile':True,'pageErrors':errs},ensure_ascii=False,indent=2))
 b.close()
