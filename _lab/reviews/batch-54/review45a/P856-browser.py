from pathlib import Path
import sys,runpy
def exercise(page,p):
 assert '四重相切' in page.locator('#status').inner_text()
 page.locator('#which').select_option('4');assert page.locator('#diagram circle[fill="none"]').count()==5
 page.locator('#equil').click();assert '无唯一' in page.locator('#status').inner_text()
 page.locator('#y').fill('0');assert '退化' in page.locator('#status').inner_text()
 page.locator('#reset').click();assert '四重相切' in page.locator('#status').inner_text()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
