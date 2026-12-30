import os
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  for name,field,val in [('p178-spring-branches','x','1'),('p179-summing-node','v1','10')]:
   p=b.new_page(viewport={'width':w,'height':900});p.goto((Path(__file__).resolve().parents[4]/name/'index.html').as_uri())
   old=p.locator('#stats').inner_text();status=p.locator('#status').inner_text();p.locator('#'+field).fill(val);print(w,name,'unchanged stats',p.locator('#stats').inner_text()==old,'status',p.locator('#status').inner_text(),'unchanged status',status==p.locator('#status').inner_text())
   p.close()
 b.close()
