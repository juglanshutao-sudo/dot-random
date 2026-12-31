from pathlib import Path
import sys,runpy,math
def exercise(page,p):
 for e,u in [('.5','0'),('.67','.01'),('.95','1')]:
  page.locator('#eta').fill(e);page.locator('#u').fill(u);page.locator('#solve').click()
  assert '已计算' in page.locator('#status').inner_text()
  s=page.locator('#metrics b').all_inner_texts()
  if u=='0':assert all(abs(float(v))<1e-8 for v in s[:3]) and '∞（临界）'==s[3]
  elif u=='1':assert all(abs(float(v)+180)<1e-5 for v in s[:2]) and abs(float(s[2]))<1e-7
  else:assert float(s[1])<float(s[0])<0 and float(s[3])>0
  assert page.locator('#graph polyline').count()==2
 page.locator('#eta').fill('.49');page.locator('#solve').click();assert '范围' in page.locator('#status').inner_text() and page.locator('#metrics b').count()==0
 page.locator('#reset').click();assert page.locator('#metrics b').count()==4
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
