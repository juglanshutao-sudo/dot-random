import os,pathlib,itertools,json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
def verify(k):
 s=k['v']['s'];w=k['v']['w']
 for r in k['rows']:
  assert len(r['chars'])==len(s) and r['width']==w and abs(r['height']/30-round(r['height']/30))<.001
  p=[z for i,l in enumerate(r['chars']) for z in l if z['w']>.01]
  right=max([0]+[z['x']+z['w'] for z in p]);left=min([0]+[z['x'] for z in p]);m=r['metrics']
  assert m['lines']==round(r['height']/30) and m['spacePositive']==sum(c in ' \t' and any(z['w']>.01 for z in r['chars'][i]) for i,c in enumerate(s)) and m['visibleRects']==len(p)
  assert abs(m['right']-right)<.001 and abs(m['left']-left)<.001 and abs(m['overflow']-max(0,right-w,-left))<.001
with sync_playwright() as p:
 br=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);records=[]
 for w in [1440,320]:
  page=br.new_page(viewport={'width':w,'height':900},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((root/'index.html').as_uri())
  for i,width in itertools.product(range(7),[80,100,180,320]):
   z=page.evaluate('a=>preset(...a)',[i,width]);verify(z)
   if w==1440:records.append(z)
  z=page.evaluate('preset(0,320)');normal,pre,pw,bs=z['rows'];char=pre['chars'][0][0]['w'];assert abs(normal['chars'][-1][0]['x']-2*char)<.08;assert all(abs(r['chars'][-1][0]['x']-4*char)<.08 for r in [pre,pw,bs])
  z=page.evaluate('preset(1,320)');assert [r['metrics']['lines'] for r in z['rows']]==[1,2,2,2]
  z=page.evaluate('preset(2,80)');assert z['rows'][1]['metrics']['lines']==1 and z['rows'][1]['metrics']['overflow']>0 and z['rows'][0]['metrics']['lines']>1
  z=page.evaluate('preset(4,80)');assert z['rows'][3]['metrics']['lines']>z['rows'][2]['metrics']['lines']
  page.locator('#text').fill('"A\\rB"');assert page.locator('#out').is_hidden();page.locator('#run').click();assert page.locator('#out').is_hidden();page.locator('#case').select_option('4');assert page.locator('#out').is_visible()
  page.locator('#inspect').select_option('1');assert page.locator('#rects tr').count()>0 and page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/layout.json').write_text(json.dumps({'browser':br.version,'cases':records},indent=2));br.close()
print('56 actual input states /224 native whitespace layouts and every character Range metric, independent anchored collapse/LF/wrap/hanging differences, stale/no overflow PASS')
