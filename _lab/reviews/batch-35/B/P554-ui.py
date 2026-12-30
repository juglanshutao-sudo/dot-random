from native import *
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  def check(ids):
   p.wait_for_function('a=>[...document.querySelectorAll("details")].filter(x=>x.open).map(x=>x.id).join()===a.join()',arg=ids)
   p.wait_for_function('a=>document.getElementById("status").textContent.includes("实际 open: "+a.join(", "))',arg=ids)
  # Mixed actual keyboard/pointer plus independent group membership.
  p.click('#B3 summary');check(['B3'])
  p.locator('#C2 summary').focus();p.keyboard.press('Space');check(['B3','C2'])
  p.locator('#A2 summary').focus();p.keyboard.press('Enter');check(['A2','B3','C2'])
  p.click('#A1 summary');check(['A1','A2','B3','C2'])
  p.click('#B1 summary');check(['A1','A2','B1','C2'])
  p.click('#C1 summary');check(['A1','A2','B1','C1'])
  p.click('#A2 summary');check(['A1','B1','C1'])
  p.click('#reset');check([]);p.wait_for_timeout(100);p.click('#clear');assert p.locator('#events tr').count()==0
  done(p,e,req,w,'7 actual keyboard/pointer toggles, independent unnamed and two exclusive named groups, reset/clear')
