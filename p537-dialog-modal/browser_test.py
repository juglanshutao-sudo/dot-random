import os,pathlib,json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.goto((root/'index.html').as_uri())
  def state(step,mode,active,count):
   page.wait_for_function('([m,a,c])=>{let x=read();return x.mode===m&&x.active===a&&x.count===c}',arg=[mode,active,count],timeout=5000)
   r=page.evaluate('read()');cases.append({'viewport':w,'step':step,'native':r,'logs':page.evaluate('logs')})
  page.locator('#outside').click();state('background closed','closed','outside',1)
  page.locator('#modal').click();state('showModal autofocus','modal','field',1)
  page.keyboard.press('Tab');state('modal Tab','modal','probe',1);page.keyboard.press('Tab');state('modal second Tab','modal','close',1);page.keyboard.press('Shift+Tab');state('modal Shift+Tab','modal','probe',1)
  page.locator('#probe').click();assert page.evaluate('document.activeElement.id')!='outside'
  state('modal probe denied','modal','probe',1)
  box=page.locator('#outside').bounding_box();page.mouse.click(box['x']+box['width']/2,box['y']+box['height']/2);assert page.evaluate('count')==1
  page.keyboard.press('Escape');state('Esc closes modal','closed','modal',1);assert page.evaluate("logs.some(x=>x.kind==='cancel')")
  page.locator('#nonmodal').click();state('show autofocus','nonmodal','field',1)
  page.locator('#probe').click();state('nonmodal probe succeeds','nonmodal','outside',1)
  page.locator('#outside').click();state('nonmodal background click','nonmodal','outside',2)
  page.locator('#close').click();page.wait_for_function("!d.open",timeout=5000);assert page.evaluate("!d.open")
  cases.append({'viewport':w,'step':'close nonmodal','native':page.evaluate('read()'),'logs':page.evaluate('logs')})
  page.locator('#modal').click();page.screenshot(path=str(root/'evidence'/('desktop-modal.png' if w==1440 else 'mobile-modal.png')),full_page=True);page.locator('#close').click();state('explicit modal close','closed','modal',2)
  page.locator('#nonmodal').click();page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth&&logs.length<=16') and not errs;page.close()
 (root/'evidence/dialog.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('native dialog open/modal/inert background/probe/Esc, close and focus return at dual widths PASS')
