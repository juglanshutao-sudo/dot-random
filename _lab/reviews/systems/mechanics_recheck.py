"""Independent targeted browser recheck following V2/V3 author fixes; writes no source files."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import json
ROOT=Path(__file__).resolve().parents[3]
dirs={p.name[:3]:p for p in ROOT.glob('p0[1-4]-*')}
summary={}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for slot,field,value,button in [('p01','P','3','run'),('p02','a','70','run'),('p03','csv','hours,rpm,load_kn\n1,100,2','run'),('p04','freq','6','demo')]:
  page=b.new_page(viewport={'width':1280,'height':850},accept_downloads=True)
  errors=[]
  page.on('pageerror',lambda x:errors.append(str(x)))
  page.goto((dirs[slot]/'index.html').as_uri())
  page.wait_for_function("document.querySelector('#metrics').innerText.length>5")
  before=page.locator('#metrics').inner_text()
  page.locator('#'+field).fill(value)
  assert page.locator('#export').is_disabled(),(slot,'export active on stale inputs',page.locator('#status').inner_text())
  if slot=='p02': assert page.locator('#play').is_disabled() or '暂停' not in page.locator('#play').inner_text()
  stale_status=page.locator('#status').inner_text()
  page.locator('#'+button).click()
  assert page.locator('#export').is_enabled(),(slot,page.locator('#status').inner_text())
  with page.expect_download() as d:
   page.locator('#export').click()
  output=Path(d.value.path()).read_text()
  if slot=='p03': assert len(output.splitlines())==2,output
  if slot=='p02':
   for f,v in [('d','100'),('a','100'),('b','80'),('c','90'),('angle','0')]:page.locator('#'+f).fill(v)
   page.locator('#run').click()
   assert '不能闭合' in page.locator('#status').inner_text(),page.locator('#status').inner_text()
   page.locator('#c').fill('80');page.locator('#run').click()
   assert '同心' in page.locator('#status').inner_text(),page.locator('#status').inner_text()
  assert not errors,errors
  summary[slot]={'stale_status':stale_status,'download_lines':len(output.splitlines()),'page_errors':errors,'result':'PASS'}
  page.close()
 b.close()
print(json.dumps(summary,ensure_ascii=False,indent=2))
