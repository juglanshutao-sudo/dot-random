import os, json, csv, io
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path.cwd();kind=p.name[:3]
configs={'p17':(['R','C','v0'],{'v0':'0'}),'p18':(['seed','lower','upper','n'],{'seed':'0','lower':'0','upper':'0'}),'p19':(['target','mod','minTeeth','maxTeeth','minCenter','maxCenter','maxError','inputRPM'],{'minCenter':'0','maxError':'0','inputRPM':'0'}),'p20':(['l1','l2','x','y','q1','q2'],{'x':'0','y':'0','q1':'0','q2':'0'})}
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=os.environ.get("CHROME_BIN"),args=["--no-sandbox"])
 page=b.new_page(viewport={"width":1280,"height":1000},accept_downloads=True)
 errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
 def fresh():
  page.goto((p/'index.html').as_uri()); assert page.locator('#export').is_enabled()
  if kind=='p20':page.locator('summary').click()
 def reject(action):
  page.click('#'+action)
  assert page.locator('#export').is_disabled(),(kind,action)
  assert page.locator('#status').get_attribute('data-error') is not None,(kind,action)
  assert page.locator('#metrics').inner_html()==''
 ids,zeros=configs[kind]
 for id in ids:
  fresh()
  el=page.locator('#'+id)
  if id=='n':el.evaluate("(e)=>{e.selectedIndex=-1;e.dispatchEvent(new Event('input'))}")
  else:el.fill('')
  reject('fk' if id in ('q1','q2') else 'run')
  print('empty rejected',id)
 if kind=='p20':
  fresh();page.locator('#l1').fill('');reject('outer');print('empty rejected on outer preset')
 fresh()
 if kind=='p19':page.click('#preset')
 if kind=='p20':
  # x=y=0 not physically reachable for unequal lengths; valid result nonetheless.
  page.locator('#l1').fill('100');page.locator('#l2').fill('100')
 for id,v in zeros.items():page.locator('#'+id).fill(v)
 page.click('#run')
 assert page.locator('#status').get_attribute('data-error') is None
 if kind=='p20':page.click('#fk')
 assert page.locator('#status').get_attribute('data-error') is None and page.locator('#export').is_enabled()
 with page.expect_download() as dl:page.click('#export')
 data=list(csv.DictReader(io.StringIO(Path(dl.value.path()).read_text())))
 assert data and 'NaN' not in str(data) and 'Infinity' not in str(data)
 if kind=='p17': assert float(data[0]['vc_v'])==0
 if kind=='p19': assert all(float(r['driven_rpm_magnitude'])==0 and float(r['relative_error_percent'])==0 for r in data)
 assert not errs,errs
 print(json.dumps({'kind':kind,'empty_rejected':ids,'explicit_zero_accepted':list(zeros),'rows':len(data),'pageErrors':errs,'result':'PASS'}))
 b.close()
