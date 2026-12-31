from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P697-oracle.py'))).load_module()
with pages()as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for h,i,v in [('auto',40,25),('160',20,10),('200',32,25),('auto',32,0)]:
   for id,x in [('h',h),('item',i),('pct',v)]:p.select_option('#'+id,value=str(x))
   r=p.evaluate('record');assert [r[k]for k in ['h','item','pct']]==[h,i,v];R.check(r)
   for mode in ['grid','flex']:
    a=p.locator('#'+mode).evaluate("e=>{let r=e.getBoundingClientRect(),a=[...e.children].map(x=>x.getBoundingClientRect());return [r.height,a[1].top-a[0].bottom,a[2].top-a[1].bottom,a[2].bottom-r.top,getComputedStyle(e).rowGap]}")
    v0=r['out'][mode];assert a==[v0['height'],*v0['gaps'],v0['end'],f'{v}%']
  done(p,e,req,w,'4 actual autosize and fixed-height percent gap controls, directly measured item edges/rowGap/both layouts')
