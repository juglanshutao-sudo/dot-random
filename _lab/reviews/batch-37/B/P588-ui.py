from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('rangecheck',str(Path(__file__).with_name('P588-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for i,raw in [(0,'3'),(1,'-2'),(2,'.7'),(3,'8'),(3,'4e0'),(2,'bad')]:
   p.select_option('#preset',str(i));p.fill('#raw',raw);assert p.evaluate('last===null')
   p.click('#assign');z=p.locator('#slider').evaluate('e=>[e.valueAsNumber,e.validity.stepMismatch,e.validity.rangeUnderflow,e.validity.rangeOverflow]')
   assert abs(z[0]-R.predict(raw,i))<1e-8 and z[1:]==[False,False,False]
   assert '实际 value=' in p.locator('#actual').inner_text()
  p.select_option('#preset','3');p.locator('#slider').focus();p.keyboard.press('Home');assert p.locator('#slider').evaluate('e=>e.valueAsNumber')==1
  p.keyboard.press('ArrowRight');assert p.locator('#slider').evaluate('e=>e.valueAsNumber')==4 and p.evaluate('last===null')
  p.keyboard.press('End');assert p.locator('#slider').evaluate('e=>e.valueAsNumber')==7
  p.click('#batch');assert p.locator('#rows tr').count()==10
  done(p,e,req,w,'6 fresh native sanitizer values and actual keyboard Home/Arrow/End, user event reference invalidation, batch')
