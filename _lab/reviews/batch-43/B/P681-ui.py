from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P681-oracle.py'))).load_module()
with pages()as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for W,n,m,o in [(96,40,'auto','clip'),(160,24,'0','visible'),(224,8,'auto','auto'),(96,40,'auto','hidden'),(160,24,'auto','visible')]:
   for id,v in [('w',W),('n',n),('min',m),('overflow',o)]:p.select_option('#'+id,value=str(v))
   r=p.evaluate('record');assert [r[k]for k in ['w','n','min','overflow']]==[W,n,m,o];R.check(r)
   a=p.evaluate("()=>{let e=document.querySelector('#item'),row=document.querySelector('#row'),m=document.querySelector('#measure');return [row.getBoundingClientRect().width,e.getBoundingClientRect().width,m.getBoundingClientRect().width,e.scrollWidth,row.scrollWidth,getComputedStyle(e).minWidth,getComputedStyle(e).overflow]}")
   assert a==[W,r['actual'],r['intrinsic'],r['itemScroll'],r['rowScroll'],'auto'if m=='auto'else'0px',o]
  done(p,e,req,w,'5 actual width/text/min/overflow configurations independent physical DOM geometry and computed min/overflow')
