"""Exercise actual checkbox, clone inference, FormData, reset and native event sequence."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
def launch(p):
    exe=os.environ.get('CHROMIUM_EXECUTABLE')
    return p.chromium.launch(**({'executable_path':exe} if exe else {}))
def read():return page.evaluate('window.checkboxState')
def act(id):page.click('#'+id);return read()
def ck(c,d,i,dirty,entries=None):
    s=read();assert (s['checked'],s['defaultChecked'],s['mixed'],s['dirty'])==(c,d,i,dirty),s
    if entries is not None:assert s['entries']==entries,s
with sync_playwright() as p:
    browser=launch(p);page=browser.new_page(viewport={'width':1440,'height':900})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto((root/'index.html').as_uri());ck(False,False,False,False,[])
    act('attr');ck(True,True,False,False,[['item','selected']])
    act('half');ck(True,True,True,False,[['item','selected']])
    act('click');ck(False,True,False,True,[])
    events=page.locator('#log li').all_text_contents()
    assert any('click / 预激活' in x for x in events) and any('input' in x for x in events) and any('change' in x for x in events)
    act('attr');ck(False,False,False,True,[])
    act('attr');ck(False,True,False,True,[])
    act('half');ck(False,True,True,True,[])
    act('reset');ck(True,True,True,False,[['item','selected']])
    page.check('#cancel');act('click');s=read();assert s['checked'] and s['mixed'] and s['defaultChecked'] and s['entries']==[['item','selected']],s
    page.check('#disabled');assert read()['entries']==[]
    act('click');assert read()['checked']
    page.click('#new');ck(False,False,False,False,[])
    # Native keyboard activation, not a synthetic state setter.
    page.locator('#target').focus();page.keyboard.press('Space');page.wait_for_function('checkboxState.checked===true')
    ck(True,False,False,True,[['item','selected']])
    page.click('#half')
    page.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
    page.set_viewport_size({'width':320,'height':825})
    assert page.evaluate('document.documentElement.scrollWidth===innerWidth')
    page.screenshot(path=str(root/'evidence/mobile.png'),full_page=True);assert not errors,errors
    print('Native activation, default/dirty/reset, mixed, cancel, disabled, FormData and keyboard assertions pass')
    browser.close()
