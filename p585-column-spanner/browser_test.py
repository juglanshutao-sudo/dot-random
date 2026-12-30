import os,pathlib,json,itertools,math
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for n,a,c in itertools.product([2,3],[4,7,10],[3,6,9]):
   page.locator('#n').select_option(str(n));page.locator('#before').select_option(str(a));page.locator('#after').select_option(str(c));rows=page.evaluate('records');col=(240-12*(n-1))/n
   for r in rows:
    assert len(r['items'])==a+c+1 and all(len(t['rects'])==1 for t in r['items'])
    h=r['items'][a]['rects'][0];assert h[3]==32
    if r['id']=='all':
     y=math.ceil(a/n)*24;total=y+32+math.ceil(c/n)*24
     assert h==[0,y,240,32] and r['box']==[240,total],(r,h,y,total)
     assert all(x['rects'][0][1]+24<=y for x in r['items'][:a]) and all(x['rects'][0][1]>=y+32 for x in r['items'][a+1:])
    else:assert abs(h[2]-col)<.03
    assert all(abs(x['rects'][0][2]-col)<.03 and x['rects'][0][3]==24 for x in r['items'][:a]+r['items'][a+1:])
    cases.append({'viewport':w,'actual':r})
  page.locator('#n').select_option('3');page.locator('#before').select_option('7');page.locator('#after').select_option('6');assert page.evaluate('records[1].items[7].rects[0][2]')==240
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('72 actual native multicol spanner and normal states, balanced-segment rects, dual viewport PASS')
