from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P636-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w);cdp=p.context.new_cdp_session(p);cdp.send('Accessibility.enable');doc=cdp.send('DOM.getDocument')['root']['nodeId'];node=cdp.send('DOM.querySelector',{'nodeId':doc,'selector':'#meter'})['nodeId']
  p.evaluate("window.ev=[]; for(const n of ['range','band','optimum','value'])for(const t of ['input','change'])document.getElementById(n).addEventListener(t,e=>ev.push([n,t,e.target.value,e.target.selectedOptions[0]?.textContent,[record.i,record.j,record.k,record.l]]))")
  for target in [(0,0,0,5),(4,2,3,1),(2,3,1,4),(1,2,0,3),(3,1,2,2)]:
   print('target',w,target,flush=True)
   for id,v,col in zip(['range','band','optimum','value'],target,['i','j','k','l']):
    l=p.locator('#'+id);l.focus();p.keyboard.press('Home')
    for _ in range(v):p.keyboard.press('ArrowDown')
    p.keyboard.press('Tab')
    event=p.evaluate('ev.splice(0)')
    actual=l.evaluate("e=>[e.value,e.selectedIndex,e.selectedOptions[0].textContent]")
    r=p.evaluate('record');print(id,'actual',actual,'record index',r[col],'events',event,flush=True)
    assert actual[0]==str(v) and actual[1]==v and r[col]==v,(w,target,id,actual,r,event)
   r=p.evaluate('record');R.check(r);assert [r[k]for k in ['i','j','k','l']]==list(target)
   q=cdp.send('Accessibility.getPartialAXTree',{'nodeId':node,'fetchRelatives':False})['nodes'][0]
   n=r['native'];props={x['name']:x['value']['value'] for x in q['properties'] if x['name'] in ['valuemin','valuemax']}
   assert q['role']['value']=='meter'and q['name']['value']=='实验量表'and q['value']['value']==n['value'] and props=={'valuemin':n['min'],'valuemax':n['max']},(target,r,q)
   assert p.locator('#rows tr').count()==6
  done(p,e,req,w,'5 full user keyboard configs focus/Home/ArrowDown/Tab; actual option value/text, change events, record, native AX min/max/value')
