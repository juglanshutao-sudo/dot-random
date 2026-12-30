from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('affine',str(Path(__file__).with_name('P575-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a,c,m,mm,o,ex in [('ABBA','BABA',2,3,4,1),('','AAAA',3,5,7,2),('A','B',0,20,0,0),('A'*40,'AB'*20,2,2,3,1)]:
   for id,v in [('a',a),('b',c),('m',m),('mm',mm),('o',o),('e',ex)]:p.fill('#'+id,str(v))
   assert p.locator('#table tr').count()==0;p.click('#go');D=R.ref(a,c,m,mm,o,ex)
   assert f'最优总分 {max(D[-1][-1])}' in p.locator('#result').inner_text()
   for state in range(3):
    p.select_option('#state',str(state));expected=['−∞' if c[state]==float('-inf')else str(c[state])for row in D for c in row]
    assert p.locator('#table td').all_inner_texts()==expected
  p.fill('#a','a');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 fresh alignments including empty and opposite gap switch; each native DP state matrix, score, stale/invalid')
