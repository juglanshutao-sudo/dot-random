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
        assert page.locator("#verify").inner_text().startswith("✓")
        original=page.locator("#count").inner_text()
        page.click("#next")
        prior=page.locator("#stepnum").inner_text()
        assert prior.startswith("2 /")
        page.fill("#a","")
        page.click("#run")
        assert "等长" in page.locator("#error").inner_text()
        page.click("#prev")
        assert page.locator("#stepnum").inner_text().startswith("1 /")
        assert page.locator("#count").inner_text()==original
        page.fill("#a","1011");page.fill("#b","1101");page.click("#run")
        assert page.locator("#result").inner_text()=="1001"
        assert page.locator("#count").inner_text()=="2 / 4"
        page.select_option("#preset","empty")
        assert page.locator("#count").inner_text().startswith("0 /")
        assert page.locator("#next").is_disabled()
        page.select_option("#preset","alternating")
        assert "膨胀" in page.locator("#interpret").inner_text()
        page.select_option("#preset","islands")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"), "page horizontal overflow"
        assert not errors,errors
        page.screenshot(path=str(evidence/(name+".png")),full_page=True)
        ctx.close()
        print(name,"offline UI PASS")
    browser.close()
