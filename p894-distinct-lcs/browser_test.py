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
        assert page.locator("#len").inner_text()=="4"
        assert page.locator("#count").inner_text()=="3"
        assert page.locator("#examples .sequence").count()==3
        page.click("#switchCount")
        assert page.locator("#matrix .cell").first.inner_text()=="3"
        page.locator("#matrix .cell[data-i='1'][data-j='1']").click()
        assert "(1, 1)" in page.locator("#coord").inner_text()
        page.select_option("#preset","1")
        assert page.locator("#len").inner_text()=="2"
        assert page.locator("#count").inner_text()=="1"
        assert "AA" in page.locator("#examples").inner_text()
        page.select_option("#preset","5")
        assert page.locator("#len").inner_text()=="0"
        assert page.locator("#count").inner_text()=="1"
        assert "空串" in page.locator("#examples").inner_text()
        page.select_option("#preset","0")
        page.click("#switchLen")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"), "page horizontal overflow"
        assert not errors,errors
        page.screenshot(path=str(evidence/(name+".png")),full_page=True)
        ctx.close()
        print(name,"offline UI PASS")
    browser.close()
