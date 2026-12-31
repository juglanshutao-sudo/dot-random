from common import *
from importlib.machinery import SourceFileLoader
from PIL import Image
import numpy as np
R=SourceFileLoader('R',str(Path(__file__).with_name('P619-independent.py'))).load_module()
for w in [320,1440]:
 for m in ['box','drop']:
  im=np.array(Image.open(Path(__file__).with_name('p619-native-%s-%s.png'%(w,m))))
  bad=np.where(np.max(np.ptp(im[:,90:].astype(int),axis=2),axis=1)>1)[0];assert set(bad)<={0,len(im)-1}
  top=1 if 0 in bad else 0;bot=1 if len(im)-1 in bad else 0;im=im[top:len(im)-bot]
  assert im.shape==(100,224,3)
  print('PASS direct native screenshot',w,m,'outline row crop',R.stats(im,'bars',104,0,m))
