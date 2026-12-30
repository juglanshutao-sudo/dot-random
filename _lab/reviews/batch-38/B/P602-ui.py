from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('flow',str(Path(__file__).with_name('P602-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for f,h,d in [(144,0,'right'),(48,168,'left'),(96,24,'right')]:
   p.select_option('#f',str(f));p.select_option('#h',str(h));p.select_option('#dir',d)
   for id in ['normal','root']:
    v=p.evaluate('''id=>{let e=document.getElementById(id),a=e.getBoundingClientRect(),b=e.querySelector('.floating').getBoundingClientRect(),n=e.nextElementSibling.getBoundingClientRect();return {parent:a.height,parentWidth:a.width,floatX:b.x-a.x,floatBottom:b.bottom-a.y,nextY:n.y-a.y,overflow:Math.max(0,b.bottom-a.bottom),display:getComputedStyle(e).display}}''',id)
    assert v['display']==('flow-root'if id=='root'else'block')
    R.check(dict(id=id,f=f,h=h,d=d,**v))
   assert p.locator('#rows tr').count()==2
  done(p,e,req,w,'3 fresh native float/inflow/side settings and direct BFC height/sibling/overflow geometry')
