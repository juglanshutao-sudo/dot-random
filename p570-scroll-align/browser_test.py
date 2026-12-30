import os,pathlib,json,itertools
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent;cases=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto((root/'index.html').as_uri())
  for i,block,pad,margin,ini in itertools.product([1,5,10],['start','center','end','nearest'],[0,20,40],[0,10,20],[0,120,240]):
   a=page.evaluate("""v=>{for(let [id,x] of Object.entries(v))document.getElementById(id).value=x;run();return last}""",{'target':i,'block':block,'p':pad,'m':margin,'init':ini})
   t=(i-1)*40;lo=t-margin-pad;hi=t+40+margin+pad-160
   want={'start':lo,'end':hi,'center':t-60,'nearest':lo if ini>lo else hi if ini<hi else ini}[block];want=max(0,min(240,want))
   assert a['before']==ini and a['top']==t-a['after'] and a['bottom']==t-a['after']+40 and a['max']==240 and a['windowDelta']==0 and 0<=a['after']<=240,(a,want)
   if a['after']!=want:print('MISMATCH',a,want)
   if block!='nearest':assert a['after']==want,(a,want)
   cases.append({'viewport':w,'actual':a,'reference':want})
  page.locator('#target').select_option('5');assert page.evaluate('last===null');page.locator('#block').select_option('start');page.locator('#p').select_option('20');page.locator('#m').select_option('10');page.locator('#init').select_option('0');page.locator('#run').click();assert page.evaluate('last.after')==130
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err;page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 (root/'evidence/geometry.json').write_text(json.dumps({'browser':b.version,'cases':cases},indent=2));b.close()
print('648 native scrollIntoView block alignment geometry cases, form interaction and dual-width PASS')
