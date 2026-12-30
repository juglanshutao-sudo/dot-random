from pathlib import Path
from playwright.sync_api import sync_playwright
from decimal import Decimal as D,getcontext
import os,hashlib,sys
getcontext().prec=100
p=Path(__file__).parent;f=(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p/'P386-v0.1.0-input.html');print('SHA',hashlib.sha256(f.read_bytes()).hexdigest())
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  pg=b.new_page(viewport={'width':width,'height':900});err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto(f.as_uri())
  cases=[('4','2','2','1','.7','1000'),('4','2','2','1','1.3','1000'),('4','3','2','1','1.25','1000'),('4','3','2','1','1.2500000000000002','1000'),('4','3','2','1','1.2499999999999998','1000'),('.4','.3','.2','.1','.125','1000'),('.4','.3','.2','.1','.12500000000000003','1000'),('.4','.3','.2','.1','.12499999999999999','1000'),('100','100','100','.01','100','2000'),('.01','.01','100','99.99','100','100'),('100','.01','100','99.999','0','2000'),('9.7','6.5','4.3','2.11','3.97','1027'),('3','6','4','1','3.5','1000')]
  for row in cases:
   for k,v in zip(['L','B','H','T','KG','rho'],row):pg.locator('#'+k).fill(v)
   assert pg.locator('#stats b').count()==0;pg.locator('#solve').click()
   L,B,H,T,KG,R=map(D,row);vol=L*B*T;I=L*B**3/12;KB=T/2;BM=I/vol;KM=KB+BM;GM=KM-KG;GML=KB+B*L**3/12/vol-KG
   vals=list(map(float,pg.locator('#stats b').all_inner_texts()+pg.locator('#table td:nth-child(2)').all_inner_texts()))
   pred=[GM,BM,R*vol,vol,I,KB,KM,GML]
   for x,y in zip(vals,pred):assert abs(x-float(y))<=max(abs(float(y))*2e-7,1e-90),(row,x,y)
   status=pg.locator('#status').inner_text()
   if GM==0:assert '中性' in status
   elif GM>0:assert '恢复' in status
   else:assert '不稳定' in status
   assert pg.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.y>=0&&b.x+b.width<=v.width&&b.y+b.height<=v.height})")
  for k,v in [('L',''),('B','0'),('T','2'),('KG','3'),('rho','2001')]:
   pg.locator('#reset').click();pg.locator('#'+k).fill(v);pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(width,'PASS 13 independent Decimal geometry cases, near neutral and extreme, invalid & stale')
 b.close()
