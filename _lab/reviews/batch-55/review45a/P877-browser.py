from pathlib import Path
import sys,runpy,re
def exercise(page,p):
 def test(n,q):
  page.locator('#n').fill(str(n));page.locator('#q').fill(','.join(map(str,q)));page.locator('#go').click()
  assert page.locator('#table tbody tr').count()==len(q)
  return list(map(int,re.findall(r'\d+',page.locator('#result').inner_text())))
 assert test(8,[7]*5)==[40,12,30]
 x=test(8,list(range(8))*2);assert x[1]>x[0]
 page.locator('#q').fill('8');page.locator('#go').click();assert '合法' in page.locator('#err').inner_text()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
