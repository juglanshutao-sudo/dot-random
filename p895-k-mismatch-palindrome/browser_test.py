"""Real Chromium offline UI/viewport regression. Set CHROMIUM to executable."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parent
evidence=base/"evidence"
evidence.mkdir(exist_ok=True)
with sync_playwright() as pw:
    go={"headless":True}
    if os.environ.get("CHROMIUM"): go["executable_path"]=os.environ["CHROMIUM"]
    browser=pw.chromium.launch(**go)
    for width,height,name in [(1440,900,"desktop"),(320,900,"mobile")]:
        ctx=browser.new_context(viewport={"width":width,"height":height},offline=True)
        page=ctx.new_page()
        errors=[]
        page.on("pageerror",lambda err: errors.append(str(err)))
        page.goto((base/"index.html").as_uri())
        page.select_option("#preset","3")
        assert page.locator("#bestLen").inner_text()=="6"
        assert page.locator("#bestErr").inner_text()=="1"
        assert page.locator("#pairList .pairBad").count()==1
        page.locator("#k").evaluate("(e)=>{e.value=0;e.dispatchEvent(new Event('input',{bubbles:true}))}")
        assert page.locator("#bestLen").inner_text()=="2"
        assert page.locator("#bestErr").inner_text()=="0"
        page.click("#prev")
        assert page.locator("#tiles .tile").count()==6
        page.select_option("#preset","6")
        assert page.locator("#bestLen").inner_text()=="0"
        assert page.locator("#best").is_disabled()
        page.select_option("#preset","0")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"), "page horizontal overflow"
        assert not errors,errors
        page.screenshot(path=str(evidence/(name+".png")),full_page=True)
        ctx.close()
        print(name,"offline UI PASS")
    browser.close()
