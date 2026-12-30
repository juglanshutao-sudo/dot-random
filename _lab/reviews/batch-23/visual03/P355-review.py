from pathlib import Path
from playwright.sync_api import sync_playwright
import mpmath as mp,os,hashlib,sys,math,re
from decimal import Decimal as D,getcontext
getcontext().prec=90;mp.mp.dps=150
p=Path(__file__).parent;f=(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p/'P355-v0.1.0-input.html');print('SHA',hashlib.sha256(f.read_bytes()).hexdigest());errors=[]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  pg=b.new_page(viewport={'width':width,'height':900});err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto(f.as_uri())
  cases=[('10','100','1','100','0','0','sine','1.25'),('10','100','1','100','0','0','sine','0'),('10','100','1','100','0','0','sine','4'),('10','100','1','100','0','0','square','.5'),('10','100','1','100','0','0','square','1'),('10','100','1','100','0','0','square','3.75'),('.01','.01','100','.01','100','100','sine','4'),('1e6','1e6','100','1e6','-100','-100','square','2.25'),('1','1','100','1','0','0','sine','0.000000000001'),('1','1','100','1','0','0','sine','0.9999999999999999'),('1','1','100','1','0','0','sine','0.5000000000000001'),('1','1','100','1','0','0','square','0.9999999999999999'),('1','1','0','1','12','100','square','3.4'),('1','1','10','30','-5','7','sine','2.72'),('1','1','100','1','0','0','sine','2.0000000000000004'),('1','1','100','1','0','0','sine','3.9999999999999996')]
  ids=['R','C','A','f','dc','v0','mode','p']
  for row in cases:
   for k,v in zip(ids,row):
    if k=='mode':pg.locator('#mode').select_option(v)
    else:pg.locator('#'+k).fill(v)
   assert pg.locator('#stats b').count()==0;pg.locator('#solve').click()
   R,C,A,F,dc,V0=map(mp.mpf,row[:6]);mode=row[6];P=mp.mpf(row[7]);phase=D(row[7])%1;u=mp.mpf(str(phase));tau=R*C/10**6;t=P/F
   if mode=='sine':
    inp=(mp.mpf(0) if phase in [0,D('.5')] else A*mp.sin(2*mp.pi*u))+dc
    area=A*(1-mp.cos(2*mp.pi*u))/(2*mp.pi*F)+dc*t
   else:
    inp=A*(1 if phase<D('.5') else -1)+dc;area=A*min(u,1-u)/F+dc*t
   out=V0-area/tau;slope=-inp/tau
   vals=list(map(float,pg.locator('#stats b').all_inner_texts()));m=re.match(r't=(.+?) s；RC=(.+?) s；输入面积=(.+?) V·s。',pg.locator('#detail').inner_text());vals+=list(map(float,m.groups()))
   for i,(x,y) in enumerate(zip(vals,[inp,out,slope,t,tau,area])):
    if abs(x-float(y))>max(abs(float(y))*2e-7,1e-100):errors.append((width,row,i,x,float(y)))
   for line in pg.locator('svg polyline').all():
    for xy in line.get_attribute('points').split():
     x,y=map(float,xy.split(','));assert math.isfinite(x) and math.isfinite(y) and 0<=x<=700 and 0<=y<=200,(row,x,y)
   assert pg.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.y>=0&&b.x+b.width<=v.width&&b.y+b.height<=v.height})")
  for k,v in [('R',''),('C','0'),('f','0'),('p','4.01')]:
   pg.locator('#reset').click();pg.locator('#'+k).fill(v);pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(width,'16 independent integral cases, 4 invalid and stale pass')
 b.close()
for e in errors:print('FAIL',e)
assert not errors,errors
