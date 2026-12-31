import os,pathlib,json,itertools
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[];ax=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True,reduced_motion='reduce');err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for i,j in itertools.product(range(6),range(8)):
   page.locator('#max').select_option(str(i));page.locator('#value').select_option(str(j));r=page.evaluate('record');m=r['rawMax'];v=r['rawValue']
   try:mx=float(m);mx=mx if mx>0 else 1
   except:mx=1
   try:vl=min(mx,max(0,float(v)))
   except:vl=0
   assert r['max']==mx and r['value']==vl and r['position']==(-1 if v is None else vl/mx) and r['indeterminate']==(v is None) and r['labelCount']==1,r
   cases.append({'viewport':w,'actual':r})
  c=page.context.new_cdp_session(page);c.send('Accessibility.enable');doc=c.send('DOM.getDocument')['root']['nodeId'];nid=c.send('DOM.querySelector',{'nodeId':doc,'selector':'#bar'})['nodeId']
  for i,j in [(1,0),(1,1),(1,3),(4,7)]:
   page.locator('#max').select_option(str(i));page.locator('#value').select_option(str(j));data=c.send('Accessibility.getPartialAXTree',{'nodeId':nid,'fetchRelatives':False})['nodes'][0]
   assert data['role']['value']=='progressbar' and data['name']['value']=='实验进度',(data,i,j)
   ax.append({'viewport':w,'actual':page.evaluate('record'),'role':data['role'],'name':data['name'],'value':data.get('value'),'properties':data.get('properties',[])})
  page.locator('#max').select_option('1');page.locator('#value').select_option('0');page.screenshot(path=str(root/'evidence'/('desktop-indeterminate.png' if w==1440 else 'mobile-indeterminate.png')),full_page=True)
  page.locator('#value').select_option('3');assert page.evaluate('record.position')==.5;assert page.locator('#rows tr').count()==48
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/states.json').write_text(json.dumps({'browser':b.version,'cases':cases,'ax':ax},ensure_ascii=False,indent=2));b.close()
print('96 native HTML progress attribute states, 8 actual Chromium AX role/name snapshots, dual width PASS')
