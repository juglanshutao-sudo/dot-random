import os,pathlib,itertools,json,urllib.parse,re
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
with sync_playwright() as p:
 br=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);records=[]
 for w,dpr,key in itertools.product([1440,320],[1,1.5,2,3],['fixed160','fixed220','half','full','media']):
  page=br.new_page(viewport={'width':w,'height':900},device_scale_factor=dpr,offline=True);errors=[];requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url));page.goto((root/'index.html').as_uri()+'?sizes='+key);page.locator('#out').wait_for(state='visible');z=page.evaluate('last')
  actual=urllib.parse.unquote(page.locator('#probe').evaluate('el=>el.currentSrc'));assert actual.endswith('/'+z['currentSrc']) and z['currentSrc']=='assets/candidate-'+str(z['chosen'])+'.svg';m=re.search(r'<svg[^>]* width="(\d+)" height="(\d+)"',(root/z['currentSrc']).read_text());assert m and int(m[1])==z['chosen'] and int(m[2])==z['chosen']*5/8
  slot={'fixed160':160,'fixed220':220,'half':w/2,'full':w,'media':220 if w<=500 else 440}[key];target=slot*dpr;ideal=next((x for x in [160,320,640,960] if x>=target),960)
  assert z['viewport']==w and z['dpr']==dpr and z['ref']=={'slot':slot,'target':target,'ideal':ideal}
  assert z['chosen'] in [160,320,640,960] and z['actualWidth']>0 and z['actualWidth']<=320 and abs(z['actualHeight']/z['actualWidth']-.625)<.015
  assert all(s.startswith(('file:','data:')) for s in requests) and not errors and page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  records.append(z)
  if key=='media' and dpr==2:
   # User edits clear current results until a new image loads; rapid setting changes cannot expose stale choice.
   page.locator('#width').fill('500');assert page.locator('#out').is_hidden();page.locator('#run').click();assert page.locator('#out').is_hidden()
   page.locator('#width').fill('200');page.locator('#key').select_option('fixed160');page.locator('#run').click();page.locator('#out').wait_for(state='visible')
   z2=page.evaluate('last');assert z2['requested']==200 and z2['key']=='fixed160' and z2['actualWidth']<=200
   page.locator('#key').select_option('media');page.locator('#width').fill('320');page.locator('#run').click();page.locator('#out').wait_for(state='visible')
   page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True,scale='css')
  page.close()
 (root/'evidence/choices.json').write_text(json.dumps({'browser':br.version,'cases':records},indent=2));br.close()
print('40 fresh offline Chromium pages (2 viewports,4 DPR,5 sizes) currentSrc parsed actual candidate and independently checked slot estimate; rapid edits, stale, no overflow PASS')
