from native import *
from importlib.machinery import SourceFileLoader
import numpy as np
R=SourceFileLoader('R',str(Path(__file__).with_name('P663-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for deg,width,noise,seed in [(15,.6,0,19),(45,1.5,8,7),(90,.6,2,19)]:
   for id,v in [('deg',deg),('width',width),('noise',noise),('seed',seed)]:p.select_option('#'+id,value='.6' if id=='width' and v==.6 else str(v))
   assert p.locator('#csv').is_disabled();p.click('#run');r=R.ref(deg,width,noise,seed)
   orig=p.locator('#orig').evaluate("c=>Array.from(c.getContext('2d').getImageData(0,0,c.width,c.height).data).filter((_,i)=>i%4===0)")
   assert np.array_equal(orig,np.clip(np.rint(r['a']),0,255))
   for id,key in [('s','sobel'),('h','scharr')]:
    q=r[key];text=p.locator('#'+id+'m').inner_text();assert f"平均绝对角误差 {q['mean']:.5f}°"in text and f"有效点 {len(q['samples'])-q['zero']} / 零梯度排除 {q['zero']}"in text
   with p.expect_download()as dl:p.click('#csv')
   rows=Path(dl.value.path()).read_text().splitlines()[1:];assert len(rows)==len(r['sobel']['samples'])
   for line,s,h in zip(rows,r['sobel']['samples'],r['scharr']['samples']):
    a=[float(v)if v else None for v in line.split(',')];ex=s+h[1:];assert all(abs(x-y)<1e-9 if x is not None and y is not None else x==y for x,y in zip(a,ex))
  done(p,e,req,w,'3 actual angle/blur/noise/seed configs, original raster and every CSV native query vs independent correlation, stale')
