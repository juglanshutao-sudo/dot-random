import sys,runpy,math
from pathlib import Path
def exercise(page,p):
 def setp(s,t,L,n):
  for k,v in [('s',s),('t',t),('L',L),('n',n)]:page.locator('#'+k).fill(str(v))
  page.locator('#solve').click()
 setp(1,0,16,128);v=list(map(float,page.locator('#metrics b').all_text_contents()));assert abs(v[0]-1)<1e-7 and abs(v[1]-1)<1e-7 and abs(v[2]-1)<1e-7
 setp(.5,6,5,512);v=list(map(float,page.locator('#metrics b').all_text_contents()));assert abs(v[0]-math.sqrt(.25+36))<1e-5 and abs(v[2]-1)<1e-7 and v[3]>.1
 assert page.locator('#graph polyline').count()==2 and len(page.locator('#graph polyline').first.get_attribute('points').split())==513
 setp(.5,6,5,100);assert page.locator('#metrics b').count()==0
 page.locator('#reset').click();assert page.locator('#s').input_value()=='1'
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
