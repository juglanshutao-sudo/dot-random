from pathlib import Path
from playwright.sync_api import sync_playwright
import mpmath as mp,os,hashlib,sys,math,re
mp.mp.dps=100
p=Path(__file__).parent;f=(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p/'P339-v0.1.0-input.html');print('SHA',hashlib.sha256(f.read_bytes()).hexdigest())
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  pg=b.new_page(viewport={'width':width,'height':900});err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto(f.as_uri())
  cases=[('1','1','100','100','1000'),('1','1','100','100','0'),('.001','.001','.001','.001','1e9'),('1e6','1e6','1e6','1e6','1e9'),('1e6','.001','.001','1e6','1e-12'),('.001','1e6','1e6','.001','1e-12'),('.001','1e6','1e6','.001','1'),('1e6','.001','1e6','.001','1e9'),('23.45','12.34','567.8','12.345','1234.56'),('1','1','1','1','1e-12'),('.001','1e6','.001','1e6','1e9'),('1e6','1e6','.001','.001','0')]
  for row in cases:
   for k,v in zip(['R1','R2','C1','C2','f'],row):pg.locator('#'+k).fill(v)
   assert pg.locator('#stats b').count()==0;pg.locator('#solve').click()
   r1,r2,c1,c2,F=map(mp.mpf,row);r1*=1000;r2*=1000;c1/=10**9;c2/=10**9;s=2j*mp.pi*F
   # independent nodal solve with ideal unity source
   G=mp.matrix([[1/r1+1/r2,-1/r2],[-1/r2,1/r2]]);C=mp.matrix([[c1,0],[0,c2]])
   H=mp.lu_solve(G+s*C,mp.matrix([1/r1,0]))[1]
   eig=sorted(mp.eig(-C**-1*G,left=False,right=False),reverse=True)
   vals=list(map(float,pg.locator('#stats b').all_inner_texts()))
   detail=pg.locator('#detail').inner_text();m=re.search(r'p₁=([^ ]+) s⁻¹，p₂=([^ ]+) s⁻¹；频率 ([^、]+)、([^ ]+) Hz',detail);vals+=list(map(float,m.groups()))
   pred=[abs(H),mp.arg(H)*180/mp.pi,20*mp.log10(abs(H)),eig[0],eig[1],-eig[0]/(2*mp.pi),-eig[1]/(2*mp.pi)]
   for i,(x,y) in enumerate(zip(vals,pred)):
    # dB near 0 may round to 0 in double when magnitude rounds to unity.
    tol=max(abs(float(y))*2e-7,2e-14 if i==2 else 1e-100)
    assert abs(x-float(y))<=tol,(row,i,x,y)
   for line in pg.locator('svg polyline').all():
    for xy in line.get_attribute('points').split():
     x,y=map(float,xy.split(','));assert math.isfinite(x) and math.isfinite(y) and 0<=x<=700 and 0<=y<=200,(row,x,y)
   assert pg.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.y>=0&&b.x+b.width<=v.width&&b.y+b.height<=v.height})")
  for k,v in [('R1',''),('R2','0'),('C1','1000001'),('f','1e-13'),('f','1e10')]:
   pg.locator('#reset').click();pg.locator('#'+k).fill(v);pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(width,'PASS 12 independent complex nodal/eigenvalue cases, 5 invalid, plot and stale')
 b.close()
