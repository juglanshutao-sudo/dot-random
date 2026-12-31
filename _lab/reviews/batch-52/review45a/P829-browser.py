from pathlib import Path
import sys,runpy
def exercise(page,p):
 def run(a,b):
  page.locator('#a').fill(','.join(map(str,a)));page.locator('#b').fill(','.join(map(str,b)));page.locator('#go').click()
  assert '一致' in page.locator('#visual').inner_text()
  assert sorted(map(int,page.locator('.pill.hot').all_inner_texts()))==sorted(set(a)&set(b))
  return page.locator('#result').inner_text()
 print(run([205,255],list(range(256))))
 print(run(list(range(64)),list(range(64))))
 print(run([],[-1,0,1]))
 page.locator('#a').fill('1,1');page.locator('#go').click();assert '严格递增' in page.locator('#err').inner_text() and page.locator('.pill.hot').count()==0
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
