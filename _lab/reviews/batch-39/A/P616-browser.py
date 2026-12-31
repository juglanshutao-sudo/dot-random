from common import *
from importlib.machinery import SourceFileLoader
import math,numpy as np
R=SourceFileLoader('R',str(Path(__file__).with_name('P616-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for n,a,b in [(1,[0,1],[1,1]),(8,[0,1],[1,2]),(20,[1,3],[3,5]),(20,[1,7],[1,6])]:
   seq=R.farey(n);pg.locator('#n').select_option(str(n));assert pg.locator('#a option').all_inner_texts()==['/'.join(map(str,q)) for q in seq]
   i,j=seq.index(a),seq.index(b);pg.locator('#a').select_option(str(i));pg.locator('#b').select_option(str(j));pg.locator('#view').select_option('pair')
   det,t,rs,d,touch,med=R.ref(a,b);rows=pg.locator('#metrics b').all_inner_texts();assert len(rows)==7 and int(rows[1])==det and abs(float(rows[2])-d)<=5.1e-9 and abs(float(rows[3])-rs)<=5.1e-9
   assert rows[4]==('是' if abs(i-j)==1 else '否') and rows[5]=='/'.join(map(str,med))
   circles=pg.locator('#plot circle').evaluate_all('(xs)=>xs.map(e=>["cx","cy","r"].map(k=>+e.getAttribute(k)))');assert len(circles)==len(seq)+int(t)
   ca,cb=circles[-3:-1] if t else circles[-2:];ra=1/(2*a[1]**2);rb=1/(2*b[1]**2);s=ca[2]/ra;assert abs(cb[2]/s-rb)<1e-12 and abs(math.hypot(ca[0]-cb[0],ca[1]-cb[1])/s-d)<1e-12
   if t:
    x,y,r=circles[-1];assert abs(math.hypot(x-ca[0],y-ca[1])-ca[2])<1e-8 and abs(math.hypot(x-cb[0],y-cb[1])-cb[2])<1e-8
   pg.locator('#view').select_option('full')
  pg.locator('#b').select_option(pg.locator('#a').input_value());assert '不同分数' in pg.locator('#status').inner_text() and pg.locator('#metrics b').count()==0
  pg.locator('#next').click();assert pg.locator('#metrics b').count()==7
  print('PASS actual offline',w,'four orders/pairs incl tangent non-neighbor, all actual Fraction options/geometry/metrics/touch and same-pair/next')
