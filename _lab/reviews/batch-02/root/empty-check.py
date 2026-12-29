import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parents[4];configs={
'P17':('v0','run','export','0'), 'P18':('lower','run','export','0'), 'P19':('minCenter','run','export','0'), 'P20':('x','run','export','0'),
'P23':('seed','run','csv','0'),'P24':('seed',None,'exportSVG','0'),'P27':('seed','experiment','exportExperiment','0')}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox']);page=b.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 for id in sys.argv[1:]:
  f,run,exp,valid=configs[id];path=next(base.glob(id.lower()+'-*'))/'index.html';page.goto(path.as_uri());page.fill('#'+f,'')
  if run:page.click('#'+run)
  assert page.locator('#'+exp).is_disabled(),f'{id} empty field export must be disabled';page.fill('#'+f,valid)
  if run:page.click('#'+run)
  # For P18 and P19 some valid parameter choices may produce no solution; export must nevertheless exist for default examples.
  assert not page.locator('#'+exp).is_disabled(),f'{id} explicit zero is valid in this default example'
  print(id,'empty rejected, explicit zero accepted; no stale export',flush=True)
 assert not errors,errors;b.close()
