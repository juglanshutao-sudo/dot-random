from common import *
from importlib.machinery import SourceFileLoader
from PIL import Image
import numpy as np,io
R=SourceFileLoader('R',str(Path(__file__).with_name('P587-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  maxerr=0
  for a,pair in [(.25,0),(1,1),(.5,1)]:
   pg.locator('#a').select_option(str(a));pg.locator('#pair').select_option(str(pair))
   rows=pg.locator('#rows tr').all();assert len(rows)==8
   for mode,key in [('alpha','alpha'),('luminance','luminance')]:
    assert pg.locator('#'+key+' .layer').evaluate('e=>getComputedStyle(e).maskMode')==mode
    # actual native separate visual panels, never alter source CSS.
    im=np.array(Image.open(io.BytesIO(pg.locator('#'+key).screenshot())).convert('RGB'));h,wi,_=im.shape
    for i,col in enumerate(R.P):
     cov,pred=R.ref(col,a,pair,mode);cells=rows[i].locator('td').all_inner_texts()
     assert abs(float(cells[1 if mode=='alpha' else 2])-cov)<=.00051
     assert list(map(int,cells[3 if mode=='alpha' else 4].split(',')))==pred.tolist()
     x=int((i+.5)*wi/8);pixels=im[h//2-1:h//2+2,x-1:x+2].astype(int);err=np.max(abs(pixels-pred));assert err<=3,(a,pair,mode,i,pred,pixels)
     maxerr=max(maxerr,err)
  print('PASS actual offline',w,'3 configurations, 48 native panel swatch centers with 3x3 pixel patches + UI predictions, max channel err',maxerr)
