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
        assert page.locator("#valid").inner_text().startswith("✓")
        old=page.locator("#optimal").inner_text()
        page.select_option("#root","9")
        assert page.locator("#optimal").inner_text()==old
        page.fill("#parents","0,0") 
        page.select_option("#root","3")
        assert page.locator("#error").inner_text()
        assert page.locator("#root").input_value()=="9"
        page.select_option("#inspect","2")
        assert "N2" in page.locator("#inspectTitle").inner_text()
        assert page.locator("#tree g[data-node]").count()==10
        page.select_option("#preset","4")
        assert page.locator("#optimal").inner_text()=="18"
        assert page.locator("#greedy").inner_text()=="10"
        page.select_option("#preset","3")
        assert page.locator("#optimal").inner_text()=="0"
        assert "空集" in page.locator("#optNodes").inner_text()
        page.select_option("#preset","0")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"), "page horizontal overflow"
        assert not errors,errors
        page.screenshot(path=str(evidence/(name+".png")),full_page=True)
        ctx.close()
        print(name,"offline UI PASS")
    browser.close()
