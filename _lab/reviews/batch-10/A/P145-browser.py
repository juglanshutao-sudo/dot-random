import sys,os,csv,math,cmath
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);func={'sin':cmath.sin,'exp':cmath.exp,'poly':lambda z:z*z*z-2*z+1}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  for name,x in [('sin',1.7),('exp',3),('poly',0)]:
   page.locator('#name').select_option(name);page.locator('#x').fill(str(x));assert page.locator('#download').is_disabled();page.locator('#solve').click()
   page.locator('#point').fill('30');assert page.locator('#graph polyline').count()==3
   assert ('是' if x else '否')==page.locator('#stats .stat b').last.inner_text()
   with page.expect_download() as d:page.locator('#download').click()
   rows=list(csv.DictReader(open(d.value.path())));assert len(rows)==30
   for v in rows:
    h=float(v['h']);z=func[name](complex(x,h))
    assert abs(float(v['complex_real'])-z.real)<1e-12*max(1,abs(z.real))
    assert abs(float(v['complex_imag'])-z.imag)<1e-12*max(h,abs(z.imag))
    assert abs(float(v['complex'])-z.imag/h)<1e-12*max(1,abs(z.imag/h))
   if x:assert float(rows[-1]['forward'])==0
  for v in ['', '3.1']:
   page.locator('#x').fill(v);page.locator('#solve').click();assert page.locator('#download').is_disabled() and page.locator('#point').is_disabled()
   page.locator('#x').fill('0');page.locator('#solve').click();assert page.locator('#download').is_enabled()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'actual h=1e-30 collapse vs x0, all3 exports independent cmath, slider/graph, blank/out-of-range, no network/errors/overflow')
 b.close()
