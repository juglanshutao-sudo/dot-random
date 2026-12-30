from pathlib import Path
import math, cmath, os, hashlib
from playwright.sync_api import sync_playwright
root=(Path(__file__).resolve().parents[4]/'p51-rlc-response')
print('SHA',hashlib.sha256((root/'index.html').read_bytes()).hexdigest())
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
 requests=[]; errs=[]
 page.on('request',lambda r:requests.append(r.url));page.on('pageerror',lambda e:errs.append(str(e)))
 page.goto((root/'index.html').as_uri())
 def near(a,b):assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-8),(a,b)
 for R,Lm,Cu,V,f in [(10,100,10,12,300),(20,1,10,3,20),(1,10,100,0,100),(1e5,.001,.001,1000,1e8),(.01,10000,.001,50,1999)]:
  arg=dict(R=R,Lm=Lm,Cu=Cu,V=V)
  for id,val in {**arg,'f':f}.items():page.locator('#'+id).fill(str(val))
  page.locator('#run').click()
  assert '已计算' in page.locator('#status').inner_text(),page.locator('#status').inner_text()
  a=page.evaluate('([p,f])=>[Model.constants(p),Model.at(p,f)]',[arg,f])
  c,r=a; L=Lm*.001; C=Cu*1e-6; w=2*math.pi*f
  Z=R+1j*w*L+1/(1j*w*C); I=V/Z
  near(r['I'],abs(I));near(r['phaseI'],-math.degrees(cmath.phase(Z)));near(r['VR'],abs(I*R));near(r['VL'],abs(I*1j*w*L));near(r['VC'],abs(I/(1j*w*C)))
  S=V*I.conjugate();near(r['P'],S.real);near(r['Qvar'],S.imag)
  for k in ['f1','f2']:
   wb=2*math.pi*c[k]; z=R+1j*wb*L+1/(1j*wb*C)
   near(abs(z),math.sqrt(2)*R)
  near(c['f2']-c['f1'],R/(2*math.pi*L))
  print('PASS complex oracle',arg,f)
 page.locator('#R').fill('');assert page.locator('#download').is_disabled();page.locator('#run').click();assert '参数无效' in page.locator('#status').inner_text()
 page.locator('#R').fill('100');page.locator('#f0').click();assert '已计算' in page.locator('#status').inner_text()
 with page.expect_download() as info:page.locator('#download').click()
 assert len(Path(info.value.path()).read_text().splitlines())>200
 page.set_viewport_size({'width':390,'height':844})
 assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
 assert not errs,errs; assert all(r.startswith(('file:','blob:','data:')) for r in requests),requests
 print('PASS browser/offline/invalid/download/mobile')
 b.close()
