from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('wrap',str(Path(__file__).with_name('P553-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,width in [(8,240),(28,120),(16,180)]:
   p.select_option('#n',str(n));p.select_option('#w',str(width))
   one,full=p.evaluate('''()=>['one','full'].map(id=>document.getElementById(id).getBoundingClientRect().width)''')
   for m in ['normal','break-word','anywhere']:
    a=p.evaluate('''m=>{let x=document.getElementById(m),q=c=>x.querySelector(c),r=c=>q(c).getBoundingClientRect();return{min:r('.probe').width,track:r('.token').width,sideX:r('.side').x-r('.grid').x,fixedHeight:r('.fixed').height,gridWidth:r('.grid').width}}''',m)
    R.verify(dict(n=n,w=width,mode=m,one=one,full=full,**a))
   assert p.locator('.case .metric').count()==3
  done(p,e,req,w,'3 fresh widths/token sizes; all three native min-content/grid/fixed-width behavior and actual metric panels')
