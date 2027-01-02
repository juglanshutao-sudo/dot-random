"""Compare actual CSS feature selection/layout widths to independent RAQM font oracle."""
from pathlib import Path
import os,json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
oracle=json.loads((root/'oracle.json').read_text())
def launch(p):
    exe=os.environ.get('CHROMIUM_EXECUTABLE')
    return p.chromium.launch(**({'executable_path':exe} if exe else {}))
with sync_playwright() as p:
    browser=launch(p);page=browser.new_page(viewport={'width':1440,'height':900})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto((root/'index.html').as_uri())
    peak=0;n=0
    for sample in oracle['positive']:
        page.select_option('#sample',sample)
        page.wait_for_function('sample => window.widthState && window.widthState.sample===sample',arg=sample)
        s=page.evaluate('widthState')
        for face,series in s['actual'].items():
            for mode,v in series.items():
                delta=abs(v-oracle[face][sample][mode]);peak=max(peak,delta);n+=1
                assert delta<=0.30,(sample,face,mode,v,oracle[face][sample][mode],delta)
        assert max(s['actual']['control'].values())-min(s['actual']['control'].values())<=0.04
    print(n,'actual browser vs RAQM measurements; worst delta px',peak)
    page.select_option('#sample','ＡＢＣ１２３');page.wait_for_function("widthState.sample==='ＡＢＣ１２３'")
    assert page.evaluate("widthState.actual.positive['proportional-width']<widthState.actual.positive.normal")
    page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
    page.set_viewport_size({'width':320,'height':825})
    assert page.evaluate('document.documentElement.scrollWidth===innerWidth')
    page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
    assert not errors,errors
    print('8 specimen strings; feature absent control invariant; mobile and console clean')
    browser.close()
