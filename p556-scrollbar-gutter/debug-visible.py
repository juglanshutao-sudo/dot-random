import os,pathlib
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'],ignore_default_args=['--hide-scrollbars']);page=b.new_page(viewport={'width':1440,'height':900},offline=True);page.goto((pathlib.Path.cwd()/'index.html').as_uri())
 for style in ['native','custom']:
  page.locator('#style').select_option(style)
  for n in [2,12]:
   page.locator('#amount').select_option(str(n));page.wait_for_timeout(200);print(style,n,page.evaluate('({rows,reference})'))
 b.close()
