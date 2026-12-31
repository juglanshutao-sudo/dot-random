import sys,runpy,math
from pathlib import Path
def exercise(page,p):
 def setp(q,n,dt):
  for k,v in [('q',q),('n',n),('dt',dt)]:page.locator('#'+k).fill(str(v))
  page.locator('#solve').click()
 setp(0,128,.025);v=list(map(float,page.locator('#metrics b').all_text_contents()));assert all(abs(x-2*math.pi)<1e-5 for x in v)
 setp(-.95,512,.005);v=list(map(float,page.locator('#metrics b').all_text_contents()));assert v[0]>2*math.pi and abs(v[0]-v[1])<.001
 setp(3,128,.1);v=list(map(float,page.locator('#metrics b').all_text_contents()));assert 0<v[0]<2*math.pi and v[3]<0
 assert page.locator('#graph polyline').count()==2 and len(page.locator('#graph polyline').first.get_attribute('points').split())==81
 setp(-1,128,.025);assert page.locator('#metrics b').count()==0
 page.locator('#reset').click();assert page.locator('#q').input_value()=='0.8'
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
