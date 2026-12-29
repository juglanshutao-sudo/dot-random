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
 assert page.locator("#results article").count()>=2
 page.locator("#results input[type=checkbox]").first.check();assert "已选 1" in page.locator("#chosen").inner_text()
 with page.expect_download() as d:page.locator("#export").click()
 data=json.loads(Path(d.value.path()).read_text());assert len(data["selected"])==1 and "原" not in data["selected"][0] and data["selected"][0]["original"]
 page.locator("#query").fill("notfoundzz");assert page.locator("#export").is_disabled() and "已选 0" in page.locator("#chosen").inner_text() and "重新检索" in page.locator("#status").inner_text()
 page.locator("#queryForm button[type=submit]").click();assert "没有匹配" in page.locator("#status").inner_text()
 page.locator("#corpus").fill("# Test\nHello");page.locator("#queryForm button[type=submit]").click();assert "请先建立索引" in page.locator("#status").inner_text()
 page.locator("#query").fill("电机 转速");page.locator("#sample").click()
 assert page.locator("#results article").count()>=2
 page.screenshot(path=str(HERE/"evidence"/"desktop.png"),full_page=True)
 page.set_viewport_size({"width":390,"height":844})
 page.wait_for_timeout(100)
 assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
 page.screenshot(path=str(HERE/"evidence"/"mobile.png"),full_page=True)
 assert not errors,errors
 print(json.dumps({"chromium":browser.version,"result":"PASS","page_errors":errors,"mobile_no_horizontal_overflow":True},ensure_ascii=False))
 browser.close()
