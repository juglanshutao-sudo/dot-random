from native import *
from importlib.machinery import SourceFileLoader
import numpy as np,csv,io
R=SourceFileLoader('R',str(Path(__file__).with_name('P679-oracle.py'))).load_module()
with pages()as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,kind,k in [(8,0,4),(16,2,16),(32,3,1),(8,1,64)]:
   p.select_option('#n',value=str(n));p.select_option('#kind',value=str(kind));p.fill('#k',str(k));assert p.locator('#budget').inner_text()==f'{k}/{n*n}'
   rs=p.evaluate('results')
   def pix(id):return p.locator('#'+id).evaluate("c=>Array.from(c.getContext('2d').getImageData(0,0,c.width,c.height).data).filter((_,i)=>i%4===0)")
   raw=R.field(n,kind).ravel();assert np.array_equal(pix('orig'),np.clip(np.floor(raw*255+.5),0,255))
   for t,r in zip(['dct','haar'],rs):
    R.check(dict(n=n,k=k,kind=kind,t=t,a=raw.tolist(),**r))
    assert np.array_equal(pix(t),np.clip(np.floor(np.array(r['r'])*255+.5),0,255))
   with p.expect_download()as dl:p.click('#export')
   v=list(csv.DictReader(io.StringIO(Path(dl.value.path()).read_text())));assert len(v)==2
   for row,r in zip(v,rs):
    assert int(row['k'])==k and int(row['n'])==n
    assert all(abs(float(row[key])-r[key])<1e-14 for key in ['mae','mse','energy'])
  done(p,e,req,w,'4 actual input/budget cases compare both transform data and all canvas RGB, exact export numeric')
