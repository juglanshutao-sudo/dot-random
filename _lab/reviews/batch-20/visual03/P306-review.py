from pathlib import Path
from playwright.sync_api import sync_playwright
import mpmath as mp,decimal,os,hashlib,sys
mp.mp.dps=140;decimal.getcontext().prec=80;D=decimal.Decimal
p=Path(__file__).parent;f=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p/'P306-v0.1.0-input.html'; print('SHA',hashlib.sha256(f.read_bytes()).hexdigest())
errors=[]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  pg=b.new_page(viewport={'width':width,'height':900});err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto(f.as_uri())
  cases=[('2','100','8000'),('2','100','0'),('2','100','20000'),('2','100','20000.000000000004'),('2','100','19999.999999999996'),('.2','.1','.002'),('.2','.1','.0019999999999999996'),('.2','.1','.0020000000000000005'),('.1','.2','.004'),('.001','.1','0.00001'),('10000','10000','1e12'),('10000','10000','1e-15'),('1','1','1e-15'),('3','4','5'),('1','10','1000')]
  for row in cases:
   for k,v in zip(['I','w0','dE'],row):pg.locator('#'+k).fill(v)
   assert pg.locator('#stats b').count()==0;pg.locator('#solve').click()
   I,W,E=map(mp.mpf,row);cap=I*W*W;dcap=D(row[0])*D(row[1])**2;dE=D(row[2]);dmin=mp.mpf(str((dcap-dE)/2));dmax=(cap+E)/2
   status=pg.locator('#status').inner_text();vals=pg.locator('#stats b').all_inner_texts()+pg.locator('#result td:nth-child(2)').all_inner_texts()
   if dE>dcap:
    if '无物理' not in status:errors.append((width,row,'expected impossible',status))
    continue
   if dE==dcap and '零速' not in status:errors.append((width,row,'expected exact zero speed',status,vals));continue
   if dE<dcap and '有效' not in status:errors.append((width,row,'expected valid',status,vals));continue
   wm=mp.sqrt(2*dmin/I);wx=mp.sqrt(2*dmax/I);mean=(wm+wx)/2;dw=wx-wm;cs=dw/mean;q=E/cap
   pred=[wm,wx,cs,dmin,dmax,mean,dw,q,cs-q]
   got=list(map(float,vals))
   for i,(x,y) in enumerate(zip(got,pred)):
    if abs(x-float(y))>max(1e-100,abs(float(y))*2e-6):errors.append((width,row,i,x,float(y)))
   assert pg.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.y>=0&&b.x+b.width<=v.width&&b.y+b.height<=v.height})")
  for row in [('.2','.1','0'),('.12345678912345678','.123456789','0')]:
   for k,v in zip(['I','w0','dE'],row):pg.locator('#'+k).fill(v)
   pg.locator('#limit').click()
   de=D(pg.locator('#dE').input_value());capacity=D(row[0])*D(row[1])**2
   assert de<=capacity
   assert ('零速' in pg.locator('#status').inner_text())
   if de<capacity:assert '仍非精确停止' in pg.locator('#status').inner_text()
  for row in [('','1','0'),('0','1','0'),('1','0','0'),('1','1','-1')]:
   for k,v in zip(['I','w0','dE'],row):pg.locator('#'+k).fill(v)
   pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(width,'15 direct energy cases; input invalid and stale PASS')
 b.close()
for e in errors:print('FAIL',e)
assert not errors,errors
