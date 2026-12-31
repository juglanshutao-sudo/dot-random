import sys,runpy,re
from pathlib import Path
def exercise(page,p):
 for preset in ['general','homothety','parallel','translation','broken']:
  page.locator('#preset').select_option(preset);st=page.locator('#status').inner_text();text=page.locator('#metrics').inner_text()
  c=float(re.search(r'交线中心残差=([^；]+)',text)[1]);a=float(re.search(r'交点共线残差=([^；]+)',text)[1])
  assert page.locator('#table tr').count()==4 and page.locator('#diagram polygon').count()==2
  if preset=='broken':assert '破坏透视' in st and c>1e-4 and a>1e-4
  else:
   assert c<1e-8 and a<1e-8 and '两三角形透视' in st
   if preset in ['parallel','translation']:assert '中心在无穷远' in st and '∞' in page.locator('#table tr').first.inner_text()
   if preset in ['homothety','translation']:assert '无穷远线' in st and all('∞' in v for v in page.locator('#table tr').all_text_contents()[1:])
 page.locator('#preset').select_option('invalid');assert not page.locator('#metrics').inner_text() and not page.locator('#table tr').count()
 page.locator('#preset').select_option('general');page.locator('#a').fill('');assert not page.locator('#metrics').inner_text()
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)
