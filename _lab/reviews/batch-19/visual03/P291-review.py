from pathlib import Path
from playwright.sync_api import sync_playwright
import mpmath as mp,os,hashlib,sys
mp.mp.dps=70
p=Path(__file__).parent;f=Path(sys.argv[1]) if len(sys.argv)>1 else p/'P291-v0.1.0-input.html'; print('SHA',hashlib.sha256(f.read_bytes()).hexdigest())
def oracle(Vs,R1,R2,R3,RL,mode):
 # Direct independent linear KCL 2x2 solve at finite load, separate exact open and short.
 def ls(V,rs):
  if rs is None: return mp.lu_solve(mp.matrix([[1/R1+1/R2+1/R3,-1/R3],[-1/R3,1/R3]]),mp.matrix([V/R1,0]))[1],0
  if rs==0:vn=mp.lu_solve(mp.matrix([[1/R1+1/R2+1/R3]]),mp.matrix([V/R1]))[0];return 0,vn/R3
  a,b=mp.lu_solve(mp.matrix([[1/R1+1/R2+1/R3,-1/R3],[-1/R3,1/R3+1/rs]]),mp.matrix([V/R1,0]));return b,b/rs
 Vth,_=ls(Vs,None);_,In=ls(Vs,0)
 # Unit current into port with zero source
 Rth=mp.lu_solve(mp.matrix([[1/R1+1/R2+1/R3,-1/R3],[-1/R3,1/R3]]),mp.matrix([0,1]))[1]
 V,I=ls(Vs,RL if mode=='load' else None if mode=='open' else 0)
 return [Vth,Rth,In],[V,I,V*I]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  pg=b.new_page(viewport={'width':width,'height':900});err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto(f.as_uri())
  cases=[('12','10','20','5','10','load'),('-12','10','20','5','10','load'),('0','10','20','5','10','load'),('100','.001','1e6','.001','1e6','load'),('-100','1e6','.001','1e6','.001','load'),('12','10','20','5','10','open'),('12','10','20','5','10','short'),('-100','.001','1e6','.001','1','short'),('100','1e6','.001','1e6','1','open'),('0','1e6','.001','1e6','1','open'),('0','1e6','.001','1e6','1','short'),('1','1e6','1e6','1e6','1e6','load'),('1','.001','.001','.001','.001','load')]
  for row in cases:
   mode=row[-1];pg.locator('#mode').select_option('load')
   for k,v in zip(['Vs','R1','R2','R3','RL'],row):pg.locator('#'+k).fill(v)
   pg.locator('#mode').select_option(mode)
   assert pg.locator('#stats b').count()==0;pg.locator('#solve').click()
   pred,output=oracle(*map(mp.mpf,row[:-1]),mode);values=list(map(float,pg.locator('#stats b').all_inner_texts()));out=list(map(float,pg.locator('#result td:not(:first-child)').all_inner_texts()))
   for x,y in zip(values+out,pred+output*3):assert abs(x-float(y))<=max(abs(float(y))*2e-6,1e-24),(row,x,y)
   assert pg.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.y>=0&&b.x+b.width<=v.width&&b.y+b.height<=v.height})")
  pg.locator('#reset').click();pg.locator('#match').click();r=float(pg.locator('#RL').input_value());assert abs(r-35/3)<1e-10
  for row in [('','2','1','1','1'),('1','0','1','1','1'),('1','1','1','1','.0009'),('101','1','1','1','1')]:
   for k,v in zip(['Vs','R1','R2','R3','RL'],row):pg.locator('#'+k).fill(v)
   pg.locator('#solve').click();assert pg.locator('#stats b').count()==0
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(width,'PASS 13 direct node matrix cases, ideal match, 4 invalid, stale and labels')
 b.close()
