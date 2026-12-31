from native import *
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  p.evaluate("window.ev=[]; for(const n of ['range','band','optimum','value'])for(const t of ['input','change'])document.getElementById(n).addEventListener(t,e=>ev.push([n,t,e.target.value,[record.i,record.j,record.k,record.l]]))")
  for I,J,K,L in [(0,0,0,5),(4,2,3,1),(2,3,1,4),(1,2,0,3),(3,1,2,2)]:
   print('intended',w,I,J,K,L,flush=True)
   for id,v in [('range',I),('band',J),('optimum',K),('value',L)]:
    x=p.select_option('#'+id,value=str(v));print(id,x,p.evaluate("()=>[...document.querySelectorAll('select')].map(e=>[e.id,e.value,e.selectedIndex])"),p.evaluate('[record.i,record.j,record.k,record.l]'),p.evaluate('ev.splice(0)'),flush=True)
  print('errors',e,flush=True)
