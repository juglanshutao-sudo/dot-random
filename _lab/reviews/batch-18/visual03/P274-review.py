from pathlib import Path
from playwright.sync_api import sync_playwright
import mpmath as mp,os,itertools,hashlib,sys
mp.mp.dps=70
p=Path(__file__).parent
f=Path(sys.argv[1]) if len(sys.argv)>1 else p/'P274-v0.1.0-input.html'
print('SHA',hashlib.sha256(f.read_bytes()).hexdigest())
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  a=b.new_page(viewport={'width':width,'height':900});err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto(f.as_uri())
  cases=[('0','0'),('0','2'),('1','0'),('1','1e-8'),('1','2'),('10','0'),('10','2'),('1.000000001','0'),('.999999999','0'),('.1','0'),('1.4142135623730951','.3'),('2','.8'),('.99','1.7'),('1.0002','0.001')]
  for r,z in cases:
   a.locator('#r').fill(r);a.locator('#zeta').fill(z);assert a.locator('#stats b').count()==0;a.locator('#solve').click()
   if r=='1' and z=='0':assert '无界' in a.locator('#stats').inner_text();continue
   R,Z=map(mp.mpf,[r,z]);H=(1+2j*Z*R)/(1-R*R+2j*Z*R)
   pred=[abs(H),mp.arg(H)*180/mp.pi,abs(H-1)]
   got=list(map(float,a.locator('#stats b').all_inner_texts()))
   # physically choose -180 at undamped high frequency (phase modulo 360)
   for i,(x,y) in enumerate(zip(got,pred)):
    diff=abs(x-float(y)) if i!=1 else abs((x-float(y)+180)%360-180)
    assert diff<=2e-6*max(1,abs(y)),(r,z,i,x,y)
   assert a.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.y>=0&&b.x+b.width<=v.width&&b.y+b.height<=v.height})")
  for r,z in [('', '.2'),('10.1','.2'),('1','9e-9'),('-1','0')]:
   a.locator('#r').fill(r);a.locator('#zeta').fill(z);a.locator('#solve').click();assert a.locator('#stats b').count()==0
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(width,'PASS 14 independent complex transfer cases, 4 invalid, stale and labels')
 b.close()
