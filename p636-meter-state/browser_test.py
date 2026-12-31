import os,pathlib,json,itertools
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[];ax=[]
def num(s,d):
 try:return float(s)
 except:return d
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for i,j,k,l in itertools.product(range(5),range(4),range(4),range(6)):
   r=page.evaluate("""v=>{for(let [id,x] of Object.entries(v))document.getElementById(id).value=x;update();return record}""",dict(range=i,band=j,optimum=k,value=l));a=r['raw'];lo=num(a['min'],0);hi=max(lo,num(a['max'],1));clamp=lambda x,m,M:min(M,max(m,x));low=clamp(num(a['low'],lo),lo,hi);high=clamp(num(a['high'],hi),low,hi);ex=dict(min=lo,max=hi,value=clamp(num(a['value'],0),lo,hi),low=low,high=high,optimum=clamp(num(a['optimum'],(lo+hi)/2),lo,hi));assert r['native']==ex==r['ref'] and r['labelCount']==1,(r,ex)
   cases.append({'viewport':w,'actual':r})
  c=page.context.new_cdp_session(page);c.send('Accessibility.enable');doc=c.send('DOM.getDocument')['root']['nodeId'];nid=c.send('DOM.querySelector',{'nodeId':doc,'selector':'#meter'})['nodeId']
  for i,j,k,l in [(1,1,2,3),(1,1,3,4),(0,0,0,0),(4,2,1,1)]:
   page.evaluate("v=>{for(let [id,x] of Object.entries(v))document.getElementById(id).value=x;update()}",dict(range=i,band=j,optimum=k,value=l))
   page.wait_for_function('v=>[record.i,record.j,record.k,record.l].join()===v.join()',arg=[i,j,k,l],timeout=5000)
   data=c.send('Accessibility.getPartialAXTree',{'nodeId':nid,'fetchRelatives':False})['nodes'][0];assert data['role']['value']=='meter' and data['name']['value']=='实验量表' and data.get('value',{}).get('value')==page.evaluate('record.native.value'),(data,i,j,k,l)
   ax.append({'viewport':w,'actual':page.evaluate('record'),'role':data['role'],'name':data['name'],'value':data.get('value'),'properties':data.get('properties',[])})
  for id,x in [('range',1),('band',1),('optimum',2),('value',3)]:page.locator('#'+id).select_option(value=str(x))
  page.locator('#value').select_option(value='5');page.wait_for_function('record.raw.value==="bad"',timeout=5000);page.locator('#value').select_option(value='3');page.wait_for_function('record.raw.value==="4"',timeout=5000)
  assert page.evaluate('record.native.value')==4 and page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/states.json').write_text(json.dumps({'browser':b.version,'cases':cases,'ax':ax},ensure_ascii=False,indent=2));b.close()
print('960 actual native meter DOM normalization states and 8 actual Chromium AX snapshots, dual width PASS')
