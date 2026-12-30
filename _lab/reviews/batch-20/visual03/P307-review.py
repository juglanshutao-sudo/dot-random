from pathlib import Path
from playwright.sync_api import sync_playwright
import mpmath as mp,os,hashlib,sys,re
mp.mp.dps=80
p=Path(__file__).parent;f=Path(sys.argv[1]) if len(sys.argv)>1 else p/'P307-v0.1.0-input.html'; print('SHA',hashlib.sha256(f.read_bytes()).hexdigest())
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  pg=b.new_page(viewport={'width':width,'height':900});err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto(f.as_uri())
  cases=[('10','100','0'),('10','100','159.15494309189535'),('10','100','1000'),('.001','.001','0'),('.001','.001','1e9'),('1e6','1e6','0'),('1e6','1e6','1e9'),('.001','1e6','20'),('1e6','.001','20'),('10','100','1e-15'),('50','20','1e-20'),('5','8','12345.67'),('300','15','1e-6')]
  for row in cases:
   for k,v in zip(['R','C','f'],row):pg.locator('#'+k).fill(v)
   assert pg.locator('#stats b').count()==0;pg.locator('#solve').click()
   R,C,F=map(mp.mpf,row);tau=R*C/10**6;omega=2*mp.pi*F
   transfer=lambda w:(1-1j*w*tau)/(1+1j*w*tau)
   H=transfer(omega);delay=-mp.im(mp.diff(transfer,omega)/H);fc=1/(2*mp.pi*tau);phase=mp.arg(H)*180/mp.pi
   x=list(map(float,pg.locator('#stats b').all_inner_texts()));m=re.match(r'H=(.+?) \+ j\((.+?)\)；τ=(.+?) s',pg.locator('#detail').inner_text());x+=list(map(float,m.groups()))
   for i,(xx,yy) in enumerate(zip(x,[fc,phase,delay,H.real,H.imag,tau])):assert abs(xx-float(yy))<=max(2e-15 if i in [3,4] else 1e-25,abs(float(yy))*2e-7),(row,xx,yy)
   assert pg.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.y>=0&&b.x+b.width<=v.width&&b.y+b.height<=v.height})")
  pg.locator('#reset').click();pg.locator('#dc').click();assert float(pg.locator('#stats b').nth(1).inner_text())==0
  pg.locator('#corner').click();assert abs(float(pg.locator('#stats b').nth(1).inner_text())+90)<1e-6
  for row in [('','2','1'),('0','1','1'),('1','1','-1'),('1','1','1e10')]:
   for k,v in zip(['R','C','f'],row):pg.locator('#'+k).fill(v)
   pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(width,'PASS 13 independent complex derivative cases, DC/corner, 4 invalid, stale and labels')
 b.close()
