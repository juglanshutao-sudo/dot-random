from pathlib import Path
import sys,runpy
def exercise(page,p):
 assert page.locator('#diagram polygon').count()==5
 assert '等长、垂直' in page.locator('#status').inner_text()
 page.locator('#square').click();assert page.locator('#diagram polygon').count()==5
 page.locator('#inward').check();assert '均为零' in page.locator('#status').inner_text()
 page.locator('#inward').uncheck();assert '等长、垂直' in page.locator('#status').inner_text()
 page.locator('#cy').fill('0');assert '非凸' in page.locator('#status').inner_text() and page.locator('#diagram polygon').count()==1
 page.locator('#reset').click();assert page.locator('#diagram polygon').count()==5
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
