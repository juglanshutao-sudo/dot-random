import sys,runpy,math
from pathlib import Path
def exercise(page,p):
 def setp(a,P,d,n):
  for k,v in [('a',a),('period',P),('depth',d),('n',n)]:page.locator('#'+k).fill(str(v))
  page.locator('#solve').click()
 setp(1,math.pi,0,16)
 v=list(map(float,page.locator('#metrics b').all_text_contents()));assert abs(v[0]-1)<1e-7 and v[1:]==[1,1,0]
 setp(.8,60,4,320);v=list(map(float,page.locator('#metrics b').all_text_contents()))
 assert abs(v[1]-math.exp(-4))<1e-7 and abs(v[2]-v[1])<.0001 and v[3]==-4
 assert page.locator('#graph polyline').count()==2 and len(page.locator('#graph polyline').first.get_attribute('points').split())==81
 setp(.8,60,4,15);assert page.locator('#metrics b').count()==0
 page.locator('#reset').click();assert page.locator('#depth').input_value()=='1'
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
