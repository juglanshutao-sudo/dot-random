from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('zoom',str(Path(__file__).with_name('P571-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for s,o in [(.5,'center'),(1.25,'end'),(2,'start')]:
   p.select_option('#scale',str(s));p.select_option('#origin',o)
   for m in ['transform','zoom']:
    a=p.evaluate('''id=>{let r=document.getElementById(id),e=r.querySelector('.target'),b=r.querySelector('.sibling'),x=r.getBoundingClientRect(),y=e.getBoundingClientRect(),z=b.getBoundingClientRect(),s=getComputedStyle(e);return{rect:[y.x-x.x,y.y-x.y,y.width,y.height],offset:[e.offsetWidth,e.offsetHeight],siblingX:z.x-x.x,footprint:[x.width,x.height],cssZoom:s.zoom,transform:s.transform}}''',m)
    R.check(dict(mode=m,s=s,o=o,**a))
    assert (a['transform']=='none')==(m=='zoom')
   assert p.locator('#transformResult').inner_text() and p.locator('#zoomResult').inner_text()
  p.click('#batch');assert p.locator('#table tr').count()==36
  done(p,e,req,w,'3 actual fresh zoom/transform controls, six native rect/property/layout comparisons and matrix table')
