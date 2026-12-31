from pathlib import Path
import sys,runpy,math
def exercise(page,p):
 for z,r in [('-5','1.1'),('0','4'),('5','1.1')]:
  page.locator('#z').fill(z);page.locator('#r').fill(r);page.locator('#solve').click()
  s=list(map(float,page.locator('#metrics b').all_inner_texts()));a=float(z)
  assert abs(s[0]-math.sqrt(1+a*a))<1e-5 and abs(s[1]-1/(1+a*a))<1e-5 and abs(s[3]+math.degrees(math.atan(a)))<1e-5
  assert page.locator('#graph polyline').count()>=2
 page.locator('#z').fill('6');page.locator('#solve').click();assert '范围' in page.locator('#status').inner_text()
 page.locator('#reset').click();assert page.locator('#metrics b').count()==4
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
