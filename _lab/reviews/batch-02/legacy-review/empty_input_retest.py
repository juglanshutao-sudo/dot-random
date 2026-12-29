"""Independent browser regression for blank numeric controls (Number('') != valid zero)."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import argparse,os,json,sys
parser=argparse.ArgumentParser()
parser.add_argument('projects',nargs='+',choices=['P17','P18','P19','P20','P23','P24'])
args=parser.parse_args()
root=Path(__file__).resolve().parents[4]
paths={'P17':'p17-rc-transient','P18':'p18-tolerance-stack','P19':'p19-gear-ratio','P20':'p20-arm-workspace','P23':'p23-rectangle-packing','P24':'p24-contour-ink'}
ids={
 'P17':['R','C','v0'],
 'P18':['seed','lower','upper'],
 'P19':['target','mod','minTeeth','maxTeeth','minCenter','maxCenter','maxError','inputRPM'],
 'P20':['l1','l2','x','y','q1','q2'],
 'P23':['seed','count'],
 'P24':['seed'],
}
result=[]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN'))
    for project in args.projects:
        for field in ids[project]:
            page=browser.new_page(offline=True,viewport={'width':1024,'height':900})
            try:
                page.goto((root/paths[project]/'index.html').as_uri())
                if project=='P20' and field in ['q1','q2']:
                    page.locator('summary').filter(has_text='正运动学').click()
                page.locator('#'+field).fill('')
                if project=='P24':
                    page.wait_for_function("document.querySelector('#exportSVG').disabled && document.querySelector('#exportPNG').disabled",timeout=3000)
                    e=page.locator('#status').inner_text()
                    ok=bool(e.strip())
                elif project=='P23':
                    page.locator('#run').click()
                    e=page.locator('#message').inner_text()
                    ok=page.locator('#csv').is_disabled()
                    page.locator('#bench').click()
                    ok=ok and page.locator('#exportExperiment').is_disabled()
                else:
                    page.locator('#fk' if project=='P20' and field in ['q1','q2'] else '#run').click()
                    e=page.locator('#status').inner_text()
                    ok=page.locator('#export').is_disabled() and page.locator('#status').get_attribute('data-error') is not None
                result.append({'project':project,'field':field,'passed':bool(ok),'message':e})
            except Exception as ex:
                result.append({'project':project,'field':field,'passed':False,'exception':repr(ex)})
            finally:page.close()
    browser.close()
for r in result:print(json.dumps(r,ensure_ascii=False))
sys.exit(any(not x['passed'] for x in result))
