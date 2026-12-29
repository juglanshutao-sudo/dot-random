"""Explicit legitimate zero must remain valid after rejecting empty controls."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import argparse,os,json,sys
p=argparse.ArgumentParser();p.add_argument('projects',nargs='+',choices=['P17','P18','P19','P20','P23','P24']);a=p.parse_args()
root=Path(__file__).resolve().parents[4]
paths={'P17':'p17-rc-transient','P18':'p18-tolerance-stack','P19':'p19-gear-ratio','P20':'p20-arm-workspace','P23':'p23-rectangle-packing','P24':'p24-contour-ink'}
def fill(page,d):
    for key,val in d.items():page.locator('#'+key).fill(str(val))
results=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN'))
    for project in a.projects:
        page=b.new_page(offline=True)
        try:
            page.goto((root/paths[project]/'index.html').as_uri())
            if project=='P17':
                fill(page,{'v0':0});page.locator('#run').click();ok=not page.locator('#export').is_disabled()
            elif project=='P18':
                fill(page,{'seed':0,'lower':0});page.locator('#run').click();ok=not page.locator('#export').is_disabled()
            elif project=='P19':
                fill(page,{'target':2,'minCenter':0,'maxCenter':100,'maxError':0,'inputRPM':0});page.locator('#run').click();ok=not page.locator('#export').is_disabled() and '0' in page.locator('#metrics').inner_text()
            elif project=='P20':
                fill(page,{'x':0,'y':75});page.locator('#run').click();ok=not page.locator('#export').is_disabled()
                page.locator('summary').filter(has_text='正运动学').click();fill(page,{'q1':0,'q2':20});page.locator('#fk').click();ok=ok and not page.locator('#export').is_disabled()
            elif project=='P23':
                fill(page,{'seed':0});page.locator('#run').click();ok=not page.locator('#csv').is_disabled()
                page.locator('#bench').click();ok=ok and not page.locator('#exportExperiment').is_disabled()
            else:
                fill(page,{'seed':0});page.wait_for_function("!document.querySelector('#exportSVG').disabled && document.querySelector('#paper').innerHTML.includes('SEED 0')",timeout=3000)
                ok=not page.locator('#exportPNG').is_disabled()
            results.append({'project':project,'passed':bool(ok)})
        except Exception as e:results.append({'project':project,'passed':False,'error':repr(e)})
        finally:page.close()
    b.close()
for r in results:print(json.dumps(r,ensure_ascii=False))
sys.exit(any(not r['passed'] for r in results))
