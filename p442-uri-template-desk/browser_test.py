import pathlib,json,os,itertools,urllib.parse,re
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
def expected(s,res):
 if s is None:return ''
 return ''.join(x if res and re.fullmatch('%[0-9A-Fa-f]{2}',x) else urllib.parse.quote(x,safe=":/?#[]@!$&'()*+,;=" if res else '') for x in re.split('(%[0-9A-Fa-f]{2})',s))
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.goto((root/'index.html').as_uri())
  samples=[]
  for op,s in itertools.product(['','+','#'],[None,'','hello !','汉字🌟',':/?#[]@!$&\'()*+,;=','%20%2f%zz%','x/y?z=1','a'*500,'\n\r\t','%E6%B1%89']):
   t='A{'+op+'v}Z';v={'v':s};r=page.evaluate('([t,v])=>Model.expand(t,v)',[t,v]);e='A'+('#' if s is not None and op=='#' else '')+expected(s,bool(op))+'Z';assert r['result']==e,(t,v,r,e);samples.append({'template':t,'variables':v,'result':r['result'],'expected':e})
  for t in ['{?x}','{x,y}','{x:2}','{x*}','{{x}}','x}','a%','{x']:
   page.locator('#template').fill(t);assert page.locator('#out').is_hidden();page.locator('#run').click();assert page.locator('#out').is_hidden()
  page.locator('#percent').click();assert page.locator('#out').is_visible() and '%252F' in page.locator('#result').inner_text()
  page.locator('#variables').fill('{"x":"'+('a'*500)+'"}');page.locator('#run').click();assert page.locator('#out').is_visible()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs,errs
  page.locator('#percent').click();page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
  if w==1440:(root/'evidence/expansions.json').write_text(json.dumps({'browser':b.version,'cases':samples},ensure_ascii=False,indent=2))
  page.close()
 b.close()
print('60 actual expansions at both widths vs independent Python urllib percent-encoding oracle; invalid templates, stale state and long-value viewport PASS')
