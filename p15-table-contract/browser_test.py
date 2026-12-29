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
 assert "3" in page.locator("#metrics").inner_text()
 assert page.locator("#errors table").count()==1
 with page.expect_download() as d:page.locator("#report").click()
 obj=json.loads(Path(d.value.path()).read_text());assert obj["total"]==4 and obj["badRows"]==3 and len(obj["goodRows"])==1
 with page.expect_download() as d:page.locator("#clean").click()
 s=Path(d.value.path()).read_text();assert "A02" in s and "A01" not in s
 page.locator("#filter").select_option("UNIQUE");assert page.locator("#errors tr").count()==3
 page.locator("#schema").fill("bad");assert page.locator("#report").is_disabled()
 page.locator("#run").click();assert page.locator("#status").inner_text()
 page.locator("#schema").fill('{"fields":[{"name":"x","type":"string"}],"allowExtrra":true}');page.locator("#run").click()
 assert "不支持的契约根规则" in page.locator("#status").inner_text() and page.locator("#report").is_disabled()
 page.locator("#example").click()
 page.screenshot(path=str(HERE/"evidence"/"desktop.png"),full_page=True)
 page.set_viewport_size({"width":390,"height":844})
 page.wait_for_timeout(100)
 assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
 page.screenshot(path=str(HERE/"evidence"/"mobile.png"),full_page=True)
 assert not errors,errors
 print(json.dumps({"chromium":browser.version,"result":"PASS","page_errors":errors,"mobile_no_horizontal_overflow":True},ensure_ascii=False))
 browser.close()
