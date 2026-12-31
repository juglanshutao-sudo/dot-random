import sys,runpy,math
from pathlib import Path
def exercise(page,p):
 def setp(sx,sy,a,t,L,n):
  for k,v in [('sx',sx),('sy',sy),('a',a),('t',t),('L',L),('n',n)]:page.locator('#'+k).fill(str(v))
  page.locator('#solve').click()
 setp(.5,2,2,0,12,64);v=list(map(float,page.locator('#metrics b').all_text_contents()));assert v[:3]==[.5,2,1] and v[3]<1e-6
 setp(.5,2,2,5,4,128);v=list(map(float,page.locator('#metrics b').all_text_contents()));assert abs(v[0]-4.5)<1e-5 and abs(v[1]-math.sqrt(24))<1e-5 and abs(v[2]-1)<1e-7 and v[3]>.2
 assert page.locator('#diagram rect').count()==802 and page.locator('#graph polyline').count()==2 and len(page.locator('#graph polyline').first.get_attribute('points').split())==129
 setp(.5,2,2,5,4,100);assert page.locator('#metrics b').count()==0
 page.locator('#reset').click();assert page.locator('#sx').input_value()=='0.8'
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
