from pathlib import Path
import sys,runpy
def exercise(page,p):
 for q,n in [('.2',1),('1.58',2),('4.8',4),('8',6)]:
  page.locator('#q').fill(q);page.locator('#solve').click();s=page.locator('#metrics b').all_inner_texts();assert int(s[0])==n and float(s[1])<=float(s[2])<0 and float(s[3])>0
  assert page.locator('#graph polyline').count()==2
 page.locator('#q').fill('9');page.locator('#solve').click();assert '范围' in page.locator('#status').inner_text()
 page.locator('#reset').click();assert page.locator('#metrics b').count()==4
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
