"""Independent browser acceptance cases for P01–P04; no source edits.

Run from anywhere with CHROME_BIN set to an installed Chromium path.
Optionally pass --root to test a frozen duplicate instead of the live batch.
Exit status 1 means at least one required case failed.
"""
import argparse
import csv
import io
import json
import os
import re
import sys
import tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

parser=argparse.ArgumentParser()
parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[3])
args=parser.parse_args()
root=args.root.resolve()
results=[]
def check(name, ok, **facts):
    results.append(dict(case=name,passed=bool(ok),**facts))

def status(page):
    return page.locator('#status').inner_text()
def error(page):
    return page.locator('#status').get_attribute('data-error') is not None
def exported(page):
    if page.locator('#export').is_disabled(): return None
    with page.expect_download() as pending:
        page.locator('#export').click()
    with tempfile.TemporaryDirectory() as tmp:
        out=Path(tmp)/'saved.csv'
        pending.value.save_as(out)
        return out.read_text()
def nonfinite(csv_text):
    if csv_text is None: return False
    return bool(re.search(r'(?i)(?:^|,)\s*(?:NaN|[-+]?Infinity)\s*(?:,|$)',csv_text,re.M))
def invalid_rejected(page):
    return page.locator('#export').is_disabled() and error(page)
def context(page):
    return dict(status=status(page),error=error(page),export_disabled=page.locator('#export').is_disabled(),metrics=page.locator('#metrics').inner_text())

with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN'))
    def open_page(dirname):
        page=browser.new_page(offline=True,viewport={'width':1024,'height':900})
        page.goto((root/dirname/'index.html').as_uri())
        return page

    # P01: UI advertises positive lower bounds; extreme, finite input must not
    # silently produce nonfinite derived results or success with vanished chart.
    for name,values in [
        ('P01_REJECT_OVERFLOW',{'E':'1e-300','I':'1e-300'}),
        ('P01_REJECT_UNDERFLOW',{'L':'1e-300'}),
    ]:
        page=open_page('p01-beam-mesh')
        for key,value in values.items(): page.locator('#'+key).fill(value)
        page.locator('#run').click()
        facts=context(page)
        dump=exported(page)
        facts['csv_nonfinite']=nonfinite(dump)
        if dump:
            facts['csv_first_rows']=dump.splitlines()[:3]
        check(name,invalid_rejected(page) and dump is None,**facts)
        page.close()

    # P02: concentric circles with unequal radii cannot intersect; equal radii
    # remain a set of solutions, not a unique B. Both endpoints (0/360) count.
    page=open_page('p02-fourbar-branch')
    for key,value in {'d':'100','a':'100','b':'90','c':'100','angle':'0'}.items():
        page.locator('#'+key).fill(value)
    page.locator('#run').click()
    facts=context(page)
    data=exported(page)
    rows=list(csv.DictReader(io.StringIO(data))) if data else []
    cases=[r for r in rows if r.get('input_deg') in ('0','360')]
    facts['csv_endpoints']=cases
    check('P02_CONCENTRIC_UNEQUAL', '不可达' in facts['metrics'] and len(cases)==2
          and all(r['status']=='unreachable' and r['Bx_mm']=='' and r['By_mm']=='' for r in cases),**facts)
    page.locator('#b').fill('100')
    page.locator('#run').click()
    facts=context(page)
    data=exported(page)
    rows=list(csv.DictReader(io.StringIO(data))) if data else []
    cases=[r for r in rows if r.get('input_deg') in ('0','360')]
    facts['csv_endpoints']=cases
    check('P02_CONCENTRIC_EQUAL', '同心' in facts['metrics'] and len(cases)==2
          and all(r['status']=='coincident' and r['Bx_mm']=='' and r['By_mm']=='' for r in cases),**facts)
    page.close()

    page=open_page('p02-fourbar-branch')
    page.locator('#play').click()
    page.wait_for_timeout(70)
    page.locator('#d').fill('10000') # valid HTML max but impossible triangle/sum
    page.wait_for_timeout(100)
    angle1=page.locator('#angle').input_value()
    page.wait_for_timeout(160)
    angle2=page.locator('#angle').input_value()
    facts=context(page)
    facts.update(play=page.locator('#play').inner_text(),angle_before=angle1,angle_after=angle2,
                 old_diagram_visible=bool(page.locator('#diagram').inner_html().strip()))
    # After editing pending parameters, old geometry may be preserved only as
    # explicitly marked reference; stale export and animation must be blocked.
    check('P02_DIRTY_STOPS_PLAY_EXPORT',facts['export_disabled'] and angle1==angle2
          and facts['play']!='暂停' and (not facts['metrics'] or re.search(r'更新|重算|应用|更改|修改|未|等待|变|错误|不|范围',facts['status'])),**facts)
    page.close()

    # P03: independent cases for every manually applied field; invalid values
    # must not leave prior successful calculation downloadable under new inputs.
    for key,value in [('C','0'),('target','0'),('csv','hours,rpm,load_kn\nnot,valid,data')]:
        page=open_page('p03-bearing-duty')
        # Reload actual successful dataset in case default changes.
        page.locator('#demo').click()
        assert not page.locator('#export').is_disabled()
        page.locator('#'+key).fill(value)
        facts=context(page)
        check('P03_DIRTY_'+key,facts['export_disabled'] and (not facts['metrics'] or re.search(r'更新|重算|应用|更改|修改|未|等待|变|错误|不|范围',facts['status'])),**facts)
        page.close()

    # P03 additional numerical regression: finite rate C can still overflow
    # damage or create meaningless NaN fractions. Must reject, not export.
    page=open_page('p03-bearing-duty')
    page.locator('#demo').click()
    page.locator('#C').fill('1e-300')
    page.locator('#run').click()
    facts=context(page)
    dump=exported(page); facts['csv_nonfinite']=nonfinite(dump)
    if dump: facts['csv_first_rows']=dump.splitlines()[:3]
    check('P03_REJECT_RATE_OVERFLOW',invalid_rejected(page) and dump is None,**facts)
    page.close()

    # P04: input contains only finite scalar readings, yet physical gain or
    # differences cannot be represented. Result must be an explicit refusal.
    for name,csv_text in [
        ('P04_REJECT_TINY_TIMESTAMPS','time_s,position_mm\n0,0\n1e-310,0\n2e-310,0\n3e-310,0\n4e-310,0'),
        ('P04_REJECT_HUGE_POSITIONS','time_s,position_mm\n0,1e308\n1,-1e308\n2,1e308\n3,-1e308\n4,1e308'),
    ]:
        page=open_page('p04-velocity-window')
        page.locator('summary').first.click()
        page.locator('#w').select_option('5')
        page.locator('#degree').select_option('2')
        page.locator('#csv').fill(csv_text)
        page.locator('#import').click()
        facts=context(page)
        dump=exported(page);facts['csv_nonfinite']=nonfinite(dump)
        if dump:facts['csv_first_rows']=dump.splitlines()[:3]
        # Either accurately computes finite numbers (not possible for these
        # specific cases) or rejects before successful display/export.
        check(name,invalid_rejected(page) and dump is None,**facts)
        page.close()
    browser.close()

for result in results:
    print(json.dumps(result,ensure_ascii=False))
failed=[r for r in results if not r['passed']]
print(f'{len(results)-len(failed)}/{len(results)} cases passed; {len(failed)} failed')
sys.exit(bool(failed))
