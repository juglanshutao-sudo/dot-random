from common import *
from importlib.machinery import SourceFileLoader
from PIL import Image
import numpy as np,io
R=SourceFileLoader('R',str(Path(__file__).with_name('P635-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  maxerr=0
  for a,m,pair in [(.25,'screen',1),(.5,'multiply',0),(1,'multiply',1),(1,'normal',0)]:
   pg.locator('#a').select_option(str(a));pg.locator('#mode').select_option(m);pg.locator('#pair').select_option(str(pair))
   rows=pg.locator('#rows tr').all();assert len(rows)==8
   for iso,key in [(False,'auto'),(True,'isolate')]:
    assert pg.locator('#'+key+' .group').evaluate('e=>getComputedStyle(e).isolation')==key
    assert pg.locator('#'+key+' .overlay').evaluate('e=>getComputedStyle(e).mixBlendMode')==m
    im=np.array(Image.open(io.BytesIO(pg.locator('#'+key).screenshot())).convert('RGB'));h,wi,_=im.shape
    for i,s in enumerate(R.S):
     for inside,y in [(False,int(.25*h)),(True,int(.75*h))]:
      ex=R.ref(s,R.P[pair][inside],a,m,iso,inside);x=int((i+.5)*wi/4);actual=im[y-1:y+2,x-1:x+2].astype(int);err=np.max(abs(actual-ex));assert err<=3,(w,iso,a,m,pair,i,inside,actual,ex);maxerr=max(err,maxerr)
      cells=rows[i*2+inside].locator('td').all_inner_texts();assert list(map(int,cells[3 if iso else 2].split(',')))==ex
  print('PASS actual offline',w,'4 configurations, separate visible auto/isolate panels, upper/lower 64 centers each 3×3 actual PNG and UI, max channel diff',maxerr)
