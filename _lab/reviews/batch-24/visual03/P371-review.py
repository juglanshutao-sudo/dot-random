from pathlib import Path
from playwright.sync_api import sync_playwright
import mpmath as mp,os,hashlib,sys,re
mp.mp.dps=150
p=Path(__file__).parent;f=(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p/'P371-v0.1.0-input.html');print('SHA',hashlib.sha256(f.read_bytes()).hexdigest())
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  pg=b.new_page(viewport={'width':width,'height':900});err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto(f.as_uri())
  cases=[('10','10','10','0'),('10','10','-10','10'),('10','10','0','0'),('10','10','1','1'),('1000000','.001','100','-100'),('.001','1000000','-100','100'),('.001','.001','1e-9','-1e-9'),('123.4','456.7','12.345','-12.345'),('1','1','.1','.10000000000000002'),('1','1','.3','.30000000000000004'),('1','2','.2','-.1'),('2','1','.1','-.2'),('5','5','100','99.99999999999999'),('1e6','1e6','1e-9','1e-9')]
  for row in cases:
   for k,v in zip(['C1','C2','V1','V2'],row):pg.locator('#'+k).fill(v)
   assert pg.locator('#stats b').count()==0;pg.locator('#solve').click()
   C1,C2,V1,V2=map(mp.mpf,row);Q=C1*V1+C2*V2;Vf=Q/(C1+C2);Q1=C1*V1;Q2=C2*V2;F1=C1*Vf;F2=C2*Vf;U0=(C1*V1**2+C2*V2**2)/2;Uf=(C1+C2)*Vf**2/2;loss=U0-Uf;transfer=Q1-F1
   stats=pg.locator('#stats b').all_inner_texts();vals=list(map(float,stats[:2]));m=re.search(r'电荷差=([^ ]+) µC',pg.locator('#detail').inner_text());vals+=[float(m[1])];vals+=list(map(float,pg.locator('#table td:not(:first-child)').all_inner_texts()))
   pred=[Vf,loss,transfer,Q1,F1,Q2,F2,Q,Q]
   for x,y in zip(vals,pred):assert abs(x-float(y))<=max(abs(float(y))*2e-7,1e-90),(row,x,y)
   if U0:assert abs(float(stats[2].rstrip('%'))-100*float(loss/U0))<=max(2e-7*abs(100*float(loss/U0)),1e-90)
   else:assert stats[2]=='—'
   assert pg.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.y>=0&&b.x+b.width<=v.width&&b.y+b.height<=v.height})")
  for k,v in [('C1',''),('C2','0'),('V1','1e-10'),('V2','101')]:
   pg.locator('#reset').click();pg.locator('#'+k).fill(v);pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(width,'PASS 14 independent charge/energy cases, exact near equal/cancellation, 4 invalid and stale')
 b.close()
