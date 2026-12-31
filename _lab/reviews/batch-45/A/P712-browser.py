import sys,runpy
from pathlib import Path
def exercise(page,p):
 assert [x.inner_text() for x in page.locator('#results tr td:nth-child(3)').all()]==['1.0000','6.0000','2.0000','3.0000']
 assert page.locator('#svg circle').count()==23
 page.locator('#show').select_option('1');assert page.locator('#svg circle').count()==8
 page.locator('#preset').select_option('flat');assert not page.locator('#results tr').count() and '停止' in page.locator('#warning').inner_text()
 page.locator('#preset').select_option('obtuse');assert page.locator('#results tr').count()==4
 page.locator('#ax').fill('');assert not page.locator('#results tr').count()
 page.locator('#preset').select_option('acute');assert page.locator('#results tr').count()==4
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
