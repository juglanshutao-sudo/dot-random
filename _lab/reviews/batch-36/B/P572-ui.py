from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('svgpath',str(Path(__file__).with_name('P572-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for shape,di,o in [('line','forward','60'),('line','reverse','40%'),('curve','forward','20%'),('curve','reverse','60%')]:
   p.select_option('#shape',shape);p.select_option('#dir',di);p.select_option('#offset',o)
   z=p.evaluate('record');R.check(z)
   # Direct independently read native SVG character positions and current offset.
   a=p.evaluate('''()=>{let x=document.getElementById('label');return {off:document.getElementById('tp').getAttribute('startOffset'),chars:Array.from({length:x.getNumberOfChars()},(_,i)=>{let s=x.getStartPositionOfChar(i),t=x.getEndPositionOfChar(i);return[[s.x,s.y],[t.x,t.y],x.getRotationOfChar(i)]})}}''')
   assert a['off']==o and a['chars']==[[r['start'],r['end'],r['rotation']]for r in z['chars']]
   assert p.locator('#rows tr').count()==4
  done(p,e,req,w,'4 fresh SVG line/curve directions offsets, independent path arc geometry and direct native char positions')
