from pathlib import Path
import cmath,math,os,hashlib,csv
from playwright.sync_api import sync_playwright
root=(Path(__file__).resolve().parents[4]/'p52-three-phase')
print('SHA',hashlib.sha256((root/'index.html').read_bytes()).hexdigest())
def near(a,b):assert math.isclose(a,b,abs_tol=1e-7,rel_tol=1e-10),(a,b)
def znear(got,want):near(got['re'],want.real);near(got['im'],want.imag)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1280,'height':950},accept_downloads=True)
 errors=[]; req=[]
 page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:req.append(r.url))
 page.goto((root/'index.html').as_uri())
 for V,R,X,f in [(300,30,40,50),(400,30,-40,60),(0,3,4,10),(10000,0,.001,1000),(10000,1e6,-1e6,.1),(100,20,0,60)]:
  for id,val in [('Vll',V),('R',R),('X',X),('f',f)]: page.locator('#'+id).fill(str(val))
  Z=complex(R,X);a=cmath.exp(-2j*math.pi/3)
  for mode in ['Y','D']:
   page.locator('#mode').select_option(mode);page.locator('#solve').click()
   assert '已解' in page.locator('#status').inner_text()
   arg=dict(Vll=V,R=R,X=X,f=f,mode=mode)
   m=page.evaluate('(arg)=>Model.solve(arg)',arg)
   # Independent positive-sequence construction; branch BA difference not copied.
   # For delta, phase AB leads the A-neutral phasor by 30deg and line A lags AB current by 30deg.
   Vn=V/math.sqrt(3); phaseV=Vn if mode=='Y' else cmath.rect(V,math.pi/6)
   phaseI=phaseV/Z; lineI=phaseI if mode=='Y' else phaseI*cmath.rect(math.sqrt(3),-math.pi/6)
   for i in range(3):
    znear(m['phaseVPh'][i],phaseV*a**i);znear(m['phaseIPh'][i],phaseI*a**i);znear(m['lineIPh'][i],lineI*a**i)
   pow3=3*abs(phaseI)**2*Z
   near(m['phaseV'],abs(phaseV));near(m['phaseI'],abs(phaseI));near(m['lineI'],abs(lineI));near(m['S'],abs(pow3));near(m['P'],pow3.real);near(m['Q'],pow3.imag)
   near(m['pf'],R/abs(Z))
   for point in m['wave']:
    assert abs(point['total']-pow3.real)<=max(1e-7,abs(pow3)*1e-13)
   if V==0:assert m['lineIPh'][0]['angle'] is None
   assert 'NaN' not in page.locator('#voltage').inner_html()
   assert 'NaN' not in page.locator('#wave').inner_html()
   print('PASS sequence oracle',arg)
 page.locator('#Vll').fill('100');page.locator('#R').fill('');assert page.locator('#download').is_disabled();page.locator('#solve').click();assert '参数无效' in page.locator('#status').inner_text()
 page.locator('#R').fill('0');page.locator('#X').fill('0');page.locator('#solve').click();assert '|Z|' in page.locator('#status').inner_text()
 page.locator('#R').fill('30');page.locator('#X').fill('-40');page.locator('#solve').click();assert '超前' in page.locator('#status').inner_text()
 with page.expect_download() as info:page.locator('#download').click()
 rows=list(csv.DictReader(Path(info.value.path()).read_text().splitlines()));assert len(rows)==15
 assert len({(r['kind'],r['index']) for r in rows})==15
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert not errors,errors;assert all(u.startswith(('file:','blob:','data:')) for u in req),req
 print('PASS offline browser / invalid / stale / CSV / mobile')
 b.close()
