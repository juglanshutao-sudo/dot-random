from pathlib import Path
from playwright.sync_api import sync_playwright
import math,os,hashlib,sys
p=Path(__file__).parent;f=(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p/'P322-v0.1.0-input.html'); print('SHA',hashlib.sha256(f.read_bytes()).hexdigest())
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  pg=b.new_page(viewport={'width':width,'height':900});err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto(f.as_uri())
  for mode in ['oo','cc','co']:
   for L,c,n,phi in [(1,340,1,0),(.01,2000,8,180),(100,10,8,90),(.37,323.43,4,57),(1.7,1000,3,360)]:
    pg.locator('#mode').select_option(mode)
    for k,v in zip(['L','c','n','phase'],[L,c,n,phi]):pg.locator('#'+k).fill(str(v))
    assert pg.locator('#stats b').count()==0;pg.locator('#solve').click()
    predN=2*n-1 if mode=='co' else n;wavelength=(4 if mode=='co' else 2)*L/predN
    for x,y in zip(map(float,pg.locator('#stats b').all_inner_texts()),[c/wavelength,wavelength,predN]):assert abs(x-y)<1e-6*max(abs(y),1e-10)
    tab=pg.locator('#table tr').all()
    assert len(tab)==8
    for i,tr in enumerate(tab,1):
     h=2*i-1 if mode=='co' else i;vals=list(map(float,tr.locator('td').all_inner_texts()))
     assert vals[:2]==[i,h]
     assert abs(vals[2]-c*h/((4 if mode=='co' else 2)*L))<1e-6*max(1,vals[2])
    # Inspect actual SVG paths using independent boundary and spatial derivative relation.
    lines=pg.locator('#diagram polyline').all();assert len(lines)==6
    data=[[[float(z) for z in xy.split(',')] for xy in line.get_attribute('points').split()] for line in lines]
    P=[(80-y)/42 for x,y in data[2]];U=[(205-y)/42 for x,y in data[5]];amp=math.cos(math.radians(phi));kL=(predN*math.pi/2 if mode=='co' else predN*math.pi)
    for j in range(241):
     x=j/240
     expected_p=(math.sin(kL*x) if mode=='oo' else math.cos(kL*x))*amp
     expected_u=(math.cos(kL*x) if mode=='oo' else -math.sin(kL*x))*amp
     assert abs(P[j]-expected_p)<1e-12 and abs(U[j]-expected_u)<1e-12
    assert pg.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.y>=0&&b.x+b.width<=v.width&&b.y+b.height<=v.height})")
  for k,v in [('L',''),('c','0'),('n','9'),('phase','361')]:
   pg.locator('#reset').click();pg.locator('#'+k).fill(v);pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(width,'PASS 15 independent frequencies, 120 table modes, 7230 wave samples, 4 invalid and stale')
 b.close()
