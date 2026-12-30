from pathlib import Path
import os,math,hashlib
from playwright.sync_api import sync_playwright
root=(Path(__file__).resolve().parents[4]/'p50-open-belt')
print('SHA',hashlib.sha256((root/'index.html').read_bytes()).hexdigest())
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
 requests=[]; errs=[]
 page.on('request',lambda r:requests.append(r.url));page.on('pageerror',lambda e:errs.append(str(e)))
 page.goto((root/'index.html').as_uri())
 for D1,D2,C,n in [(20,90,60,1700),(90,20,60,1700),(120,120,121,0),(2,1000,502,1234),(100,200,100000,50)]:
  for id,val in [('d1',D1),('d2',D2),('C',C),('n1',n)]:page.locator('#'+id).fill(str(val))
  page.locator('#solve').click()
  # Cauchy perimeter formula: convex hull of two circles, integrate support over 2pi.
  N=100000
  L=sum(max(D1/2,C*math.cos(2*math.pi*(i+.5)/N)+D2/2) for i in range(N))*2*math.pi/N
  result=page.evaluate('([d1,d2,C,n1])=>Model.solve({d1,d2,C,n1})',[D1,D2,C,n])
  assert abs(result['L']-L)<max(1e-5,L*1e-8),(result,L)
  assert abs(result['n2']-n*D1/D2)<1e-8
  assert abs(result['theta1']+result['theta2']-2*math.pi)<1e-10
  assert abs(page.evaluate('([d1,d2,L])=>Model.inverse(d1,d2,L)',[D1,D2,result['L']])-C)<1e-7
  svgL=page.locator('#drawing path[stroke="#e5bb68"]').evaluate('(p)=>p.getTotalLength()')
  S=min(560/(C+D1/2+D2/2),208/max(D1,D2))
  assert abs(svgL/S-result['L'])<max(.05,result['L']*.001),(svgL/S,result['L'])
  print('PASS case',D1,D2,C,n,'hull length',L,'SVG length',svgL/S)
 page.locator('#C').fill('0');assert page.locator('#download').is_disabled()
 page.locator('#solve').click(); assert '范围' in page.locator('#status').inner_text()
 page.get_by_role('button',name='减速例').click()
 with page.expect_download() as info:page.locator('#download').click()
 assert 'L,' in Path(info.value.path()).read_text()
 page.set_viewport_size({'width':390,'height':844})
 assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
 assert not errs,errs; assert all(r.startswith(('file:','blob:','data:')) for r in requests), requests
 print('PASS offline browser / stale / invalid / download / mobile')
 b.close()
