from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('stock',str(Path(__file__).with_name('P605-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a,t in [([(1,0),(2,3),(5,1)],6),([(2,0),(5,1)],1),([(10,8),(1,0)],0),([(1,8),(4,8),(15,8),(25,8),(50,8),(100,8)],200)]:
   p.fill('#a','\n'.join(f'{v} {c}'for v,c in a));p.fill('#t',str(t));assert p.locator('#table tr').count()==0;p.click('#go')
   v=R.optimum([{'v':x,'c':c}for x,c in a],t)
   assert '最优 '+('无组合'if v is None else str(v)+' 枚') in p.locator('#result').inner_text()
   assert p.locator('#table tbody tr').count()==len(a)
  p.fill('#a','1 9');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 fresh actual bounded stocks incl greedy false failure, unreachable/target0/max inventory, stale invalid')
