import sys,os,json
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True,accept_downloads=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());page.locator('#empty').click();page.locator('#palette button').nth(1).click()
  work=page.locator('#work');work.scroll_into_view_if_needed();box=work.bounding_box()
  def pt(i,j):return box['x']+(i+.5)*box['width']/16,box['y']+(j+.5)*box['height']/16
  page.mouse.move(*pt(0,0));page.mouse.down();page.mouse.move(*pt(15,15),steps=4);page.mouse.up()
  with page.expect_download() as d:page.locator('#png').click()
  im=Image.open(d.value.path()).convert('RGBA');assert im.size==(16,16)
  assert all(im.getpixel((i,i))==(233,126,105,255) for i in range(16))
  assert all(im.getpixel((i,j))[3]==0 for i in range(16) for j in range(16) if i!=j)
  page.locator('#duration').fill('');page.locator('#apply').click();assert '原时长未改变' in page.locator('#status').inner_text()
  page.locator('#duration').fill('50');page.locator('#apply').click()
  page.locator('#duplicate').click();page.locator('#duration').fill('2000');page.locator('#apply').click()
  page.locator('#add').click()
  with page.expect_download() as d:page.locator('#sheet').click()
  sheet=Image.open(d.value.path()).convert('RGBA');assert sheet.size==(48,16)
  assert sheet.crop((0,0,16,16)).tobytes()==im.tobytes()==sheet.crop((16,0,32,16)).tobytes()
  assert not sheet.crop((32,0,48,16)).getbbox()
  with page.expect_download() as d:page.locator('#json').click()
  meta=json.load(open(d.value.path()));assert meta['totalMs']==2170 and [x['durationMs'] for x in meta['frames']]==[50,2000,120]
  page.locator('#play').click();assert page.locator('#stop').is_enabled()
  page.locator('#stop').click();assert page.locator('#play').is_enabled()
  page.locator('#remove').click();assert page.locator('#timeline button').count()==2
  page.locator('#undo').click();assert page.locator('#timeline button').count()==3
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'real drag-ink PNG pixels/alpha, duplicated sheet and blank, JSON metadata, timing validation, play/stop/undo, no overflow/errors/network')
 b.close()
