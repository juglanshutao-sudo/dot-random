from pathlib import Path
from playwright.sync_api import sync_playwright
import mpmath as mp,os,hashlib,sys
from decimal import Decimal as D
mp.mp.dps=150
p=Path(__file__).parent;f=(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p/'P387-v0.1.0-input.html');print('SHA',hashlib.sha256(f.read_bytes()).hexdigest())
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  pg=b.new_page(viewport={'width':width,'height':900});err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto(f.as_uri())
  cases=[('380','10','45'),('380','10','-45'),('380','10','0'),('380','10','90'),('380','10','-90'),('380','10','60'),('380','10','-60'),('380','10','60.00000000000001'),('380','10','59.99999999999999'),('380','10','89.99999999999999'),('380','10','1e-10'),('1000000','1000000','45'),('1e-6','1e-6','-30'),('0','1','0'),('1','0','-45')]
  for row in cases:
   for k,v in zip(['V','I','phi'],row):pg.locator('#'+k).fill(v)
   assert pg.locator('#stats b').count()==0;pg.locator('#solve').click()
   V,I,phi=map(mp.mpf,row);rad=mp.pi/180;Va=V/mp.sqrt(3);Vb=Va*mp.exp(-120j*rad);Vc=Va*mp.exp(120j*rad)
   Ia=I*mp.exp(-1j*phi*rad);Ib=I*mp.exp(1j*(-120-phi)*rad);Ic=I*mp.exp(1j*(120-phi)*rad);W1=mp.re((Va-Vb)*mp.conj(Ia));W2=mp.re((Vc-Vb)*mp.conj(Ic));S=Va*mp.conj(Ia)+Vb*mp.conj(Ib)+Vc*mp.conj(Ic);P=mp.re(S);Q=mp.im(S);pf=mp.cos(phi*rad)
   if D(row[2])==60:W1=0
   if D(row[2])==-60:W2=0
   if abs(D(row[2]))==90:P=pf=0
   if D(row[2])==0:Q=0
   stats=pg.locator('#stats b').all_inner_texts()
   for x,y in zip(map(float,stats[:2]),[W1,W2]):assert abs(x-float(y))<=max(abs(float(y))*2e-7,1e-100),(row,x,y)
   if V and I:assert abs(float(stats[2])-float(pf))<=max(abs(float(pf))*2e-7,1e-100)
   else:assert '无功率' in stats[2]
   vals=list(map(float,pg.locator('#table td:not(:first-child)').all_inner_texts()));pred=[P,P,Q,Q,abs(S),abs(S)]
   for j,(x,y) in enumerate(zip(vals,pred)):
    tol=max(abs(float(y))*2e-7,1e-100)
    if j in [1,3,5]:tol=max(tol,float(abs(S))*2e-15) # measured sum/difference floating cancellation explicitly documented
    assert abs(x-float(y))<=tol,(row,j,x,y)
   assert pg.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.y>=0&&b.x+b.width<=v.width&&b.y+b.height<=v.height})")
  for k,v in [('V',''),('I','1e-7'),('V','-1'),('phi','91')]:
   pg.locator('#reset').click();pg.locator('#'+k).fill(v);pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(width,'PASS 15 independent ABC complex phasor cases, near zero and exact cross, invalid & stale')
 b.close()
