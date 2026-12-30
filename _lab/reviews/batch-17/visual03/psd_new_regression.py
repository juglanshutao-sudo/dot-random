from pathlib import Path
from decimal import Decimal
from playwright.sync_api import sync_playwright
p=Path(__file__).parent/'P259-v0.1.1-input.html'
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width in (1440,320):
  a=b.new_page(viewport={'width':width,'height':900});a.goto(p.as_uri())
  for id,v in [('L1','0.001'),('L2','0.081'),('M','0.009'),('i1','9'),('i2','-1')]:a.locator('#'+id).fill(v)
  a.locator('#solve').click();assert '满耦合' in a.locator('#status').inner_text() and float(a.locator('#result tr').nth(2).locator('td').last.inner_text())==0
  for s,accepted in [('0.008999999999999998',True),('0.009000000000000001',False)]:
   a.locator('#M').fill(s);a.locator('#solve').click()
   if accepted:assert '正定' in a.locator('#status').inner_text() and float(a.locator('#result tr').nth(2).locator('td').last.inner_text())>0
   else:assert '超过' in a.locator('#status').inner_text() and not a.locator('#stats b').count()
  print(width,'PASS exact PSD, decimal one-sided near-boundary, zero energy')
 b.close()
