from common import *
from PIL import Image
import numpy as np,io
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  pg.locator('#shape').select_option('bars');pg.locator('#dx').select_option('104');pg.locator('#blur').select_option('0')
  for mode in ['box','drop']:
   e=pg.locator('#'+mode);b=e.bounding_box();s=e.locator('svg').bounding_box();img=np.array(Image.open(io.BytesIO(e.screenshot())).convert('RGB'));print(w,mode,b,s,img.shape)
   y,x=np.where(np.ptp(img.astype(int),axis=2)>1)
   out=(x>=90);print('colored outside x>=90: count',out.sum(),'bounds',(x[out].min(initial=999),x[out].max(initial=-1),y[out].min(initial=999),y[out].max(initial=-1)),'top/right corners',img[0,-1],img[-1,-1])
   Image.fromarray(img).save(Path(__file__).with_name(f'p619-native-{w}-{mode}.png'))
