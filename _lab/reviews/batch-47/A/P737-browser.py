import sys,runpy
from pathlib import Path
def exercise(page,p):
 def setp(u,n):
  page.locator('#u').fill(str(u));page.locator('#n').fill(str(n));page.locator('#solve').click()
 setp(0,128);a=page.locator('#metrics b').all_text_contents();assert a==['0.25','0.25','不定义','0']
 setp(-1,1024);v=page.locator('#metrics b').all_text_contents();assert .04<float(v[0])<.05 and v[2]=='0'
 setp(1,1024);v=page.locator('#metrics b').all_text_contents();assert 1.25<float(v[0])<1.30 and v[2]=='1'
 assert page.locator('#graph polyline').count()==2 and len(page.locator('#graph polyline').first.get_attribute('points').split())==121
 setp(5,17);assert page.locator('#metrics b').count()==0
 page.locator('#reset').click();assert page.locator('#u').input_value()=='1'
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
