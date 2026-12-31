from pathlib import Path
import sys,runpy
def exercise(page,p):
 assert '四圆共点' in page.locator('#status').inner_text() and page.locator('#diagram circle[fill="none"]').count()==4
 page.locator('#parallel').click();assert '平行' in page.locator('#status').inner_text() and page.locator('#diagram circle[fill="none"]').count()==0
 page.locator('#concurrent').click();assert '三线共点' in page.locator('#status').inner_text()
 page.locator('#reset').click();assert '四圆共点' in page.locator('#status').inner_text()
 page.locator('#m').fill('0.6');page.locator('#b').fill('1.3');assert '四圆共点' in page.locator('#status').inner_text()
 assert page.locator('#diagram circle[fill="none"]').count()==4
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
