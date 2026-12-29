import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,csv,io,math
root=Path(__file__).resolve().parents[3]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 t=b.new_page(accept_downloads=True);errors=[];t.on('pageerror',lambda e:errors.append(str(e)))
 t.goto((root/'p14-gap-recovery'/'index.html').as_uri())
 t.locator('#raw').fill('t,value\n0,1e308\n1,\n2,-1e308')
 t.locator('#real').click();assert t.locator('#download').is_disabled();assert '范围' in t.locator('#msg').inner_text()
 bad14=t.locator('#msg').inner_text()
 t.locator('#raw').fill('t,value\n0,1\n1,\n2,3\n3,4\n4,')
 t.locator('#real').click();assert not t.locator('#download').is_disabled()
 with t.expect_download() as d:t.locator('#download').click()
 rows=list(csv.DictReader(io.StringIO(Path(d.value.path()).read_text())));assert rows[1]['linear']=='2' and rows[-1]['local']=='' and all(math.isfinite(float(s)) for r in rows for s in r.values() if s)
 t.goto((root/'p15-table-contract'/'index.html').as_uri())
 t.locator('#csv').fill('x\nabc')
 for k in ['allowExtrra','primaryKey']:
  t.locator('#schema').fill(json.dumps({'fields':[{'name':'x','type':'string'}],k:True}));t.locator('#run').click();assert t.locator('#report').is_disabled() and t.locator('#clean').is_disabled() and k in t.locator('#status').inner_text()
 t.locator('#schema').fill(json.dumps({'fields':[{'name':'x','type':'string'}],'allowExtra':False}));t.locator('#run').click();assert not t.locator('#report').is_disabled()
 assert not errors,errors
 print(json.dumps({'P14_huge':'PASS','P14_status':bad14,'P14_recovered_linear':rows[1]['linear'],'P14_edge_unknown_preserved':True,'P15_unknown_keys':['allowExtrra','primaryKey'],'P15_unknown_keys_rejected':True,'normal_contract_recovered':True,'errors':errors},ensure_ascii=False,indent=2))
 b.close()
