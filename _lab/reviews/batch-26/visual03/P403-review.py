import sys,os,hashlib,math
from pathlib import Path
from decimal import Decimal as D,localcontext
from playwright.sync_api import sync_playwright
P=Path(sys.argv[1]);print('SHA',hashlib.sha256(P.read_bytes()).hexdigest())
cases=[['1000','3000','2'],['3000','1000','2'],['1','1','1e-9'],['1','1e12','1e6'],['1e12','1','1e6'],['1','1.0000000000000002','1e6'],['1.0000000000000002','1','1e6'],['1e12','999999999999.9999','1e6'],['999999999999.9999','1e12','1e-9'],['12','3','0'],['12','3','1e-9']]
def oracle(v):
 with localcontext() as ctx:
  ctx.prec=90
  a,b,p=map(D,v)
  # pressure and velocity continuity solve directly pr and pt
  pr=(p*b-p*a)/(a+b);pt=p+pr;vi=p/a;vr=-pr/a;vt=pt/b
  r=(b-a)/(b+a);t=1+r;T=4*a*b/(a+b)**2
  return [r,t,T],[[p,vi,p*vi],[pr,vr,-pr*vr],[pt,vt,pt*vt]]
def close(x,y):return math.isclose(float(x),float(y),rel_tol=6e-8,abs_tol=1e-100)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  page=b.new_page(viewport={'width':w,'height':1000});err=[];page.on('pageerror',lambda e:err.append(str(e)));page.route('http**/*',lambda r:r.abort());page.goto(P.resolve().as_uri())
  for v in cases:
   for id,z in zip(['Z1','Z2','P'],v):page.locator('#'+id).fill(z)
   assert page.locator('#stats').inner_text()=='';page.click('#solve')
   s=page.locator('#stats b').all_text_contents();expected,rows=oracle(v);assert len(s)==3 and all(close(x,y) for x,y in zip(s,expected)),(v,s,expected)
   for j,row in enumerate(page.locator('#table tr').all()):
    nums=row.locator('td').all_text_contents()[1:];assert all(close(x,y) for x,y in zip(nums,rows[j])),(nums,rows[j])
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert page.evaluate('[...document.querySelectorAll("svg text")].every(e=> {let b=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return b.x>=v.x-1&&b.y>=v.y-1&&b.x+b.width<=v.x+v.width+1&&b.y+b.height<=v.y+v.height+1})')
  page.locator('#Z1').fill('0');page.click('#solve');assert page.locator('#stats').inner_text()==''
  page.click('#reset');page.click('#swap');assert '反相' in page.locator('#status').inner_text()
  assert not err,err;page.close();print(w,'11 Decimal cases, table, SVG label bbox, invalid/stale/swap')
 b.close()
