from pathlib import Path
import sys,runpy,re
def exercise(page,p):
 def go(a,t):
  page.locator('#a').fill('\n'.join(','.join(map(str,row)) for row in a));page.locator('#t').fill(str(t));page.locator('#go').click()
  s=page.locator('#result').inner_text();assert ('找到目标' in s)==any(t in r for r in a)
  assert '一致' in page.locator('#visual').inner_text();print(s)
  return [int(x) for x in re.findall(r'\d+',s)]
 assert go([list(range(20))],0)[0]>go([list(range(20))],0)[1]
 assert go([[i] for i in range(20)],19)==[20,20]
 go([[i+j for j in range(20)] for i in range(20)],10)
 page.locator('#a').fill('1,0;1,2');page.locator('#go').click();assert '非降序' in page.locator('#err').inner_text()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
