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
 assert page.locator("#metrics > div").count()==3 and page.locator("#plot svg").count()==1
 ex=json.loads(download("#benchExport"));assert len(ex["rows"])==240
 page.locator("#fail").click();assert "没有真根" in page.locator("#status").inner_text()
 r=json.loads(download("#export"));assert all(x["status"]=="failed" for x in r["results"])
 page.locator("#a").fill("2");assert page.locator("#export").is_disabled()
 page.locator("#run").click();assert page.locator("#export").is_disabled()
 page.locator("#kind").select_option("exp");page.locator("#a").fill("-1");page.locator("#run").click()
 assert page.locator("#export").is_enabled()
 assert not errors,errors
 page.screenshot(path=str(HERE/"evidence"/"desktop.png"),full_page=True)
 page.set_viewport_size({"width":390,"height":844})
 page.wait_for_timeout(100)
 assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
 page.screenshot(path=str(HERE/"evidence"/"mobile.png"),full_page=True)
 assert not errors,errors
 print(json.dumps({"chromium":b.version,"result":"PASS","page_errors":errors,"mobile_no_horizontal_overflow":True},ensure_ascii=False))
 b.close()
