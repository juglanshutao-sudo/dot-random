from pathlib import Path
from playwright.sync_api import sync_playwright
import mpmath as mp,os,hashlib,sys
mp.mp.dps=90
p=Path(__file__).parent;f=(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p/'P338-v0.1.0-input.html'); print('SHA',hashlib.sha256(f.read_bytes()).hexdigest());errors=[]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  pg=b.new_page(viewport={'width':width,'height':900});err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto(f.as_uri())
  cases=[('200','70','100','100','12','23','100','1'),('200','70','100','100','12','23','-100','1'),('1','500','.01','1e6','-100','100','300','100'),('500','1','1e6','.01','100','-100','-300','.001'),('100','100','10','10','0','0','100','3'),('1','2','3','4','12','12','300','1'),('1','2','3','4','12','-30','0','1'),('210','68','300','10','-8','23','150','2.3'),('100','100','10','10','-10','10','100','3'),('100','100','10','10','.1','.10000000000000002','100','3'),('100','100','10','10','.3','.30000000000000004','100','3'),('100','100','10','10','.2','.200000000001','100','3'),('100','200','10','10','-.2','.1','100','3'),('200','100','10','10','.1','-.2','100','3')]
  ids=['E1','E2','A1','A2','a1','a2','T','L']
  for row in cases:
   for k,v in zip(ids,row):pg.locator('#'+k).fill(v)
   assert pg.locator('#stats b').count()==0;pg.locator('#solve').click()
   E1,E2,A1,A2,a1,a2,T,L=map(mp.mpf,row);E1*=1000;E2*=1000;e1=a1*T/10**6;e2=a2*T/10**6
   # Independent 3-equation stress and compatibility solve: s1/E1 - eps = -e1, s2/E2-eps=-e2, A1*s1+A2*s2=0
   s1,s2,eps=mp.lu_solve(mp.matrix([[1/E1,0,-1],[0,1/E2,-1],[A1,A2,0]]),mp.matrix([-e1,-e2,0]))
   pred=[eps*L*1000,s1,s2,e1,eps,s1,A1*s1,e2,eps,s2,A2*s2]
   vals=list(map(float,pg.locator('#stats b').all_inner_texts()+pg.locator('#table td:not(:first-child)').all_inner_texts()))
   assert len(vals)==len(pred)
   for i,(x,y) in enumerate(zip(vals,pred)):
    if abs(x-float(y))>max(1e-30,abs(float(y))*2e-7):errors.append((width,row,i,x,float(y)))
   assert pg.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.y>=0&&b.x+b.width<=v.width&&b.y+b.height<=v.height})")
  for k,v in [('E1',''),('E2','0'),('A1','0'),('T','301')]:
   pg.locator('#reset').click();pg.locator('#'+k).fill(v);pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(width,'14 independent compatibility cases, invalid and stale PASS')
 b.close()
for e in errors:print('FAIL',e)
assert not errors,errors
