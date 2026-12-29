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
 assert page.locator("#time svg").count()==1 and page.locator("#freq svg").count()==1
 assert "90" in page.locator("#aliases").inner_text() and "-10" in page.locator("#aliases").inner_text()
 rows=list(csv.DictReader(io.StringIO(download("#exportSamples"))));assert len(rows)==100
 bins=list(csv.DictReader(io.StringIO(download("#exportBins"))));assert len(bins)==102
 peak=max((r for r in bins if r["window"]=="rect"),key=lambda r:float(r["amplitude"]));assert float(peak["frequency_Hz"])==10
 page.locator("#fs").fill("0");assert page.locator("#exportBins").is_disabled()
 page.locator("#run").click();assert "采样率" in page.locator("#status").inner_text()
 page.locator("#leak").click();assert page.locator("#exportBins").is_enabled()
 assert not errors,errors
 page.screenshot(path=str(HERE/"evidence"/"desktop.png"),full_page=True)
 page.set_viewport_size({"width":390,"height":844})
 page.wait_for_timeout(100)
 assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
 page.screenshot(path=str(HERE/"evidence"/"mobile.png"),full_page=True)
 assert not errors,errors
 print(json.dumps({"chromium":b.version,"result":"PASS","page_errors":errors,"mobile_no_horizontal_overflow":True},ensure_ascii=False))
 b.close()
