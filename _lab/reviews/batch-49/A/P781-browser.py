import sys,runpy
from pathlib import Path
def exercise(page,p):
 def setp(a,q):
  page.locator('#a').fill(a);page.locator('#q').fill(q);page.locator('#go').click()
 setp('compression compress comp 😀汉 😀汉字 a<b a&b','comp com compressi 😀 😀汉 😀汉字 a<b a&b not')
 assert page.locator('#table tbody td:nth-child(2)').all_text_contents()==['是','否','否','否','是','是','是','是','否']
 assert page.locator('#table tbody tr').count()==9 and '压缩' in page.locator('#result').inner_text()
 assert page.locator('#visual').inner_text().find('a<b')>=0
 setp('','a 😀');assert '节点 1 / 1' in page.locator('#result').inner_text()
 setp('x'*33,'x');assert '无法计算' in page.locator('#result').inner_text()
 setp('abc abcd','ab abc');assert '节点 5 / 3' in page.locator('#result').inner_text()
 page.locator('#q').fill('x');assert not page.locator('#table tbody tr').count()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
