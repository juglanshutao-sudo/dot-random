import sys,os,hashlib,math
from pathlib import Path
from decimal import Decimal as D,localcontext
from playwright.sync_api import sync_playwright
P=Path(sys.argv[1]);print('SHA',hashlib.sha256(P.read_bytes()).hexdigest())
cases=[('1','1','300','different'),('1','1','300','same'),('0','1','1','different'),('1','0','3000','different'),('1e9','1e-12','3000','different'),('1e-12','1e9','1','different'),('1e-12','1e-12','1','different'),('1e9','1e9','3000','different'),('1e9','1e-12','3000','same'),('.30000000000000004','.3','100','different')]
def oracle(z):
 with localcontext() as ctx:
  ctx.prec=90
  n,m,t=map(D,z[:3]);R=D('8.314462618');total=n+m;x=n/total;y=m/total
  a=-R*n*x.ln() if x and z[3]=='different' else D(0)
  b=-R*m*y.ln() if y and z[3]=='different' else D(0)
  s=a+b
  return (s,s/total,-t*s),[(n,x,a),(m,y,b)]
def close(x,y):return math.isclose(float(x),float(y),rel_tol=6e-8,abs_tol=1e-100)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  page=b.new_page(viewport={'width':w,'height':1000});err=[];page.on('pageerror',lambda e:err.append(str(e)));page.route('http**/*',lambda r:r.abort());page.goto(P.resolve().as_uri())
  for v in cases:
   for id,z in zip(['n1','n2','T'],v):page.locator('#'+id).fill(z)
   page.select_option('#mode',v[3]);assert page.locator('#stats').inner_text()=='';page.click('#solve')
   s=page.locator('#stats b').all_text_contents();ex,rs=oracle(v);assert len(s)==3 and all(close(x,y) for x,y in zip(s,ex)),(v,s,ex)
   for row,r in zip(page.locator('#table tr').all(),rs):assert all(close(x,y) for x,y in zip(row.locator('td').all_text_contents()[1:],r))
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert page.evaluate('[...document.querySelectorAll("svg text")].every(e=> {let b=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return b.x>=v.x-1&&b.y>=v.y-1&&b.x+b.width<=v.x+v.width+1&&b.y+b.height<=v.y+v.height+1})')
  page.locator('#n1').fill('0');page.locator('#n2').fill('0');page.click('#solve');assert page.locator('#stats').inner_text()==''
  page.click('#reset');assert '不同' in page.locator('#status').inner_text()
  assert not err,err;page.close();print(w,'10 Decimal cases, SVG bbox, invalid/stale/reset passed')
 b.close()
