import os,pathlib,itertools,json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
def near(row,expected):
 for z,(x,w) in zip(row,expected):assert abs(z['x']-x)<.06 and abs(z['w']-w)<.06,(row,expected)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);records=[]
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto((root/'index.html').as_uri())
  n=0
  for pw,l,r,g,c in itertools.product([320,540,680],[80,160],[60,100],[0,16,32],['inherit','0','24','32']):
   mid=pw-l-r-2*g
   if mid<48:continue
   a=[pw,l,r,g,c];z=page.evaluate('a=>preset(a)',a);h=g if c=='inherit' else int(c);d=(h-g)/2;u=(pw-2*h)/3
   near(z['parent'],[(0,l),(l+g,mid),(pw-r,r)])
   near(z['subgrid'],[(0,l-d),(l+g+d,mid-2*d),(pw-r+d,r-d)])
   near(z['independent'],[(0,u),(u+h,u),(2*(u+h),u)])
   assert all(abs(x[-1]['x']+x[-1]['w']-pw)<.06 for x in [z['parent'],z['subgrid'],z['independent']]);n+=1
   if w==1440:records.append({'input':a,'actual':z})
  page.locator('#width').fill('100');assert page.locator('#out').is_hidden();page.locator('#reset').click();assert page.locator('#out').is_visible()
  page.locator('#override').click();assert page.locator('#table tr').count()==9 and '130.00' in page.locator('#table').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors,errors
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/layout.json').write_text(json.dumps({'browser':b.version,'cases':records},indent=2));b.close()
 print(f'{n*2} actual grid parameter layouts at both widths; {n*2*9} native item rects vs independent half-gap formulas, no page overflow and stale input PASS')
