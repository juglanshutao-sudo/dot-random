from native import *
from importlib.machinery import SourceFileLoader
import numpy as np,csv,io
R=SourceFileLoader('R',str(Path(__file__).with_name('P695-oracle.py'))).load_module()
with pages()as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,r,k in [(16,4,0),(32,2,1),(64,1,3)]:
   for id,v in [('n',n),('r',r),('kind',k)]:p.select_option('#'+id,value=str(v))
   z=p.evaluate('latest');assert [z[x]for x in ['n','r','kind']]==[n,r,k];a=R.field(n,k).ravel();z['a']=a.tolist();R.check(z)
   def pix(id):return p.locator('#'+id).evaluate("c=>Array.from(c.getContext('2d').getImageData(0,0,c.width,c.height).data).filter((_,i)=>i%4===0)")
   for id,v in [('orig',a),('g',z['gaussian']),('b',z['box']),('e',10*np.abs(np.array(z['gaussian'])-np.array(z['box'])))]:assert np.array_equal(pix(id),np.floor(255*np.clip(v,0,1)+.5))
   with p.expect_download()as dl:p.click('#export')
   rows=list(csv.DictReader(io.StringIO(Path(dl.value.path()).read_text())));assert len(rows)==1
   for key in ['mae','max','mse']:assert abs(float(rows[0][key])-z[key])<1e-14
  done(p,e,req,w,'3 actual impulse/step/waves, all filter and amplified error raster pixels, actual export metrics')
