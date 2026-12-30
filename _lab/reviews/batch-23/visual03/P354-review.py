from pathlib import Path
from playwright.sync_api import sync_playwright
import mpmath as mp,os,hashlib,sys
from decimal import Decimal as D,getcontext
getcontext().prec=90;mp.mp.dps=120
p=Path(__file__).parent;f=(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p/'P354-v0.1.0-input.html');print('SHA',hashlib.sha256(f.read_bytes()).hexdigest())
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  pg=b.new_page(viewport={'width':width,'height':900});err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto(f.as_uri())
  cases=[('1','unpolarized','0',['0','90']),('1','unpolarized','0',['0','45','90']),('1','linear','0',['0','45','90','135']),('0','linear','0',['0','45']),('1e-9','linear','-360',['360','-360']),('1e6','linear','12.3',['-77.7','12.3','102.3']),('3.7','linear','.1',['90.1','180.1']),('3.7','linear','.1',['90.10000000000001','180.1']),('1000000','linear','-.1',['89.90000000000002','179.9','-90.1']),('0.1','unpolarized','123',['23','46','67','89']),('3','linear','90',['0','0']),('1','linear','15',['25','115','-65','-155'])]
  for I,mode,theta,angles in cases:
   pg.locator('#mode').select_option(mode);pg.locator('#count').select_option(str(len(angles)));pg.locator('#I').fill(I);pg.locator('#theta').fill(theta)
   for i,v in enumerate(angles,1):pg.locator('#a'+str(i)).fill(v)
   assert pg.locator('#stats b').count()==0;pg.locator('#solve').click()
   expected=[];prev=mp.mpf(I);last=D(theta)
   for i,ang in enumerate(angles):
    d=abs(D(ang)-last)%D(180);k=mp.mpf('.5') if mode=='unpolarized' and i==0 else mp.mpf(0) if d==90 else mp.cos(mp.mpf(str(d))*mp.pi/180)**2
    out=prev*k;expected += [mp.mpf(ang),k,prev,out];prev=out;last=D(ang)
   vals=list(map(float,pg.locator('#table td:not(:first-child)').all_inner_texts()))
   assert len(vals)==len(expected)
   for x,y in zip(vals,expected):assert abs(x-float(y))<=max(abs(float(y))*2e-7,1e-100),(I,mode,theta,angles,x,y)
   stats=pg.locator('#stats b').all_inner_texts();assert abs(float(stats[0])-float(prev))<=max(abs(float(prev))*2e-7,1e-100)
   if I!='0':assert abs(float(stats[1])-float(prev/mp.mpf(I)))<=max(abs(float(prev/mp.mpf(I)))*2e-7,1e-100)
   else:assert stats[1]=='—'
   assert pg.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.y>=0&&b.x+b.width<=v.width&&b.y+b.height<=v.height})")
   assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
  pg.locator('#cross').click();assert float(pg.locator('#stats b').first.inner_text())==0
  pg.locator('#three').click();assert abs(float(pg.locator('#stats b').first.inner_text())-.125)<1e-10
  for k,v in [('I',''),('I','1e-10'),('theta','361'),('a2','-361')]:
   pg.locator('#reset').click();pg.locator('#'+k).fill(v);pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(width,'PASS 12 independent Decimal/120-digit angle chain cases, presets, invalid and stale')
 b.close()
