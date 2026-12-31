from native import *
import numpy as np
from reference import thin_ref
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,t in [(16,'edge'),(24,'tiny'),(32,'ring')]:
   p.select_option('#n',str(n));p.select_option('#type',t);assert p.locator('#zm').inner_text()=='';p.click('#run')
   a=p.locator('#orig').evaluate("c=>{let a=c.getContext('2d').getImageData(0,0,c.width,c.height).data;return Array.from(a).filter((_,i)=>i%4===0).map(v=>v===61?1:0)}")
   for id,kind,red in [('zs','zhang',201),('gh','guo',36)]:
    out,_=thin_ref(np.array(a,bool).reshape(n,n),kind)
    v=p.locator('#'+id).evaluate("(c,r)=>{let a=c.getContext('2d').getImageData(0,0,c.width,c.height).data;return Array.from(a).filter((_,i)=>i%4===0).map(v=>v===r?1:0)}",red)
    assert np.array_equal(out.ravel(),v)
   p.fill('#step','0');assert p.locator('#om').inner_text()==p.locator('#zm').inner_text();p.click('#next');assert '轮次 1' in p.locator('#status').inner_text()
  done(p,e,req,w,'3 fresh native canvas bitmaps vs vectorized oracle, stale, round step')
