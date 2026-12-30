from common import *
from importlib.machinery import SourceFileLoader
from PIL import Image
import numpy as np,io
R=SourceFileLoader('R',str(Path(__file__).with_name('P603-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  maxerr=0
  for a,b in [(.25,2),(.5,1),(1,0)]:
   pg.locator('#a').select_option(str(a));pg.locator('#b').select_option(str(b));rows=pg.locator('#rows tr').all();assert len(rows)==8
   for j,mode in enumerate(R.MODES):
    assert pg.locator('#'+mode).evaluate('e=>getComputedStyle(e).backgroundBlendMode')==mode
    im=np.array(Image.open(io.BytesIO(pg.locator('#'+mode).screenshot())).convert('RGB'));h,wi,_=im.shape
    for i,s in enumerate(R.S):
     pred=R.ref(s,R.B[b],a,mode);cells=rows[i].locator('td').all_inner_texts();assert list(map(int,cells[j+1].split(',')))==pred
     x=int((i+.5)*wi/8);actual=im[h//2-1:h//2+2,x-1:x+2].astype(int);err=int(np.max(abs(actual-pred)));assert err<=3,(a,b,mode,i,actual,pred);maxerr=max(err,maxerr)
  print('PASS actual offline',w,'3 settings, three separate native panels, 72 swatch centers ×3×3 actual pixels and UI, max error',maxerr)
