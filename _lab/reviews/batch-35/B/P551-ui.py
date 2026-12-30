from native import *
from importlib.machinery import SourceFileLoader
import csv,numpy as np
R=SourceFileLoader('jfa',str(Path(__file__).with_name('P551-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,seed,t,extra in [(16,31,'ring',0),(48,123,'sparse',1),(32,31,'islands',1)]:
   for k,v in [('n',n),('type',t),('extra',extra)]:p.select_option('#'+k,str(v))
   p.fill('#seed',str(seed));assert p.locator('#csv').is_disabled()
   p.click('#run');z=p.evaluate('raw');assert z and z['n']==n
   a={'n':n,'mask':z['mask'],'extra':extra,**z['r']};R.check(a)
   # Verify all native canvas error pixels independent of model UI palette.
   rgba=p.evaluate('''()=>[...document.getElementById('d').getContext('2d').getImageData(0,0,document.getElementById('d').width,document.getElementById('d').height).data]''')
   rgb=np.array(rgba).reshape(-1,4);err=abs(np.array(a['exact'])-np.array(a['approx']))>1e-12;lab=np.array(a['labels'])!=np.array(a['truth'])
   ref=np.where(err[:,None],[220,50,55,255],np.where(lab[:,None],[225,190,60,255],[35,47,55,255]))
   assert np.array_equal(rgb,ref)
  p.fill('#seed','-1');p.click('#run');assert p.locator('#csv').is_disabled()
  done(p,e,req,w,'3 fresh mask settings, exact + jump-step independent every cell, actual error canvas pixel colors, stale/invalid')
