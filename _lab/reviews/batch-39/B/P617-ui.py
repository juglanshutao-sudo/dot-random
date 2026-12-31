from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('grid',str(Path(__file__).with_name('P617-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,k in [(3,0),(4,2),(3,1)]:
   p.select_option('#n',str(n));p.select_option('#pattern',str(k));s=p.evaluate('M.sets['+str(k)+']')
   for mode in ['sparse','dense']:
    a=p.evaluate('''x=>{let [id,n,s]=x,e=document.getElementById(id),b=e.getBoundingClientRect(),c=(b.width-(n-1)*6)/n;let items=[...e.children].map((b0,i)=>{let r=b0.getBoundingClientRect();return {id:i+1,row:Math.round((r.y-b.y)/48),col:Math.round((r.x-b.x)/(c+6))}});return{id,n,s,items,dom:[...e.children].map(x=>+x.textContent),visual:items.slice().sort((a,b)=>a.row-b.row||a.col-b.col).map(x=>x.id)}}''',[mode,n,s])
    R.check(a)
    p.locator('#'+mode+'1').focus()
    for i in range(1,7):
     assert p.evaluate('document.activeElement.id')==mode+str(i)
     if i<6:p.keyboard.press('Tab')
  done(p,e,req,w,'3 fresh pattern/columns across both native placement modes; actual geometry and six Tab steps DOM order')
