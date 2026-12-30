from pathlib import Path
from playwright.sync_api import sync_playwright
import mpmath as mp,os,hashlib,sys,math
mp.mp.dps=90
p=Path(__file__).parent;f=(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p/'P323-v0.1.0-input.html');print('SHA',hashlib.sha256(f.read_bytes()).hexdigest())
def oracle(s,R,Is,a):
 # Independently solve monotonic current-space KVL using v=a*log1p(i/Is), or high precision direct v bisection
 lo=min(mp.mpf(0),s);hi=max(mp.mpf(0),s)
 for _ in range(360):
  v=(lo+hi)/2;g=v+R*Is*mp.expm1(v/a)-s
  if g>0:hi=v
  else:lo=v
 v=(lo+hi)/2
 return v,Is*mp.expm1(v/a)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  pg=b.new_page(viewport={'width':width,'height':900});err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto(f.as_uri())
  cases=[('5','1000','1e-12','.05'),('0','.1','1e-15','.01'),('20','.1','1e-15','.01'),('20','1e6','1e-3','.2'),('-20','1e6','1e-3','.01'),('-20','.1','1e-15','.01'),('-1e-9','.1','1e-15','.2'),('1e-9','1e6','1e-3','.01'),('1e-9','.1','1e-15','.2'),('-1e-9','1e6','1e-3','.2'),('12.34','2345','1.7e-12','.045'),('-5','1000','1e-9','.1'),('.4','1000000','1e-15','.01'),('-1','10','.001','.2')]
  for row in cases:
   for k,v in zip(['s','R','is','a'],row):pg.locator('#'+k).fill(v)
   assert pg.locator('#stats b').count()==0;pg.locator('#solve').click()
   S,R,I,A=map(mp.mpf,row);V,J=oracle(S,R,I,A)
   vals=list(map(float,pg.locator('#stats b').all_inner_texts()))
   assert abs(vals[0]-float(V))<=max(abs(float(V))*2e-7,1e-30),(row,vals,V)
   assert abs(vals[1]-float(J))<=max(abs(float(J))*2e-7,1e-30),(row,vals,J)
   assert abs(vals[2])<=max(abs(float(S))*1e-12,1e-20),(row,vals)
   # True plotted axes and both paths finite and inside chart bounds
   for l in pg.locator('#chart polyline').all():
    for xy in l.get_attribute('points').split():
     x,y=map(float,xy.split(','));assert math.isfinite(x) and math.isfinite(y) and 0<=x<=700 and 0<=y<=280,(row,x,y)
   assert pg.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.y>=0&&b.x+b.width<=v.width&&b.y+b.height<=v.height})")
  for k,v in [('s',''),('s','1e-10'),('R','0'),('is','0'),('a','.005')]:
   pg.locator('#reset').click();pg.locator('#'+k).fill(v);pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(width,'PASS 14 independent 90-digit roots, 5 invalid, chart points, stale/labels')
 b.close()
