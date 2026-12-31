import sys,runpy
from pathlib import Path
def exercise(page,p):
 def setp(s,n,m):
  page.locator('#seed').fill(str(s));page.locator('#n').fill(str(n));page.locator('#mode').select_option(m);page.locator('#go').click()
 setp(0,1,'bulk');assert page.locator('#result').inner_text()=='总比较数：0 / 0';assert page.locator('#table tbody tr').count()==2
 setp(2026,40,'repeat');assert '取出序列 一致' in page.locator('#visual').inner_text();assert page.locator('#table tbody tr').count()>=40
 setp(2026,0,'mixed');assert '无法计算' in page.locator('#result').inner_text() and not page.locator('#table tbody tr').count()
 setp(4294967295,400,'bulk');assert page.locator('#table tbody tr').count()==800
 page.locator('#seed').fill('1');assert not page.locator('#table tbody tr').count()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
