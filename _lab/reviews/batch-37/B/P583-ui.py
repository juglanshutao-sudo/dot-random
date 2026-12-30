from native import *
from importlib.machinery import SourceFileLoader
import numpy as np
R=SourceFileLoader('sphere',str(Path(__file__).with_name('P583-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,r in [(8,'.8'),(12,'1.2'),(16,'1')]:
   p.select_option('#n',str(n));p.select_option('#r',r);assert p.locator('#obj').is_disabled()
   p.click('#run');z=p.evaluate('r');assert z['n']==n and z['r']==float(r);R.check(z)
   assert p.locator('#mesh').evaluate('c=>c.getContext("2d").getImageData(0,0,c.width,c.height).data.some(v=>v!==0)')
   p.locator('#angle').fill('73')
  with p.expect_download() as dl:p.click('#obj')
  lines=Path(dl.value.path()).read_text().splitlines();V=np.array([[float(x)for x in t.split()[1:]]for t in lines if t.startswith('v ')])
  F=[[int(x)for x in t.split()[1:]]for t in lines if t.startswith('f ')]
  assert np.allclose(V,np.array(z['tris']).reshape(-1,3),rtol=0,atol=1e-12)
  assert F==[[3*i+1,3*i+2,3*i+3]for i in range(len(z['tris']))]
  p.select_option('#n','24');assert p.locator('#obj').is_disabled()
  done(p,e,req,w,'3 fresh actual sphere mesh selections/rotate, independent determinant volume, welded topology, actual OBJ exact vertices/faces, stale')
