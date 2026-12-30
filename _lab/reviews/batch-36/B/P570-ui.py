from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('scroll',str(Path(__file__).with_name('P570-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for i,block,pad,m,ini in [(5,'start',20,10,0),(10,'center',40,20,120),(1,'end',40,20,240),(5,'nearest',0,0,120),(5,'nearest',20,10,240),(5,'nearest',40,10,120),(5,'nearest',40,20,120)]:
   for id,v in [('target',i),('block',block),('p',pad),('m',m),('init',ini)]:p.select_option('#'+id,str(v))
   assert p.evaluate('last===null')
   p.click('#run');a=p.evaluate('last');v=R.check(a)
   assert '扩展盒几何参考 '+str(v)+'px' in p.locator('#result').inner_text()
   assert ('与实际不同' in p.locator('#result').inner_text())==(v!=a['after'])
   if v!=a['after']:print('native separately disclosed nearest',w,pad,m,v,a['after'],flush=True)
   actual=p.evaluate('''i=>{let s=document.getElementById('scroller'),e=document.getElementById('i'+i),x=s.getBoundingClientRect(),y=e.getBoundingClientRect();return [s.scrollTop,y.y-x.y,y.bottom-x.y,s.scrollHeight-s.clientHeight,getComputedStyle(s).scrollPaddingBlockStart,getComputedStyle(e).scrollMarginBlockStart]}''',i)
   assert actual==[a['after'],a['top'],a['bottom'],a['max'],f'{pad}px',f'{m}px']
  done(p,e,req,w,'7 fresh native alignments incl clamp/nearest/center/stale, direct scrollTop and computed margin/padding')
