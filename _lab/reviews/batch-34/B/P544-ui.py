from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('pal',str(Path(__file__).with_name('P544-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for s in ['','aabccb','🐱中🐱xy','ab'*40]:
   p.fill('#a',s);p.click('#go');d=R.oracle(s)
   assert f'最少 {max(0,d[-1]-1)} 刀' in p.locator('#result').inner_text()
   assert ''.join(p.locator('#parts .chip').all_inner_texts())==s
   assert p.locator('#table tbody tr').count()==len(s)+1
  p.fill('#a','x'*81);p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 fresh empties/codepoint emoji/palindrome/80 character, actual witness and invalid')
