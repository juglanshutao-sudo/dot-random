from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('columns',str(Path(__file__).with_name('P585-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,a,c in [(2,7,9),(3,4,3),(3,10,6)]:
   p.select_option('#n',str(n));p.select_option('#before',str(a));p.select_option('#after',str(c))
   for id in ['none','all']:
    z=p.evaluate('''id=>{let e=document.getElementById(id),r=e.getBoundingClientRect();return{box:[r.width,r.height],items:[...e.children].map(x=>({name:x.textContent,rects:[...x.getClientRects()].filter(q=>q.width&&q.height).map(q=>[q.x-r.x,q.y-r.y,q.width,q.height])}))}}''',id)
    R.check(dict(id=id,n=n,a=a,b=c,**z))
   assert p.locator('#rows tr').count()==2*(a+c+1)
  done(p,e,req,w,'3 fresh native multicol balances and heading span, both actual DOM geometry and live table')
