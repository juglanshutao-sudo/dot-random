import sys,runpy,re
from pathlib import Path
def exercise(page,p):
 for preset in ['generic','parallel','infinity']:
  page.locator('#preset').select_option(preset)
  st=page.locator('#status').inner_text();text=page.locator('#metrics').inner_text();r=float(re.search(r'最大齐次点线残差 ([^；]+)',text)[1]);assert r<1e-8
  rows=page.locator('#table tr');assert rows.count()==3 and page.locator('#diagram ellipse').count()==1
  if preset=='generic':assert '有限交点共线' in st and all('图外' not in x for x in rows.all_text_contents()) and page.locator('#diagram circle').count()==9
  elif preset=='parallel':assert '有无穷远交点' in st and '∞' in rows.all_text_contents()[0]+rows.all_text_contents()[1]+rows.all_text_contents()[2]
  else:assert '直线在无穷远' in st and all('∞' in x for x in rows.all_text_contents())
 page.locator('#preset').select_option('duplicate');assert '重复' in page.locator('#status').inner_text() and not page.locator('#table tr').count()
 page.locator('#preset').select_option('generic');page.locator('#a').fill('0');assert not page.locator('#metrics').inner_text()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
