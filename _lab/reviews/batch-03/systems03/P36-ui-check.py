from pathlib import Path
from playwright.sync_api import sync_playwright
import os,hashlib,json,math,csv,io,sys
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path.cwd()
print('Entry SHA',hashlib.sha256((root/'index.html').read_bytes()).hexdigest())
if len(sys.argv)>2:assert hashlib.sha256((root/'index.html').read_bytes()).hexdigest()==sys.argv[2]
# independent test circuits: non-ground V source and two current branches.
net='Vb,V,A,B,6\nR1,R,A,0,4\nR2,R,B,0,2\nI1,I,0,B,1\nI2,I,A,0,0.5'
# Supernode: A−B=6; A/4 + B/2 + 0.5−1=0.
# A=14/3, B=−4/3; Vb current=-A/4−0.5=−5/3.
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w,h,name in [(320,844,'mobile'),(1440,1000,'desktop')]:
  p=b.new_page(viewport={'width':w,'height':h},accept_downloads=True,offline=True);errs=[];req=[];p.on('pageerror',lambda e:errs.append(str(e)));p.on('request',lambda r:req.append(r.url))
  p.goto((root/'index.html').as_uri())
  p.locator('#net').fill(net)
  assert p.locator('#download').is_disabled() and not p.locator('#branches tr').count() and p.locator('#node-select').is_disabled()
  p.locator('#solve').click();assert p.locator('#download').is_enabled()
  # get displayed table exact via DOM; download precise branch values
  nodes={t.locator('td').first.inner_text():float(t.locator('td').last.inner_text()) for t in p.locator('#nodes tr').all()}
  assert math.isclose(nodes['A'],14/3,abs_tol=1e-5) and math.isclose(nodes['B'],-4/3,abs_tol=1e-5),nodes
  with p.expect_download() as d:p.locator('#download').click()
  x=list(csv.DictReader(io.StringIO(Path(d.value.path()).read_text())));assert len(x)==5
  assert math.isclose(float(x[0]['I_A']),-5/3,abs_tol=1e-9),x[0]
  assert abs(sum(float(r['P_W']) for r in x))<1e-10
  p.locator('#node-select').select_option('A');assert 'ΣI_out' in p.locator('#kcl').inner_text()
  assert p.locator('#mat-body tr').count()==3
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth')
  p.screenshot(path='P36-'+name+'.png',full_page=True)
  for bad,marker in [('R,R,A,0,', '不为空'),('I1,I,A,0,1', '浮接'),('V1,V,A,0,1\nV2,V,A,0,1','奇异'),('V1,V,A,0,1\nV2,V,A,0,2','奇异')]:
   p.locator('#net').fill(bad);p.locator('#solve').click();assert marker in p.locator('#status').inner_text(),p.locator('#status').inner_text();assert not p.locator('#branches tr').count();assert p.locator('#download').is_disabled()
  p.get_by_role('button',name='混合源').click();assert p.locator('#branches tr').count()==6
  assert not errs and all(u.startswith(('file:','blob:','data:')) for u in req),(errs,req)
  print(name,w,'offline: supernode/CSV/power/KCL/MNA/stale/invalid/floating/conflict/redundant/recovery no errors PASS')
 b.close()
