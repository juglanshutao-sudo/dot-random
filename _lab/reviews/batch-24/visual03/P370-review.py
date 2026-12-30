from pathlib import Path
from playwright.sync_api import sync_playwright
import mpmath as mp,os,hashlib,sys
mp.mp.dps=100
p=Path(__file__).parent;f=(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p/'P370-v0.1.0-input.html');print('SHA',hashlib.sha256(f.read_bytes()).hexdigest())
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  pg=b.new_page(viewport={'width':width,'height':900});err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto(f.as_uri())
  cases=[('1','1','100','100','100'),('1','2','0','0','0'),('1','2','0','100','0'),('1','2','100','0','200'),('1','2','200','0','100'),('1','2','100','0','200.00000000000003'),('.001','1000','1e6','1e-6','1e-6'),('1000','.001','1e-6','1e-6','1e6'),('1000','.001','0','1e6','0'),('1.2','2.3','123.45','234.56','345.67'),('1','1','1e6','1e-6','1e6'),('.1','.3','.1','0','.3'),('1','1','1e-6','1e6','0')]
  for row in cases:
   for k,v in zip(['m1','m2','k1','kc','k2'],row):pg.locator('#'+k).fill(v)
   assert pg.locator('#stats b').count()==0;pg.locator('#solve').click()
   M1,M2,K1,KC,K2=map(mp.mpf,row);M=mp.diag([M1,M2]);K=mp.matrix([[K1+KC,-KC],[-KC,K2+KC]]);D=mp.diag([1/mp.sqrt(M1),1/mp.sqrt(M2)]);ev,U=mp.eigsy(D*K*D)
   stats=pg.locator('#stats b').all_inner_texts();repeat=(KC==0 and K1*M2==K2*M1)
   assert stats[2]==('是' if repeat else '否')
   for j,tr in enumerate(pg.locator('#table tr').all()):
    i,lam,omega,q1,q2=map(float,tr.locator('td').all_inner_texts());v=mp.matrix([q1,q2]);e=max(mp.mpf(0),ev[j])
    # exact zero for free springs; high precision eigen decomposition may return tiny rounding residual
    if K1*K2+KC*(K1+K2)==0 and j==0:e=mp.mpf(0)
    assert abs(lam-float(e))<=max(abs(float(e))*2e-7,1e-90),(row,j,lam,e)
    assert abs(omega-float(mp.sqrt(e)))<=max(abs(float(mp.sqrt(e)))*2e-7,1e-90)
    assert abs(float(stats[j])-float(mp.sqrt(e)/(2*mp.pi)))<=max(abs(float(mp.sqrt(e)/(2*mp.pi)))*2e-7,1e-90)
    assert abs(max(abs(q1),abs(q2))-1)<1e-7
    resid=K*v-e*M*v;ref=max(1,mp.norm(K)*mp.norm(v),mp.norm(e*M)*mp.norm(v));assert mp.norm(resid)<2e-7*ref,(row,j,resid,ref)
   assert pg.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.y>=0&&b.x+b.width<=v.width&&b.y+b.height<=v.height})")
  for k,v in [('m1',''),('m2','0'),('k1','1e-7'),('kc','-1')]:
   pg.locator('#reset').click();pg.locator('#'+k).fill(v);pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(width,'PASS 13 generalized modes, normalized vector residuals, 4 invalid and stale')
 b.close()
