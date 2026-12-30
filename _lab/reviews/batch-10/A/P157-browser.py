import sys,os,struct
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
def enc(a,k):
 b=bytearray((b'ZZV1' if k=='raw' else b'DZV1')+struct.pack('<I',len(a)));prev=0
 for x in a:
  y=x-prev if k=='delta' else x;prev=x;u=2*abs(y)-(y<0)
  while u>=128:u,r=divmod(u,128);b.append(r|128)
  b.append(u)
 return bytes(b)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  for a in [[],[-2**31,2**31-1,-2**31,0,-1,1],list(range(4096))]:
   page.locator('#values').fill(','.join(map(str,a)));assert page.locator('#rawdl').is_disabled();page.locator('#run').click()
   for k in ['raw','delta']:
    assert '完全解码一致：是' in page.locator('#'+k).inner_text()
    with page.expect_download() as d:page.locator('#'+k+'dl').click()
    assert Path(d.value.path()).read_bytes()==enc(a,k)
  for v in ['1,,2','1.5','2147483648','0,' , ','.join('0' for _ in range(4097))]:
   page.locator('#values').fill(v);page.locator('#run').click();assert page.locator('#rawdl').is_disabled() and page.locator('#deltadl').is_disabled() and not page.locator('#raw').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'actual empty/extreme/4096 binary downloads byte exact, malformed integers and UI bounds clear, no errors/network/overflow')
 b.close()
