import os,pathlib,json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[];keys=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for i in range(4):
   page.locator('#preset').select_option(str(i));rows=page.evaluate('records')
   for r in rows:
    assert abs(r['ref']-r['num'])<1e-8 and not r['stepMismatch'] and not r['under'] and not r['over'],r
    cases.append({'viewport':w,'actual':r})
   page.locator('#raw').fill('100');assert page.evaluate('last===null');page.locator('#assign').click();assert page.evaluate('last.num')==[10,7,1,7][i]
   page.locator('#slider').focus();p0=page.evaluate('M.presets[Number(document.getElementById("preset").value)]')
   maxstep=p0['min']+int((p0['max']-p0['min'])/p0['step']+1e-9)*p0['step']
   for key,expect in [('Home',p0['min']),('ArrowRight',p0['min']+p0['step']),('ArrowLeft',p0['min']),('End',maxstep),('ArrowLeft',maxstep-p0['step'])]:
    page.keyboard.press(key);r=page.evaluate('read(sl)');assert abs(r['num']-expect)<1e-8,(i,key,r,expect)
    keys.append({'viewport':w,'i':i,'key':key,'actual':r,'expected':expect})
  page.locator('#empty').click();assert page.evaluate('last.raw')=='';page.locator('#batch').click()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth&&events.length<=8') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/states.json').write_text(json.dumps({'browser':b.version,'cases':cases,'keys':keys},indent=2));b.close()
print('80 actual range sanitization states and 40 native keyboard movements, dual viewport PASS')
