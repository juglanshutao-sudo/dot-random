from pathlib import Path
from playwright.sync_api import sync_playwright
import decimal,os,hashlib,sys
D=decimal.Decimal
decimal.getcontext().prec=70
p=Path(__file__).parent
f=Path(sys.argv[1]) if len(sys.argv)>1 else p/'P275-v0.1.0-input.html'
print('SHA',hashlib.sha256(f.read_bytes()).hexdigest())
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  a=b.new_page(viewport={'width':width,'height':900});err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto(f.as_uri())
  ids=['f','poles','s','sb']
  cases=[('1','32','-.5','.005'),('400','2','1','2'),('50','4','0','.2'),('50','4','.2','.2'),('50','4','-.2','.2'),('25','8','1','.005'),('400','32','.005','.005'),('1','2','1','1'),('1','32','.99','2'),('60','6','.0123','.7'),('60','6','-.0123','.7'),('200','8','0.000000001','1'),('300','14','.999999999','.5')]
  for row in cases:
   for k,v in zip(ids,row):a.locator('#'+k).fill(v)
   assert a.locator('#stats b').count()==0;a.locator('#solve').click()
   F,P,S,SB=map(D,row);ns=D(120)*F/P;nr=ns*(1-S);tor=D(2)*S*SB/(S*S+SB*SB);start=D(2)*SB/(1+SB*SB)
   pred=[ns,nr,tor,abs(S)*F,S,start,ns*(1-SB)]
   got=list(map(float,a.locator('#stats b').all_inner_texts()+a.locator('#result td:nth-child(2)').all_inner_texts()))
   assert len(got)==7
   for x,y in zip(got,pred):assert abs(x-float(y))<=max(1e-12,2e-6*abs(float(y))),(row,x,y)
   assert a.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.y>=0&&b.x+b.width<=v.width&&b.y+b.height<=v.height})")
  for row in [('', '4','.1','.2'),('400','3','.1','.2'),('1','32','1.01','.1'),('1','2','-.5','.0049')]:
   for k,v in zip(ids,row):a.locator('#'+k).fill(v)
   a.locator('#solve').click();assert a.locator('#stats b').count()==0
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req)
  print(width,'PASS 13 independent exact decimal motor cases, 4 invalid, stale and labels')
 b.close()
