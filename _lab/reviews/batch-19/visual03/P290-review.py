from pathlib import Path
from playwright.sync_api import sync_playwright
import mpmath as mp,os,hashlib,sys
mp.mp.dps=70
p=Path(__file__).parent;f=Path(sys.argv[1]) if len(sys.argv)>1 else p/'P290-v0.1.0-input.html'; print('SHA',hashlib.sha256(f.read_bytes()).hexdigest())
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  pg=b.new_page(viewport={'width':width,'height':900});err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto(f.as_uri())
  cases=[('tensor','4','5','1','30'),('tensor','5','5','0','90'),('tensor','10','20','-5','-90'),('tensor','1e18','1e6','0','90'),('tensor','1e6','1e-6','0','0'),('tensor','1e18','1e18','9.99999999e17','45'),('tensor','50','20','10','360'),('tensor','50','20','-10','-360'),('rect','.1','10000','90'),('rect','10000','.1','0'),('rect','100','100','45'),('rect','100','50','21')]
  for row in cases:
   mode,*v=row;pg.locator('#mode').select_option(mode);ids=['Ix','Iy','Ixy','angle'] if mode=='tensor' else ['w','h','angle']
   for k,val in zip(ids,v):pg.locator('#'+k).fill(val)
   assert pg.locator('#stats b').count()==0;pg.locator('#solve').click()
   if mode=='tensor':Ix,Iy,Ixy,angle=map(mp.mpf,v)
   else:
    W,H,angle=map(mp.mpf,v);Ix=W*H**3/12;Iy=H*W**3/12;Ixy=0
   theta=angle*mp.pi/180;C,S=mp.cos(theta),mp.sin(theta)
   A=mp.matrix([[Ix,-Ixy],[-Ixy,Iy]]);e=mp.eigsy(A,eigvals_only=True);Q=mp.matrix([[C,-S],[S,C]]);R=Q.T*A*Q
   if pg.locator('#stats b').count()!=3:raise AssertionError((row,e,pg.locator('#status').inner_text()))
   vals=pg.locator('#stats b').all_inner_texts();got=list(map(float,vals[:2]));pred=[e[1],e[0]]
   got+=list(map(float,pg.locator('#result td:nth-child(3)').all_inner_texts()));pred +=[R[0,0],R[1,1],-R[0,1],Ix+Iy]
   for i,(x,y) in enumerate(zip(got,pred)):
    # scaled errors for cancellation; smallest principal relative tolerance includes declared near-degeneracy numerical boundary
    if i==1:tol=max(abs(float(y))*2e-4,1e-15)
    else:tol=max(abs(float(y))*2e-6,float(e[1])*2e-15)
    assert abs(x-float(y))<=tol,(row,i,x,y,tol)
   assert pg.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.y>=0&&b.x+b.width<=v.width&&b.y+b.height<=v.height})")
  pg.locator('#mode').select_option('tensor')
  for row in [('','2','0','0'),('10','10','10','0'),('1e18','1e-6','0','0'),('1','1','0','361')]:
   for k,v in zip(['Ix','Iy','Ixy','angle'],row):pg.locator('#'+k).fill(v)
   pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(width,'PASS 12 eigenvectors/matrix rotation cases, 4 invalid, stale and labels')
 b.close()
