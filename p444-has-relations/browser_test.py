import itertools,pathlib,json,os
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
def oracle(k,flags,rival):
 a,b,c=flags
 if k in ['invalid','pseudo']:return [None]*3,['rival' if rival else 'base']*3
 if k=='direct':matches=[a,False,c]
 elif k=='next':matches=[b,c,False]
 elif k=='later':matches=[b or c,c,False]
 else:matches=[a,b,c]
 winners=['target' if m and (not rival or k in ['strong','next','later']) else 'rival' if rival else 'base' for m in matches]
 return matches,winners
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.goto((root/'index.html').as_uri());records=[]
  for k,flags,rv in itertools.product(['direct','desc','next','later','strong','where','invalid','pseudo'],itertools.product([False,True],repeat=3),[False,True]):
   r=page.evaluate('([k,f,rv])=>setState(k,f,rv)',[k,list(flags),rv]);m,win=oracle(k,flags,rv);assert [x['match'] for x in r['results']]==m,(k,flags,rv,r);assert [x['winner'] for x in r['results']]==win,(k,flags,rv,r)
   assert r['valid']==(k not in ['invalid','pseudo']);records.append({'mode':k,'flags':list(flags),'rival':rv,'actual':r})
  page.locator('#reset').click();assert '原生匹配 2' in page.locator('#status').inner_text()
  page.locator('#mode').select_option('strong');assert '目标规则获胜' in page.locator('[data-card=A]').inner_text()
  page.locator('#a').uncheck();assert '未匹配' in page.locator('[data-card=A]').inner_text()
  page.locator('#mode').select_option('invalid');assert '浏览器拒绝' in page.locator('#status').inner_text()
  page.locator('#mode').select_option('where');assert '原生匹配 1' in page.locator('#status').inner_text()
  page.locator('#reset').click();page.locator('#mode').select_option('strong')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs,errs
  if w==1440:(root/'evidence/matches.json').write_text(json.dumps({'browser':b.version,'cases':records},indent=2))
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 b.close()
print('256 actual selected states / 768 card match and cascade outcomes vs independent Python oracle; invalid selectors rejected, live toggles and no width overflow PASS')
