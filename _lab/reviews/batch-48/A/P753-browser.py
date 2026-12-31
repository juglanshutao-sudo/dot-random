import sys,runpy,math
from pathlib import Path
def exercise(page,p):
 def setp(h,m,n,x,y):
  for k,v in [('h',h),('m',m),('n',n),('x',x),('y',y)]:page.locator('#'+k).fill(str(v))
  page.locator('#solve').click()
 setp(1,2,32,.75,1);v=list(map(float,page.locator('#metrics b').all_text_contents()));assert abs(v[0]+1)<1e-7 and abs(v[1]+1)<1e-7
 setp(2,3,80,.3,0);v=list(map(float,page.locator('#metrics b').all_text_contents()));assert v[:3]==[0,0,0]
 setp(.5,3,80,.53,.75);v=list(map(float,page.locator('#metrics b').all_text_contents()));assert v[0]<0 and abs(v[0]-v[1])<.01
 assert page.locator('#graph polyline').count()==2 and len(page.locator('#graph polyline').first.get_attribute('points').split())==81
 setp(.5,3,7,.53,.75);assert page.locator('#metrics b').count()==0
 page.locator('#reset').click();assert page.locator('#m').input_value()=='2'
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
