"""Native SVG canvas pixels vs hand-written fixture oracle; no simulated native output."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
def launch(p):
    exe=os.environ.get('CHROMIUM_EXECUTABLE')
    return p.chromium.launch(**({'executable_path':exe} if exe else {}))
def state():
    page.wait_for_function('window.filterState!==null && window.filterState!==undefined')
    return page.evaluate('filterState')
def setc(id,value):
    if isinstance(value,bool):page.locator('#'+id).set_checked(value)
    else:page.select_option('#'+id,value)
    return state()
def close(a,b,tol=3):
    assert len(a)==len(b) and max(abs(x-y) for x,y in zip(a,b))<=tol,(a,b)
with sync_playwright() as p:
    browser=launch(p);page=browser.new_page(viewport={'width':1440,'height':900})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto((root/'index.html').as_uri())
    s=state();i=24
    close(s['native'][i],s['raw'][i-1])
    print('asymmetric shift, center matches left neighbor')
    close(s['native'][21],s['raw'][21])
    print('duplicate edge, left column')
    s=setc('edge','wrap');close(s['native'][21],s['raw'][27])
    print('wrap edge, left column')
    setc('keep',False);s=setc('edge','none');close(s['native'][21],[0,0,0,0])
    print('none edge, transparent outside')
    setc('edge','duplicate');s=setc('preset','identity')
    for x,y in zip(s['native'],s['raw']):close(x,y)
    print('49 identity pixel comparisons')
    setc('keep',True);s=setc('data','alpha');s=setc('preset','blur')
    for x,y in zip(s['native'],s['raw']):assert abs(x[3]-y[3])<=2,(x,y)
    print('49 preserved alpha comparisons')
    s=setc('keep',False)
    # Center alpha is arithmetic average of nine source pixels.
    inds=[(i//7+dy)*7+i%7+dx for dx in (-1,0,1) for dy in (-1,0,1)]
    assert abs(s['native'][i][3]-sum(s['raw'][j][3] for j in inds)/9)<=2
    print('blurred alpha center average')
    page.reload();state();page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
    page.set_viewport_size({'width':320,'height':825});page.reload();state()
    assert page.evaluate('document.documentElement.scrollWidth===innerWidth')
    page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True);assert not errors,errors
    print('7 native behavior checks, 320px no horizontal overflow, console clean')
    browser.close()
