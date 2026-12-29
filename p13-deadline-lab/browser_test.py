import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE=Path(__file__).resolve().parent
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get("CHROME_BIN","/usr/bin/chromium"),args=["--no-sandbox"])
 page=browser.new_page(viewport={"width":1280,"height":900},accept_downloads=True)
 errors=[]
 page.on("pageerror",lambda e: errors.append(str(e)))
 page.goto((HERE/"index.html").as_uri())
 page.wait_for_load_state("load")
 assert page.locator("#metrics").inner_text().count("超期")==2
 assert "超期 0" in page.locator("#metrics").inner_text()
 assert "超期 1" in page.locator("#metrics").inner_text()
 assert page.locator("#timeline svg").count()==2
 assert "0.779" in page.locator("#results").inner_text()
 page.locator("#witness").click()
 assert page.locator("#horizon").input_value()=="400"
 with page.expect_download() as d:page.locator("#export").click()
 obj=json.loads(Path(d.value.path()).read_text());assert obj["n"]==80 and obj["witness"]
 page.locator("#tasks").fill("a,3,2");page.locator("#run").click()
 assert "1≤C≤T" in page.locator("#err").inner_text()
 page.locator("#sample").click()
 page.screenshot(path=str(HERE/"evidence"/"desktop.png"),full_page=True)
 page.set_viewport_size({"width":390,"height":844})
 page.wait_for_timeout(100)
 assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
 page.screenshot(path=str(HERE/"evidence"/"mobile.png"),full_page=True)
 assert not errors,errors
 print(json.dumps({"chromium":browser.version,"result":"PASS","page_errors":errors,"mobile_no_horizontal_overflow":True},ensure_ascii=False))
 browser.close()
