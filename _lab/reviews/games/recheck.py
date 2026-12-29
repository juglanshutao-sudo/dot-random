import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,csv,io,sys
R=Path(__file__).parent/'fixed'
targets=sys.argv[1:] or ['01','04','14']
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for n in targets:
  p=b.new_page(accept_downloads=True,viewport={'width':1280,'height':920});errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.goto((next(R.glob('p'+n+'-*'))/'index.html').as_uri())
  def dl(id):
   with p.expect_download() as d:p.locator(id).click()
   return Path(d.value.path()).read_text()
  out={}
  if n=='01':
    p.locator('#E').fill('1e-320');p.locator('#run').click()
    out['status']=p.locator('#status').inner_text();out['export_disabled']=p.locator('#export').is_disabled();out['metric_cleared']=not p.locator('#metrics').inner_text().strip();assert out['export_disabled'] and out['metric_cleared'],out
    p.locator('#E').fill('200');p.locator('#P').fill('2400');p.locator('#run').click()
    out['valid_again']=p.locator('#export').is_enabled() and not any(x in dl('#export') for x in ['NaN','Infinity']);assert out['valid_again'],out
  elif n=='04':
    p.locator('details summary').click();p.locator('#csv').fill('time_s,position_mm\n0,0\n1e-320,1\n2e-320,2\n3e-320,3\n4e-320,4\n5e-320,5\n6e-320,6');p.locator('#w').select_option('7');p.locator('#import').click()
    out['status']=p.locator('#status').inner_text();out['export_disabled']=p.locator('#export').is_disabled();out['metric_cleared']=not p.locator('#metrics').inner_text().strip();assert out['export_disabled'] and out['metric_cleared'],out
    p.locator('#csv').fill('time_s,position_mm\n0,0\n1,1\n2,4\n4,16\n7,49\n8,64\n9,81');p.locator('#import').click();rows=list(csv.DictReader(io.StringIO(dl('#export'))))
    out['valid_again']=max(abs(float(r['velocity_fit_mm_s'])-2*float(r['time_s'])) for r in rows)<1e-9 and all(r['true_velocity_mm_s']=='' for r in rows);assert out['valid_again'],out
  elif n=='14':
    p.locator('#raw').fill('t,value\n0,1e308\n1,\n2,-1e308');p.locator('#real').click()
    out['status']=p.locator('#msg').inner_text();out['export_disabled']=p.locator('#download').is_disabled();out['metric_cleared']=not p.locator('#metrics').inner_text().strip()
    if not out['export_disabled']:
      data=dl('#download');out['nonfinite']=any(x in data for x in ['NaN','Infinity']);assert not out['nonfinite'],out
    else:assert out['metric_cleared'],out
    p.locator('#raw').fill('t,value\n0,\n1,2\n2,\n4,8\n5,');p.locator('#real').click();rows=list(csv.DictReader(io.StringIO(dl('#download'))))
    out['valid_again']=rows[0]['linear']=='' and rows[-1]['linear']=='' and float(rows[2]['linear'])==4 and 'truth' not in rows[0];assert out['valid_again'],out
  assert not errors,errors
  print(n,json.dumps(out,ensure_ascii=False),'PASS, page errors',errors,flush=True)
  p.close()
 b.close()
