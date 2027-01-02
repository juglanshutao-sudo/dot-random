"""Run real Chromium; compare rendered native markers against literal expected ones."""
from pathlib import Path
import os,io
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops
root=Path(__file__).resolve().parent
def launch(p):
    exe=os.environ.get('CHROMIUM_EXECUTABLE')
    return p.chromium.launch(**({'executable_path':exe} if exe else {}))
def check(case,expected):
    mode,n,start,auto,step,jump,value=case
    page.select_option('#mode',mode);page.fill('#n',str(n))
    if mode=='reverse':
        page.locator('#auto').set_checked(auto)
    if not (mode=='reverse' and auto):page.fill('#start',str(start))
    if mode=='css':page.fill('#step',str(step))
    else:page.fill('#jump',str(jump));page.fill('#value',str(value))
    assert page.evaluate('numberingState.expected')==expected,(case,page.evaluate('numberingState'))
    # Compare the actual browser raster against a literal marker string, not CSSOM.
    # Both lists use equal fixed geometry/typography, and colors are identical.
    page.add_style_tag(content="#native>.tape,#expected>.tape{width:260px}")
    a=Image.open(io.BytesIO(page.locator('#native ol').screenshot())).convert('RGB')
    b=Image.open(io.BytesIO(page.locator('#expected ol').screenshot())).convert('RGB')
    assert a.size==b.size,(a.size,b.size)
    dif=ImageChops.difference(a,b)
    # Equal markers are expected to render pixel-identically: tolerate a handful
    # of edge/subpixel artifacts but reject larger glyph changes.
    count=sum(1 for px in dif.getdata() if max(px)>12)
    assert count<16,(case,expected,count)
    print('rendered marker raster',case,expected,'pixels differing',count)
with sync_playwright() as p:
    browser=launch(p)
    page=browser.new_page(viewport={'width':1440,'height':900})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto((root/'index.html').as_uri());page.wait_for_function('window.numberingState!==undefined')
    cases=[(('normal',5,7,False,1,3,20),[7,8,20,21,22]),(('reverse',5,7,True,1,0,20),[5,4,3,2,1]),(('reverse',4,2,False,1,3,9),[2,1,9,8]),(('css',5,3,False,-2,0,0),[1,-1,-3,-5,-7]),(('css',4,0,False,0,0,0),[0,0,0,0])]
    for c,w in cases:check(c,w)
    page.reload();page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
    page.set_viewport_size({'width':320,'height':825});page.reload()
    assert page.evaluate('document.documentElement.scrollWidth===innerWidth')
    page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True);assert not errors,errors
    print('5 native marker cases; 320px layout and console clean')
    browser.close()
