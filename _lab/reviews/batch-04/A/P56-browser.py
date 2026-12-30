from pathlib import Path
import os,sys,xml.etree.ElementTree as ET,re
import numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]).resolve()
def points(data):
 tree=ET.fromstring(data);assert tree.tag=='{http://www.w3.org/2000/svg}svg'
 text=tree.find('{http://www.w3.org/2000/svg}path').attrib['d']
 assert len(tree)==1 and text.startswith('M ')
 nums=[float(v) for v in re.findall(r'[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?',text)]
 assert len(nums)==2+6*text.count(' C ')
 return np.array(nums).reshape(-1,2)
def bezier(x,t):
 u=1-t
 return u**3*x[0]+3*u*u*t*x[1]+3*u*t*t*x[2]+t**3*x[3]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(350,780),(1440,900)]:
  pg=b.new_page(viewport={'width':w,'height':h},accept_downloads=True,offline=True);errs=[];net=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http://','https://')) else None)
  pg.goto((p/'index.html').as_uri())
  def getsvg():
   with pg.expect_download() as d:pg.locator('#export').click()
   return points(Path(d.value.path()).read_bytes())
  before=getsvg();assert len(before)==7
  t=float(pg.locator('#t').input_value())
  pg.locator('#split').click()
  after=getsvg();assert len(after)==10 and np.array_equal(before[3:],after[6:])
  for r in np.linspace(0,1,101):
   assert np.linalg.norm(bezier(before[:4],t*r)-bezier(after[:4],r))<1e-9
   assert np.linalg.norm(bezier(before[:4],t+(1-t)*r)-bezier(after[3:7],r))<1e-9
  pg.locator('#undo').click();assert np.array_equal(getsvg(),before)
  pg.locator('#canvas circle[data-i="3"]').focus();pg.locator('#canvas circle[data-i="3"]').press('Enter')
  assert not pg.locator('#align').is_disabled()
  pg.locator('#align').click();aligned=getsvg()
  assert np.allclose(aligned[4],2*aligned[3]-aligned[2])
  pg.locator('#x').fill('');pg.locator('#apply').click()
  assert '坐标' in pg.locator('#msg').inner_text() and np.array_equal(getsvg(),aligned)
  pg.locator('#append').click();added=getsvg();assert len(added)==10 and np.array_equal(added[:7],aligned)
  pg.locator('#remove').click();assert np.array_equal(getsvg(),aligned)
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  assert not errs and not net,(errs,net)
  print(w,'px: actual independent SVG parsed controls before/after split at',t,'and 202 polynomial points agree, undo exact, keyboard-select C1 mirror, invalid coordinates reject, append/remove; no network/errors/layout overflow')
  pg.close()
 b.close()
