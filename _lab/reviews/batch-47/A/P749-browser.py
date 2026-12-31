import sys,runpy
from pathlib import Path
def exercise(page,p):
 def enter(a,q,s,prom):
  page.locator('#a').fill(a);page.locator('#q').fill(q);page.locator('#seed').fill(s);page.locator('#p').select_option(prom);page.locator('#go').click()
 enter('5 -1 5 2 9 2','-1 5 3 9 0','12345','0.5');assert '唯一键 4' in page.locator('#result').inner_text()
 assert page.locator('#table tbody tr').count()==5 and page.locator('#visual .pill').count()==4
 hits=page.locator('#table tbody td:nth-child(2)').all_text_contents();assert hits==['是','是','否','是','否']
 enter('','-1 0','0','0.25');assert '唯一键 0' in page.locator('#result').inner_text();assert page.locator('#table tbody td:nth-child(3)').all_text_contents()==['0','0']
 enter('1 2','1','','0.75');assert '无法计算' in page.locator('#result').inner_text()
 enter('1 2','1','4294967295','0.75');assert '唯一键 2' in page.locator('#result').inner_text()
 page.locator('#q').fill('3');assert not page.locator('#table tbody tr').count()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
