from pathlib import Path
from decimal import Decimal
from playwright.sync_api import sync_playwright
p=Path(__file__).parent/'P259-v0.1.0-input.html'
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width in (1440,320):
  a=b.new_page(viewport={'width':width,'height':900});a.goto(p.as_uri())
  for id,v in [('L1','.001'),('L2','.081'),('M','.009'),('i1','9'),('i2','-1')]:a.locator('#'+id).fill(v)
  assert Decimal('.009')**2==Decimal('.001')*Decimal('.081')
  a.locator('#solve').click();s=a.locator('#status').inner_text();print(width,s,a.locator('#result tr').nth(2).locator('td').last.inner_text());assert '正定' in s
 b.close()
