from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('textlength',str(Path(__file__).with_name('P586-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for t,L in [('AXIS',40),('AXIS-7',180),('AXIS-7',80)]:
   p.select_option('#txt',t);p.select_option('#len',str(L))
   actual=p.evaluate('''()=>['natural','spacing','glyphs'].map(id=>{let e=document.getElementById(id),chars=Array.from({length:e.getNumberOfChars()},(_,i)=>{let a=e.getStartPositionOfChar(i),b=e.getEndPositionOfChar(i);return{a:[a.x,a.y],b:[b.x,b.y]}});return{id,chars,span:chars.at(-1).b[0]-chars[0].a[0]}})''')
   R.check(dict(t=t,len=L,actual=actual))
   assert p.locator('#rows tr').count()==3*len(t)
  done(p,e,req,w,'3 fresh textLength shrink/stretch choices; 9 actual SVG char geometries and native DOM APIs')
