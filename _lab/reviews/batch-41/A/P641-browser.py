from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,math
R=SourceFileLoader('R',str(Path(__file__).with_name('P641-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  hs=pg.locator('#h option').evaluate_all('(xs)=>xs.map(e=>e.value)')
  for h,T in [(.025,50),(.1,100),(.2,200)]:
   hv=next(v for v in hs if float(v)==h);pg.locator('#h').select_option(hv);pg.locator('#T').select_option(str(T));assert pg.locator('#metrics b').count()==0
   pg.locator('#solve').click();out=R.ref(h,T)
   vals=list(map(float,pg.locator('#metrics b').all_inner_texts()));assert np.allclose(vals,[out[0][1][-1],max(abs(out[1][1]-1)),max(abs(out[2][1]-1)),round(T/h)],rtol=6e-5,atol=1e-10)
   for row,(_,E,p0) in zip(pg.locator('#rows tr').all_inner_texts(),out):
    vals=list(map(float,row.split()[1:]));assert np.allclose(vals,[E[-1],max(abs(E-1)),p0[-1]],rtol=6e-5,atol=1e-8)
   for key,f in [('chart',lambda x:np.log10(x[1])),('phase',lambda x:x[2])]:
    a=[f(v) for v in out];lo=min(0,*[min(v) for v in a]);hi=max(0,*[max(v) for v in a])
    if hi-lo<1e-10:lo,hi=-1,1
    n=round(T/h);idx=[j for j in range(n+1) if j%max(1,n//1000)==0 or j==n]
    for path,arr in zip(pg.locator('#'+key+' polyline').evaluate_all('(xs)=>xs.map(e=>e.getAttribute("points"))'),a):
     q=np.array([list(map(float,z.split(','))) for z in path.split()]);assert np.allclose(lo+(228-q[:,1])*(hi-lo)/174,arr[idx],rtol=1e-8,atol=1e-8)
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  print('PASS actual offline',w,'three h,T regimes incl long drift, all plot sampled coords, actual table/metrics/stale/reset')
