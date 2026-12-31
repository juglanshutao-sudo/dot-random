from pathlib import Path
import sys,runpy
def exercise(page,p):
 for k in ['1','3','64']:
  words=['🐱','🐈','测验','测试','a','aα']
  page.locator('#words').fill('\n'.join(words));page.locator('#k').fill(k);page.locator('#i').fill('5');page.locator('#go').click()
  assert str(sorted(words,key=lambda w:w.encode())[5]) in page.locator('#visual').inner_text()
  assert '解码 '+str(5%int(k)+1)+' 条' in page.locator('#visual').inner_text()
 page.locator('#words').fill('a\na');page.locator('#go').click();assert '重复' in page.locator('#err').inner_text()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
