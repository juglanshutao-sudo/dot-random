from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('safe',str(Path(__file__).with_name('P601-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for layout,W,a in [('flex',220,'end'),('grid',220,'center'),('grid',80,'end')]:
   p.select_option('#layout',layout);p.select_option('#w',str(W));p.select_option('#align',a)
   for m in ['safe','unsafe']:
    z=p.evaluate('''id=>{let e=document.getElementById(id),b=e.getBoundingClientRect(),c=e.querySelector('.child').getBoundingClientRect(),x=c.x-b.x;return {x,width:c.width,startClip:Math.max(0,-x),endClip:Math.max(0,x+c.width-b.width),css:getComputedStyle(e).justifyContent}}''',m)
    R.check(dict(mode=m,layout=layout,w=W,a=a,**z))
   assert p.locator('#rows tr').count()==2
  done(p,e,req,w,'3 fresh safe/unsafe flex/grid overflow/fit controls, direct actual geometry and native CSS')
