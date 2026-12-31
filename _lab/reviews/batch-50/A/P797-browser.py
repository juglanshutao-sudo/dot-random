import sys,runpy
from pathlib import Path
def exercise(page,p):
 def setp(seed,n,m,mode):
  for k,v in [('seed',seed),('n',n),('m',m)]:page.locator('#'+k).fill(str(v))
  page.locator('#mode').select_option(mode);page.locator('#go').click()
 setp(0,60,8,'asc');assert '归并段数 8 / 1' in page.locator('#result').inner_text() and '完整归并 一致' in page.locator('#visual').inner_text()
 setp(0,60,8,'desc');assert '归并段数 8 / 8' in page.locator('#result').inner_text()
 setp(4294967295,500,1,'repeat');assert '峰值生成槽位 1 ≤ 1' in page.locator('#visual').inner_text()
 setp(0,60,0,'random');assert '无法计算' in page.locator('#result').inner_text()
 setp(2026,60,8,'random');page.locator('#seed').fill('6');assert not page.locator('#table tbody tr').count()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
