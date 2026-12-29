import os,json,csv,io
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get("CHROME_BIN","/usr/bin/chromium"),args=["--no-sandbox"])
 page=b.new_page(viewport={"width":1280,"height":930},accept_downloads=True)
 errors=[]
 page.on("pageerror",lambda e:errors.append(str(e)))
 page.goto((HERE/"index.html").as_uri())
 page.wait_for_load_state("load")
 def download(sel):
  with page.expect_download() as d:page.locator(sel).click()
  return Path(d.value.path()).read_text()
 assert "接受" in page.locator("#outcome").inner_text() and "可达 2 / 4" in page.locator("#summary").inner_text()
 item=json.loads(download("#export"));assert item["execution"]["accepted"] and item["analysis"]["acceptWitness"]==["1"]
 page.locator("#input").fill("0 x");assert page.locator("#export").is_disabled()
 page.locator("#run").click();assert "不在字母表" in page.locator("#outcome").inner_text()
 item=json.loads(download("#export"));assert item["execution"]["reason"]=="unknown_symbol"
 page.locator("#trans").fill("A,0,B\nA,0,A");assert page.locator("#export").is_disabled()
 page.locator("#compile").click();assert "非确定性" in page.locator("#status").inner_text()
 page.locator("#example").click()
 assert not errors,errors
 page.screenshot(path=str(HERE/"evidence"/"desktop.png"),full_page=True)
 page.set_viewport_size({"width":390,"height":844})
 page.wait_for_timeout(100)
 assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
 page.screenshot(path=str(HERE/"evidence"/"mobile.png"),full_page=True)
 assert not errors,errors
 print(json.dumps({"chromium":b.version,"result":"PASS","page_errors":errors,"mobile_no_horizontal_overflow":True},ensure_ascii=False))
 b.close()
