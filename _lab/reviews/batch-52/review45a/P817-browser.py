from pathlib import Path
import sys,runpy
def exercise(page,p):
 for b,n,x in [('-0.8','8','0.53'),('0','16','0.6'),('3','128','0.37')]:
  for k,v in [('b',b),('n',n),('x',x)]:page.locator('#'+k).fill(v)
  page.locator('#solve').click(); assert '已计算' in page.locator('#status').inner_text()
  y=[float(v) for v in page.locator('#metrics b').all_inner_texts()];a=float(b);xx=float(x)
  assert abs(y[0]+a*y[0]**2/2-(1+a/2)*xx)<1e-6 and abs(y[2]-(1+a/2))<1e-6
  assert page.locator('#graph polyline').count()==2 and all(len(x.split())==81 for x in page.locator('#graph polyline').evaluate_all('(xs)=>xs.map(x=>x.getAttribute("points"))'))
  if a==0:assert abs(y[0]-y[1])<1e-7 and abs(y[2]-y[3])<1e-7
 page.locator('#n').fill('3');page.locator('#solve').click();assert '范围' in page.locator('#status').inner_text() and page.locator('#metrics b').count()==0
 page.locator('#reset').click();assert page.locator('#metrics b').count()==4
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
