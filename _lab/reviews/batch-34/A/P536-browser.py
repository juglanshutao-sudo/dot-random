from common import *
import cmath,math,re,numpy as np
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  pg.set_default_timeout(90000)
  rvals=pg.locator('#range option').evaluate_all('(xs)=>xs.map(e=>e.value)')
  hvals=pg.locator('#height option').evaluate_all('(xs)=>xs.map(e=>e.value)')
  for r in rvals:
   for h in hvals:
    a=float(r)*math.pi/2;b=float(h);x=.73*a;y=-.83*b
    pg.evaluate('v=>{for(let [id,x] of Object.entries(v)){let el=document.getElementById(id);el.value=String(x);el.dispatchEvent(new Event("input",{bubbles:true}))}if(document.querySelectorAll("#w path").length)throw Error("stale");document.getElementById("apply").click()}',dict(range=r,height=h,x=x,y=y))
    texts=pg.locator('#result span').all_inner_texts();vals=list(map(float,re.findall(r'[-+]?\d+\.\d+(?:e[-+]\d+)?',' '.join(texts))))
    z=complex(x,y);v=cmath.sin(z);d=abs(cmath.cos(z));assert len(vals)==4 and np.allclose(vals,[v.real,v.imag,d,d*d],rtol=6e-5,atol=6e-6)
    for key in ['z','w']:
     paths=pg.locator('#'+key+' path[fill="none"]').evaluate_all('(xs)=>xs.map(x=>x.getAttribute("d"))');assert len(paths)==18
     s=min(420/(2*a),330/(2*b)) if key=='z' else min(420/(2*math.cosh(b)),330/(2*math.sinh(b)))
     for i,path in enumerate(paths):
      pts=[tuple(map(float,pt.split())) for pt in re.findall(r'[ML]([^ML]+)',path)];assert len(pts)==161
      idx=i//2
      for j in (0,37,80,143,160):
       u=complex(-a+2*a*idx/8,-b+2*b*j/160) if i%2==0 else complex(-a+2*a*j/160,-b+2*b*idx/8)
       v=u if key=='z' else cmath.sin(u);assert np.allclose(pts[j],[240+v.real*s,200-v.imag*s],atol=.00051,rtol=0)
  pg.locator('#critical').click();assert '临界点' in pg.locator('#status').inner_text()
  # actual click on left panel center (origin), deterministic transform
  box=pg.locator('#z').bounding_box();pg.locator('#z').click(position={'x':box['width']/2,'y':box['height']/2});assert abs(float(pg.locator('#x').input_value()))<.05 and abs(float(pg.locator('#y').input_value()))<.05
  pg.locator('#x').fill('100');pg.locator('#apply').click();assert '范围' in pg.locator('#status').inner_text() and pg.locator('#w path').count()==0
  print('PASS actual offline',w,'all',len(rvals)*len(hvals),'settings; exact labels, 18 lines×5 sample coords each panel, stale, critical, click, bounds')
