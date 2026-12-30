import os,pathlib,itertools,json,decimal
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
# Separate oracle uses explicit generated tuples instead of parsing the target strings.
offers=[('text','html',{}),('text','html',{'level':'1'}),('text','plain',{}),('text','plain',{'charset':'utf-8'}),('image','png',{})]
ranges=[('*','*',{}),('text','*',{}),('text','html',{}),('text','html',{'level':'1'}),('text','plain',{'charset':'UTF-8'})]
def fmt(t):return t[0]+'/'+t[1]+''.join(';'+k+'='+v for k,v in t[2].items())
def expected(specs):
 ans=[]
 for a in offers:
  mat=[]
  for i,(r,q) in enumerate(specs):
   if (r[0]=='*' or r[0]==a[0]) and (r[1]=='*' or r[1]==a[1]) and all(a[2].get(k)==(v.lower() if k=='charset' else v) for k,v in r[2].items()):mat.append((2 if r[1]!='*' else 1 if r[0]!='*' else 0,len(r[2]),-i,q))
  ans.append(max(mat)[-1] if mat else 0)
 return ans,ans.index(max(ans)) if max(ans)>0 else None
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 records=[]
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((root/'index.html').as_uri())
  for qs in itertools.product([0,300,1000],repeat=3):
   for order in [ranges,list(reversed(ranges))]:
    specs=list(zip(order,[qs[0],qs[1],qs[2],500,700]));h=','.join(fmt(r)+';q='+str(decimal.Decimal(q)/1000) for r,q in specs);o=[fmt(a) for a in offers];actual=page.evaluate('([h,o])=>Model.negotiate(h,o)',[h,o]);e,win=expected(specs);assert [x['q'] for x in actual['rows']]==e and actual['winner']==win
    if w==1440:records.append({'header':h,'offers':o,'q':e,'winner':win,'actual':actual})
  page.locator('#specific').click();assert 'application/json' in page.locator('#winner').inner_text()
  page.locator('#deny').click();assert 'text/plain' in page.locator('#winner').inner_text()
  page.locator('#tie').click();assert 'image/png' in page.locator('#winner').inner_text()
  page.locator('#headerInput').fill('text/plain;q=.5');assert page.locator('#out').is_hidden();page.locator('#run').click();assert page.locator('#out').is_hidden()
  page.locator('#absent').check();page.locator('#run').click();assert page.locator('#out').is_visible() and 'image/png' in page.locator('#winner').inner_text()
  page.locator('#absent').uncheck();page.locator('#headerInput').fill('');page.locator('#run').click();assert '无可接受' in page.locator('#winner').inner_text()
  page.locator('#specific').click();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/cases.json').write_text(json.dumps({'browser':b.version,'cases':records},indent=2));b.close()
print('108 native negotiation runs / 540 candidate decisions vs Python tuple oracle, three UI presets, invalid/absent/empty and no overflow PASS')
