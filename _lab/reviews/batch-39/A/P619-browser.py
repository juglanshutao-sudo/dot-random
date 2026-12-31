from common import *
from importlib.machinery import SourceFileLoader
from PIL import Image
import numpy as np,io
R=SourceFileLoader('R',str(Path(__file__).with_name('P619-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  # 3 shapes / 2 blur values, alternating offsets; directly screenshot independent visible panels.
  for i,s in enumerate(['solid','bars','ring']):
   for blur in [0,3]:
    dx=92 if (i+blur)%2 else 104
    pg.locator('#shape').select_option(s);pg.locator('#dx').select_option(str(dx));pg.locator('#blur').select_option(str(blur))
    for mode in ['box','drop']:
     im=np.array(Image.open(io.BytesIO(pg.locator('#'+mode).screenshot())).convert('RGB'))
     # Crop only extraneous outline row from fractional CSS origin, verified by visible native screenshot chroma mask.
     bad=np.where(np.max(np.ptp(im[:,90:].astype(int),axis=2),axis=1)>1)[0]
     assert set(bad)<= {0,len(im)-1},bad
     top=1 if 0 in bad else 0;bot=1 if len(im)-1 in bad else 0
     im=im[top:len(im)-bot]
     assert im.shape==(100,224,3),im.shape
     count,bbox,dark,area=R.stats(im,s,dx,blur,mode)
     assert str(area) in pg.locator('#summary').inner_text()
     css=pg.locator('#'+mode+' svg').evaluate('e=>[getComputedStyle(e).boxShadow,getComputedStyle(e).filter]')
     assert (css[0]=='none')==(mode=='drop') and (css[1]=='none')==(mode=='box')
  print('PASS actual offline',w,'12 direct native box/drop screenshots, exact no-blur per-pixel masks and blurred counts/blackness, geometry text/computed styles')
