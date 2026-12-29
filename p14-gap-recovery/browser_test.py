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
 assert page.locator("#plot svg").count()==1 and "RMSE" in page.locator("#metrics").inner_text()
 assert page.locator("#matrix tr").count()==19
 page.locator("#real").click();assert "保留未知 1" in page.locator("#metrics").inner_text()
 with page.expect_download() as d:page.locator("#download").click()
 s=Path(d.value.path()).read_text();assert s.splitlines()[0]=="t,observed,nearest,linear,local" and s.splitlines()[-1].endswith(",,,,")
 page.locator("#raw").fill("t,value\n0,3\n0,\n2,4");page.locator("#real").click()
 assert "严格递增" in page.locator("#msg").inner_text() and page.locator("#download").is_disabled()
 page.locator("#raw").fill("t,value\n0,1e308\n1,\n2,-1e308");page.locator("#real").click()
 assert "范围" in page.locator("#msg").inner_text() and page.locator("#download").is_disabled()
 page.locator("#raw").fill("t,value\n0,4\n0.5,4.3\n1,\n1.75,5.1\n2.5,5.5\n3,")
 page.locator("#gen").click()
 page.screenshot(path=str(HERE/"evidence"/"desktop.png"),full_page=True)
 page.set_viewport_size({"width":390,"height":844})
 page.wait_for_timeout(100)
 assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
 page.screenshot(path=str(HERE/"evidence"/"mobile.png"),full_page=True)
 assert not errors,errors
 print(json.dumps({"chromium":browser.version,"result":"PASS","page_errors":errors,"mobile_no_horizontal_overflow":True},ensure_ascii=False))
 browser.close()
