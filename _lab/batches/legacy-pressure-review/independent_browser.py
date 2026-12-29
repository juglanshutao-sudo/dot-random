from pathlib import Path
import os
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright
import csv, math
pdir=Path(__file__).resolve().parents[3] / 'pressure-loop--7d3e--p01'
review_dir=Path(os.environ.get('REVIEW_OUT', __file__)).resolve()
if review_dir.is_file(): review_dir=review_dir.parent
review_dir.mkdir(parents=True, exist_ok=True)
with TemporaryDirectory() as tmp, sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN'))
    page=browser.new_page(viewport={'width':1024,'height':900},offline=True)
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.goto((pdir/'index.html').as_uri())
    # Independent data; thresholds exactly equal peak error and direction gap.
    page.locator('#raw').fill("reference,up,down\n100,99.95,100.02\n125,124.5,125.7\n150,150.1,149.95")
    page.locator('#unit').select_option('MPa')
    page.locator('#err').fill('1.4')
    page.locator('#gap').fill('2.4')
    page.get_by_role('button',name='分析读数').click()
    assert page.locator('#e-m').inner_text()=='1.4%'
    assert page.locator('#g-m').inner_text()=='2.4%'
    assert "示值误差超阈值 0 点，方向差超阈值 0 点" in page.locator('#status').inner_text()
    assert page.locator('#rows tr').count()==3 and "参考跨度 50 MPa" in page.locator('#caption').inner_text()
    with page.expect_download() as pending:
      page.get_by_role('button',name='导出 CSV').click()
    path=Path(tmp)/pending.value.suggested_filename
    pending.value.save_as(path)
    with path.open() as f:
      rows=list(csv.DictReader(f))
    assert all(r['dataset']=='user' and r['unit']=='MPa' for r in rows)
    assert math.isclose(float(rows[1]['error_up']),-.5)
    assert math.isclose(float(rows[1]['error_down']),.7)
    assert math.isclose(float(rows[1]['direction_gap']),1.2)
    page.screenshot(path=review_dir/'independent_desktop.png',full_page=True)
    for width in (320,390,768):
      page.set_viewport_size({'width':width,'height':844})
      assert page.evaluate('document.documentElement.scrollWidth === innerWidth')
    page.set_viewport_size({'width':390,'height':844})
    page.screenshot(path=review_dir/'independent_mobile.png',full_page=True)
    # Model-vs-display boundary mismatch in the actual page, not hypothetical.
    page.locator('#raw').fill("reference,up,down\n10000000000000000,10000000000000001,10000000000000000\n10000000000000100,10000000000000100,10000000000000100")
    page.locator('#err').fill('0.5')
    page.locator('#gap').fill('0.5')
    page.get_by_role('button',name='分析读数').click()
    assert page.locator('#e-m').inner_text()=='0%' and page.locator('#g-m').inner_text()=='0%'
    assert '示值误差超阈值 1 点，方向差超阈值 1 点' in page.locator('#status').inner_text()
    with page.expect_download() as pending:
      page.get_by_role('button',name='导出 CSV').click()
    path=Path(tmp)/pending.value.suggested_filename
    pending.value.save_as(path)
    with path.open() as f:
      rows=list(csv.DictReader(f))
    assert rows[0]['up']==rows[0]['reference']=='10000000000000000'
    print('PASS 独立真实浏览器：常规手算/导出与320/390/768px；边界实际复现：最大误差0%而超阈值1点，CSV入值舍入丢失1。')
    print('pageerrors',errors)
    assert not errors
    browser.close()
