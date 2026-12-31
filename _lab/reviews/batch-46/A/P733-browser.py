import sys,runpy
from pathlib import Path
def exercise(page,p):
 def enter(m,a,q):
  page.locator('#m').fill(str(m));page.locator('#a').fill(a);page.locator('#q').fill(q);page.locator('#go').click()
 enter(4,'-4 0 1 4 9 9','-4 0 1 4 9 12')
 assert '占用 4/4' in page.locator('#result').inner_text() and '成功查询 4/6' in page.locator('#result').inner_text()
 assert page.locator('#table tbody tr').count()==6
 enter(4,'','4');assert '占用 0/4' in page.locator('#result').inner_text() and '无样本' in page.locator('#visual').inner_text()
 enter(3,'0','0');assert '无法计算' in page.locator('#result').inner_text() and not page.locator('#table tbody tr').count()
 enter(8,'0 1 8','0 8 16 24');assert '成功查询 2/4' in page.locator('#result').inner_text()
 page.locator('#a').fill('2');assert not page.locator('#table tbody tr').count()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
