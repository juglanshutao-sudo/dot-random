from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('contain',str(Path(__file__).with_name('P555-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for l,c,h in [('block','180,110','0,0'),('grid','64,24','220,100'),('grid','120,70','80,40')]:
   p.select_option('#layout',l);p.select_option('#child',c);p.select_option('#placeholder',h)
   for cont,id in [(False,'normal'),(True,'contained')]:
    dims=p.evaluate('''id=>{let o=document.getElementById(id),a=o.querySelector('.item'),b=o.querySelector('.inner'),s=o.querySelector('.sibling'),d=n=>[n.getBoundingClientRect().width,n.getBoundingClientRect().height];return{outer:d(o),item:d(a),child:d(b),sibling:d(s),computed:getComputedStyle(a).contain}}''',id)
    cw,ch=map(int,c.split(','));pw,ph=map(int,h.split(','));R.check(dict(layout=l,w=cw,h=ch,pw=pw,ph=ph,cont=cont,**dims))
    assert f'{dims["item"][0]} × {dims["item"][1]}' in p.locator('#'+id+'Result').inner_text()
  p.click('#batch');assert p.locator('#table tr').count()==36
  done(p,e,req,w,'3 fresh grid/block placeholder controls, six actual DOMRect geometries and computed containment plus table')
