import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,csv,io,re
R=Path(__file__).parent
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for n in ['01','04','09','10','11','12','13','14']:
  p=b.new_page(accept_downloads=True,viewport={'width':1280,'height':920});p.goto((next(R.glob('p'+n+'-*'))/'index.html').as_uri());errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  def dl(id):
   with p.expect_download() as d:p.locator(id).click()
   return Path(d.value.path()).read_text()
  out={}
  try:
   if n=='01':
    # explicit physically valid inputs as well as adversarial positive value accepted by HTML type=number
    p.locator('#P').fill('2000');p.locator('#run').click();text=p.locator('#metrics').inner_text();rows=list(csv.DictReader(io.StringIO(dl('#export'))));out['load_scale_ok']=abs(float(rows[0]['x_m']))<1e-8 and len(rows)==402
    p.locator('#E').fill('1e-320');p.locator('#run').click()
    out['tiny_E_status']=p.locator('#status').inner_text();out['tiny_E_export_enabled']=p.locator('#export').is_enabled()
    if out['tiny_E_export_enabled']:out['tiny_E_nonfinite_csv']=any(x in dl('#export') for x in ['NaN','Infinity'])
   elif n=='04':
    p.locator('details summary').click()
    p.locator('#csv').fill('time_s,position_mm\n0,0\n1,1\n2,4\n4,16\n7,49\n8,64\n9,81');p.locator('#w').select_option('7');p.locator('#import').click()
    rows=list(csv.DictReader(io.StringIO(dl('#export'))));out['irregular_quadratic_exact']=max(abs(float(r['velocity_fit_mm_s'])-2*float(r['time_s'])) for r in rows)<1e-9
    out['truth_blank']=all(r['true_velocity_mm_s']=='' for r in rows)
    p.locator('#csv').fill('time_s,position_mm\n0,0\n1e-320,1\n2e-320,2\n3e-320,3\n4e-320,4\n5e-320,5\n6e-320,6');p.locator('#import').click()
    out['tiny_t_status']=p.locator('#status').inner_text();out['tiny_t_export_enabled']=p.locator('#export').is_enabled()
    if out['tiny_t_export_enabled']:out['tiny_t_nonfinite_csv']=any(x in dl('#export') for x in ['NaN','Infinity'])
   elif n=='09':
    p.locator('#expected').fill('A,NET\nB,NET\nC,NET\nQ,NC\n<img src=x onerror=alert(1)>,OTHER')
    p.locator('#observed').fill('A,B\nB,C\nA,Unknown\nB,A\nC,Q');p.locator('#run').click()
    j=json.loads(dl('#save'));out['issues']=[v['kind'] for v in j['audit']['issues']];out['no_img']=p.locator('#pins img').count()==0
    p.locator('#observed').fill('A,B');out['stale_export_disabled']=p.locator('#save').is_disabled()
   elif n=='10':
    p.locator('#mapping').fill('a.txt\tA.txt\nb.txt\tb.txt');p.locator('#plan').click();j=json.loads(dl('#save'));out['case_only_exact_model_ops']=j['ops'];out['warning_case_model']='区分大小写' in p.locator('body').inner_text()
    p.locator('#mapping').fill('a\tb\nb\tc\nc\ta');p.locator('#plan').click();d=json.loads(dl('#save'));out['3cycle_4_moves']=len(d['ops'])==4
    p.locator('#mapping').fill('a\t../escape');p.locator('#plan').click();out['path_denied']=not p.locator('#save').is_enabled()
   elif n=='11':
    # all three actual exported sizes; fresh blank/safe controls change expected rectangle.
    p.locator('.tile').last.wait_for()
    p.locator('#safeOn').uncheck();p.locator('#fx').fill('0');
    out['left_crop']=p.evaluate('current[2].crop.x')==0
    from PIL import Image
    sizes=[]
    for i in range(3):
     with p.expect_download() as d:p.locator('.tile').nth(i).get_by_role('button',name='导出 PNG').click()
     sizes.append(Image.open(d.value.path()).size)
    out['sizes']=sizes
   elif n=='12':
    p.locator('#jobs').fill('A|5|5-4|recto\nA|5|4|flow\n=FORMULA|3|1|single');p.locator('#run').click()
    j=json.loads(dl('#save'));out['sheet_count']=len(j['result']['sheets']);out['repeat_count']=len(j['result']['repeated'])
    out['descending_preserved']=j['result']['sheets'][0]['front']['page']==5 and j['result']['sheets'][0]['back']['page']==4
    r=list(csv.DictReader(io.StringIO(dl('#csv').lstrip('\ufeff'))));out['formula_guard']=any(v['document']=="'=FORMULA" for v in r)
   elif n=='13':
    p.locator('#tasks').fill('A,1,3\n<img src=x onerror=x>,1,4');p.locator('#horizon').fill('1');p.locator('#run').click();out['very_short_window']=p.locator('#metrics').inner_text()
    out['no_injected_img']=p.locator('#legend img').count()==0
    p.locator('#seed').fill('0');p.locator('#bench').click();j0=json.loads(dl('#export'));p.locator('#seed').fill('1');p.locator('#bench').click();j1=json.loads(dl('#export'));out['zero_seed_alias']=j0['rows']==j1['rows']
   elif n=='14':
    p.locator('#raw').fill('t,value\n0,\n1,2\n2,\n4,8\n5,');p.locator('#real').click();rows=list(csv.DictReader(io.StringIO(dl('#download'))));out['endpoint_blank']=rows[0]['linear']=='' and rows[-1]['linear']==''
    out['linear_midpoint_exact']=float(rows[2]['linear'])==4
    out['no_truth']='truth' not in rows[0] and '无真值' in p.locator('#metrics').inner_text()
    p.locator('#raw').fill('t,value\n0,1e308\n1,\n2,-1e308');p.locator('#real').click();out['extreme_metrics']=p.locator('#metrics').inner_text();out['extreme_export']=p.locator('#download').is_enabled()
    if out['extreme_export']:out['extreme_nonfinite']=any(x in dl('#download') for x in ['NaN','Infinity'])
   print(n,json.dumps(out,ensure_ascii=False),'page errors',errors,flush=True)
  except Exception as e:print(n,'ERROR',str(e),json.dumps(out,ensure_ascii=False),flush=True)
  p.close()
 b.close()
