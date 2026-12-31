import sys,runpy,re
from pathlib import Path
def exercise(page,p):
 def enter(s):page.locator('#a').fill(s);page.locator('#go').click()
 enter('+8 -8 +4');assert page.locator('#result').inner_text()=='复制总数：7 / 11 / 4';assert page.locator('#table tbody tr').count()==20
 enter('+400');assert page.locator('#table tbody tr').count()==400
 enter('-1');assert '无法计算' in page.locator('#result').inner_text() and page.locator('#table tbody tr').count()==0
 enter('+8 -8 +4');page.locator('#a').fill('+1');assert not page.locator('#table tbody tr').count()
 page.locator('#go').click();assert page.locator('#result').inner_text()=='复制总数：0 / 0 / 0'
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
