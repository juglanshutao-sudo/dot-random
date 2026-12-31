import sys,runpy
from pathlib import Path
def exercise(page,p):
 def setp(a,q):
  page.locator('#a').fill(a);page.locator('#q').fill(q);page.locator('#go').click()
 setp('7 -2 3 -2 8','0-4 1-1 2-3 1-4')
 assert page.locator('#table tbody td:nth-child(2)').all_text_contents()==['-2','-2','-2','-2']
 assert page.locator('#table tbody td:nth-child(3)').nth(1).inner_text().endswith('/ 0')
 setp(' -5 ','0-0');assert '比较总数 0 / 0' in page.locator('#result').inner_text()
 setp('1 2','0-2');assert '无法计算' in page.locator('#result').inner_text()
 setp(' '.join(str(i) for i in range(128)),'0-127');assert page.locator('#table tbody td:nth-child(2)').inner_text()=='0'
 page.locator('#q').fill('0-0');assert not page.locator('#table tbody tr').count()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
