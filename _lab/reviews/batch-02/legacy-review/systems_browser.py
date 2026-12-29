import argparse,json,math,os,tempfile,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('projects',nargs='+',choices=['P29','P30'])
a=p.parse_args()
root=Path(__file__).resolve().parents[4];summary=[]
def getjson(page,id):
    with page.expect_download() as x:page.locator('#'+id).click()
    with tempfile.TemporaryDirectory() as temp:
        f=Path(temp)/'out';x.value.save_as(f);return json.loads(f.read_text())
def equal(a,b,tol=1e-9):assert abs(a-b)<=tol*max(1,abs(b)),(a,b)
def p29(page):
    page.locator('#kind').select_option('exp')
    page.locator('#r').fill('0.37');page.locator('#a').fill('-0.9');page.locator('#b').fill('1.7')
    page.locator('#run').click()
    r=getjson(page,'export')
    assert len(r['results'])==3
    for x in r['results']:
        assert x['evaluations']==len(x['trace'])
        for q in x['trace']:equal(q['fx'],math.exp(q['x'])-math.exp(.37))
        if x['status']=='success':assert abs(x['x']-.37)<1e-5
    page.locator('#r').fill('0.6');assert page.locator('#export').is_disabled()
    page.locator('#fail').click();r=getjson(page,'export')
    assert '没有真根' in page.locator('#status').inner_text()
    assert all(x['status']=='failed' and x['truth'] is None for x in r['results'])
    page.locator('#experiment').click();q=getjson(page,'benchExport')
    assert len(q['rows'])==240 and len(q['summary'])==4
    assert all(not row['verified'] for row in q['rows'] if row['kind']=='jump')
    count=sum(row['verified'] for row in q['rows'])
    return {'experiment_count':240,'verified_count':count,'jump_failures':sum(row['kind']=='jump' and row['status']=='failed' for row in q['rows'])}
def p30(page):
    page.locator('#jobs').fill('id,arrival,service\nA,0,7\nB,3,5\nC,7,1\nD,7,1\nE,60,2')
    page.locator('#horizon').fill('8');page.locator('#run').click()
    r=getjson(page,'export')
    expected={'FCFS':'ABCDE','SJF':'ACDBE','HRRN':'ACDBE'} # HRRN at t=7 B wait=4, C/D wait=0 => B first; corrected below
    expected['HRRN']='ABCDE'
    for q in r['results']:
        assert ''.join(x['id'] for x in q['trace'])==expected[q['policy']],q
        assert all(x['end']-x['start']==x['service'] and x['wait']==x['start']-x['arrival'] for x in q['trace'])
        assert q['completed']==(2 if q['policy']=='SJF' else 1)
    page.locator('#horizon').fill('0');assert page.locator('#export').is_disabled()
    page.locator('#run').click();assert page.locator('#export').is_disabled()
    page.locator('#example').click();assert len(getjson(page,'export')['results'])==3
    page.locator('#experiment').click();bench=getjson(page,'benchExport')
    assert len(bench['rows'])==360 and len(bench['summary'])==9
    return {'orders':expected,'experiment_count':len(bench['rows']),'window_completed':{q['policy']:q['completed'] for q in r['results']}}
func={'P29':p29,'P30':p30}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN'))
    for project in a.projects:
        page=b.new_page(offline=True,viewport={'width':1024,'height':900})
        errors=[];page.on('pageerror',lambda err:errors.append(str(err)))
        directory={'P29':'p29-root-finder','P30':'p30-queue-lab'}[project]
        try:
            page.goto((root/directory/'index.html').as_uri())
            result=func[project](page)
            for w in [320,390,768,1440]:
                page.set_viewport_size({'width':w,'height':900})
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
            assert not errors,errors
            summary.append(dict(project=project,passed=True,result=result))
        except Exception as e:
            summary.append(dict(project=project,passed=False,error=repr(e),page_errors=errors))
        finally:page.close()
    b.close()
for s in summary:print(json.dumps(s,ensure_ascii=False))
sys.exit(any(not s['passed'] for s in summary))
