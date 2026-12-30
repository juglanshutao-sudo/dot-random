import os,pathlib,json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
def actual(page):
 return page.evaluate('''()=>{let a=document.activeElement,e=['button','link','text','check','disabled'];return{active:a.id||'outside',rows:e.map(id=>{let x=document.getElementById(id),s=getComputedStyle(x);return{id,focus:x.matches(':focus'),visible:x.matches(':focus-visible'),outline:s.outlineStyle+' '+s.outlineWidth+' '+s.outlineColor}})}}''')
with sync_playwright() as p:
 br=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);records=[]
 for w in [1440,320]:
  page=br.new_page(viewport={'width':w,'height':900},offline=True);errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.goto((root/'index.html').as_uri())
  def check(step,target,visible):
   page.wait_for_function('([id,v])=>read().active===id && read().rows.find(r=>r.id===id).visible===v',arg=[target,visible],timeout=5000)
   a=actual(page);r=next(x for x in a['rows'] if x['id']==target);assert a['active']==target and r['focus'] and r['visible']==visible and ('solid 3px' in r['outline'] if visible else 'dashed 2px' in r['outline'])
   page.wait_for_function('id=>document.getElementById("current").textContent.includes("焦点 "+id)',arg=target,timeout=5000)
   z=page.evaluate('read()');assert z['active']==a['active']
   for native,shown in zip(a['rows'],z['rows']):assert all(shown[k]==native[k] for k in native)
   records.append({'viewport':w,'step':step,'expected':{'id':target,'visible':visible},'native':a})
  page.keyboard.press('Tab');check('initial Tab','button',True)
  page.keyboard.press('Tab');check('next Tab','link',True)
  page.keyboard.press('Tab');check('next Tab','text',True)
  page.keyboard.press('Tab');check('next Tab','check',True)
  page.keyboard.press('Shift+Tab');check('Shift+Tab','text',True)
  page.locator('#button').click();check('pointer button','button',False)
  page.locator('#link').click();check('pointer link','link',False)
  page.locator('#text').click();check('pointer text','text',True)
  page.locator('#button').click();check('pointer button again','button',False)
  page.locator('#label').click();check('associated label','text',True)
  page.locator('#button').click();page.keyboard.press('Tab');check('pointer then keyboard Tab','link',True)
  # Actual disabled cannot focus by click; after check with Tab, next focus skips disabled.
  page.locator('#check').click();check('pointer checkbox','check',False)
  page.keyboard.press('Tab');page.wait_for_function("document.activeElement.id!=='check'",timeout=5000);assert page.evaluate('document.activeElement.id')!='disabled'
  page.locator('#button').click();box=page.locator('#disabled').bounding_box();page.mouse.click(box['x']+box['width']/2,box['y']+box['height']/2);assert page.evaluate('document.activeElement.id')!='disabled'
  page.locator('#clear').click();assert page.locator('#log tr').count()==0
  page.locator('#button').click();page.keyboard.press('Tab');check('keyboard screenshot','link',True)
  # arbitrary typing not persisted into the local log
  page.locator('#text').click();page.keyboard.type('PrivateExample123');assert 'PrivateExample123' not in page.locator('#log').inner_text();page.locator('#text').fill('')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  page.locator('#button').click();page.keyboard.press('Tab');check('final keyboard','link',True)
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/events.json').write_text(json.dumps({'browser':br.version,'cases':records},indent=2));br.close()
print('28 actual keyboard/pointer focus states, computed outline, label delegation, disabled skip, bounded log and no overflow PASS')
